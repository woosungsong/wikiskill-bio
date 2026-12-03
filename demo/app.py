"""세포 생존 판별 데모 (Gradio)

명시야 현미경 사진 → Cellpose 세포 분할 → 세포마다 Qwen3.5-4B(+선택한 SKILL.md) 판정 → 생존율.

실행 (Qwen llama-server가 켜진 PC, 저장소 루트에서)
  pip install gradio tifffile pillow numpy cellpose
  set WIKISKILL_BACKEND=local          (macOS/Linux: export WIKISKILL_BACKEND=local)
  python demo/app.py                   → http://127.0.0.1:7860

- Cellpose가 없으면 manual/cells/<사진이름>_masks.npy (미리 분할한 마스크)를 대신 씀
- 판정 정확도는 교차검증 기준 balanced accuracy 약 64%로, 연구용 참고 결과임
"""
import asyncio
import json
import os
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)                                        # 데이터 경로가 저장소 루트 기준
for p in (ROOT / "cellskill", ROOT, ROOT / "manual"):
    sys.path.insert(0, str(p))
os.environ.setdefault("WIKISKILL_BACKEND", "local")
os.environ.setdefault("CELL_CONTRAST", "1")          # 실험과 같은 입력: 대비 강조 + 라벨별 예시 1장
os.environ.setdefault("CELL_FEWSHOT", "1")

import gradio as gr                                   # noqa: E402
import llm                                            # noqa: E402
from engine import agent                              # noqa: E402
from segment_cells import crop, outline               # noqa: E402

TRAIN = ROOT / "data/hacat_cv/fold0/train.jsonl"      # 예시 사진을 고를 학습 세포
RESULTS = ROOT / "results/hacat/cv"
ALIVE, DEAD, UNK = (42, 120, 214), (235, 104, 52), (150, 150, 150)


def skill_options() -> dict:
    """교차검증에서 최종 채택된 스킬들 (스킬 이름 → 그 스킬이 들어 있는 skills 폴더)."""
    opts = {"스킬 없음 (VLM 단독)": None}
    for d in sorted(RESULTS.glob("fold*_wikiskill_*/skills")):
        for f in sorted(d.glob("*/SKILL.md")):
            opts.setdefault(f"{f.parent.name}  ({d.parent.name.split('_')[0]})", d)
    return opts


SKILLS = skill_options()


def load_image(path: str) -> np.ndarray:
    p = Path(path)
    if p.suffix.lower() in (".tif", ".tiff"):
        import tifffile
        a = tifffile.imread(str(p)).astype(np.float32)
        if a.ndim > 2:
            a = a.reshape(-1, *a.shape[-2:])[0]
    else:
        a = np.asarray(Image.open(p).convert("L"), dtype=np.float32)
    lo, hi = np.percentile(a, [0.5, 99.5])
    return np.clip((a - lo) / (hi - lo + 1e-9), 0, 1)


def get_masks(img: np.ndarray, path: str, diameter: float) -> tuple[np.ndarray, str]:
    try:
        from segment_cells import segment
        return segment(img, diameter, gpu=False), "Cellpose"
    except ImportError:
        stem = Path(path).name.split(".")[0]
        cand = list((ROOT / "manual/cells").glob(f"{stem}*_masks.npy"))
        if not cand:
            raise gr.Error("Cellpose가 설치되어 있지 않고, 미리 분할한 마스크도 없습니다. pip install cellpose")
        return np.load(cand[0]), "미리 분할한 마스크"


def pick_cells(masks: np.ndarray, min_area: int, max_cells: int) -> list[dict]:
    cells = []
    for mid in range(1, int(masks.max()) + 1):
        m = masks == mid
        area = int(m.sum())
        if area < min_area:
            continue
        ys, xs = np.nonzero(m)
        if ys.min() == 0 or xs.min() == 0 or ys.max() == m.shape[0] - 1 or xs.max() == m.shape[1] - 1:
            continue
        cells.append({"mid": mid, "cy": int(ys.mean()), "cx": int(xs.mean()), "area": area})
    if len(cells) > max_cells:                           # 사진 전체에서 고르게 고름
        idx = np.linspace(0, len(cells) - 1, max_cells).round().astype(int)
        cells = [cells[i] for i in idx]
    return cells


def draw(img: np.ndarray, masks: np.ndarray, cells: list[dict], preds: list) -> Image.Image:
    vis = (np.stack([img] * 3, -1) * 255).astype(np.uint8)
    for c, p in zip(cells, preds):
        e = outline(masks == c["mid"])
        for _ in range(2):                                   # 테두리 두껍게
            e = e | np.roll(e, 1, 0) | np.roll(e, -1, 0) | np.roll(e, 1, 1) | np.roll(e, -1, 1)
        vis[e] = ALIVE if p == "1" else DEAD if p == "0" else UNK
    im = Image.fromarray(vis)
    scale = 1024 / im.width
    im = im.resize((1024, int(im.height * scale)))
    d = ImageDraw.Draw(im)
    try:
        font = ImageFont.load_default(size=22)
    except TypeError:                                        # 오래된 Pillow
        font = ImageFont.load_default()
    for i, (c, p) in enumerate(zip(cells, preds), 1):
        col = ALIVE if p == "1" else DEAD if p == "0" else UNK
        d.text((c["cx"] * scale + 10, c["cy"] * scale - 12), str(i), fill=col, font=font,
               stroke_width=3, stroke_fill=(255, 255, 255))
    return im


async def analyze(file, diameter, max_cells, skill_name, progress=gr.Progress()):
    if file is None:
        raise gr.Error("사진을 올려 주세요.")
    path = file if isinstance(file, str) else file.name
    progress(0.05, desc="사진 읽는 중")
    img = load_image(path)
    progress(0.15, desc="세포 분할 중 (Cellpose)")
    masks, how = get_masks(img, path, diameter)
    cells = pick_cells(masks, 300, int(max_cells))
    if not cells:
        raise gr.Error("판정할 세포를 찾지 못했습니다. 세포 지름 값을 바꿔 보세요.")

    tmp = Path(tempfile.mkdtemp(prefix="cell_demo_"))
    tasks = []
    for i, c in enumerate(cells, 1):
        f = tmp / f"cell_{i:03d}.png"
        Image.fromarray((crop(img, c["cy"], c["cx"], 128) * 255).astype(np.uint8)).save(f)
        tasks.append({"id": f"cell_{i:03d}", "image": str(f), "answer": "1", "source": Path(path).name})

    skills_dir = SKILLS[skill_name] or tmp / "no_skill"
    (tmp / "no_skill").mkdir(exist_ok=True)
    done = 0

    async def one(t):
        nonlocal done
        tr = await agent.solve(t, skills_dir)
        done += 1
        progress(0.2 + 0.75 * done / len(tasks), desc=f"세포 판정 중 {done}/{len(tasks)}")
        return tr

    traces = await asyncio.gather(*(one(t) for t in tasks))
    preds = [t["prediction"] for t in traces]

    rows = []
    for i, (c, t) in enumerate(zip(cells, traces), 1):
        try:
            j = llm.parse_json(t["response"])
        except Exception:
            j = {}
        lab = {"1": "생존", "0": "사멸"}.get(t["prediction"], "판정 실패")
        rows.append([i, lab, c["area"], " / ".join(j.get("observation", [])[:3]), " / ".join(j.get("description", [])[:3])])
    alive, dead = preds.count("1"), preds.count("0")
    rate = 100 * alive / max(1, alive + dead)
    summary = (f"### 생존율 {rate:.1f}%  (생존 {alive} · 사멸 {dead}"
               + (f" · 판정 실패 {len(preds) - alive - dead}" if len(preds) - alive - dead else "") + ")\n"
               f"- 분할: {how}, 전체 {int(masks.max())}개 중 판정한 세포 {len(cells)}개 (가장자리·작은 조각 제외)\n"
               f"- 스킬: {skill_name}\n"
               f"- 파란 테두리 = 생존, 주황 테두리 = 사멸. 번호는 아래 표와 같음\n"
               f"- ⚠ 교차검증 기준 balanced accuracy 약 64%의 연구용 결과로, 실제 판정을 대신할 수 없음")
    gallery = [(str(tmp / f"cell_{i:03d}.png"), f"{i}. {r[1]}") for i, r in enumerate(rows[:24], 1)]
    progress(1.0)
    return draw(img, masks, cells, preds), summary, rows, gallery


def build():
    train = [json.loads(l) for l in open(TRAIN, encoding="utf-8")]
    agent.prepare(train)                                  # 실험과 같은 예시 사진 (생존 1, 사멸 1)
    examples = [str(p) for p in sorted((ROOT / "manual/images").glob("*.tif"))][:2]
    with gr.Blocks(title="무염색 세포 생존 판별 데모") as app:
        gr.Markdown("# 무염색 세포 생존 판별 데모\n명시야 사진 → Cellpose 분할 → Qwen3.5-4B + WikiSkill 스킬 → 세포별 생존/사멸과 생존율")
        with gr.Row():
            with gr.Column(scale=1):
                inp = gr.File(label="명시야 사진 (TIFF / PNG / JPG)", file_types=[".tif", ".tiff", ".png", ".jpg", ".jpeg"])
                diameter = gr.Slider(0, 150, value=60, step=5, label="세포 지름 (px, 0 = 자동)")
                max_cells = gr.Slider(5, 150, value=40, step=5, label="판정할 최대 세포 수 (많을수록 오래 걸림)")
                skill = gr.Dropdown(list(SKILLS), value=list(SKILLS)[1] if len(SKILLS) > 1 else list(SKILLS)[0], label="사용할 스킬 (SKILL.md)")
                btn = gr.Button("분석", variant="primary")
                if examples:
                    gr.Examples(examples, inputs=inp, label="예시 사진")
            with gr.Column(scale=2):
                out_img = gr.Image(label="판정 결과", type="pil")
                out_md = gr.Markdown()
        out_tab = gr.Dataframe(headers=["번호", "판정", "면적(px)", "관찰", "근거"], label="세포별 판정과 근거", wrap=True)
        out_gal = gr.Gallery(label="세포 이미지 (앞 24개)", columns=8, height=320)
        btn.click(analyze, [inp, diameter, max_cells, skill], [out_img, out_md, out_tab, out_gal])
    return app


if __name__ == "__main__":
    build().queue().launch(server_name="127.0.0.1", server_port=int(os.getenv("PORT", "7860")))
