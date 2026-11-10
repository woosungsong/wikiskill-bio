"""세포 하나씩 보면서 수동 라벨링 (키보드).

  python manual/label_cells.py --cells manual/cells --name song
  키: 1 = 생존   0 = 사멸   x = 애매(제외)   b = 이전 세포로   q = 저장 후 종료
  - 어느 웰·사진인지 보이지 않게, 무작위 순서로 보여 줌 (판단 쏠림 방지)
  - 중간에 끄고 다시 실행하면 이어서 진행 (labels_<name>.csv)

두 사람 일치율:   python manual/label_cells.py --cells manual/cells --agree song friend
라벨 내보내기:    python manual/label_cells.py --cells manual/cells --export song --out cellskill/data/hacat_manual
"""
import argparse
import csv
import json
import random
from collections import defaultdict
from pathlib import Path

GUIDE = ("1 = 생존: 바닥에 퍼짐, 경계·핵이 보임, 둥글어도 밝은 테두리+쌍으로 붙음(분열)\n"
         "0 = 사멸: 작고 진하게 뭉친 공, 쪼그라듦, 조각남, 속이 비어 보임\n"
         "x = 애매: 판단 안 됨, 찌꺼기, 분할이 잘못됨")


def read_cells(cells: Path):
    with open(cells / "cells.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def read_labels(path: Path):
    if not path.exists():
        return {}
    with open(path, encoding="utf-8") as f:
        return {r["cell_id"]: r["label"] for r in csv.DictReader(f)}


def write_labels(path: Path, labels: dict):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["cell_id", "label"])
        w.writerows(sorted(labels.items()))


def run_gui(cells: Path, name: str, seed: int):
    import matplotlib
    for backend in ("TkAgg", "QtAgg"):
        try:
            matplotlib.use(backend); break
        except Exception:
            continue
    import matplotlib.pyplot as plt
    from PIL import Image
    plt.rcParams["font.family"] = ["Malgun Gothic", "AppleGothic", "Noto Sans CJK KR", "DejaVu Sans"]
    rows = read_cells(cells)
    order = [r["cell_id"] for r in rows]
    random.Random(seed).shuffle(order)
    path = cells / f"labels_{name}.csv"
    labels = read_labels(path)
    todo = [c for c in order if c not in labels]
    state = {"i": 0, "hist": []}
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 6))
    fig.text(0.02, 0.02, GUIDE, fontsize=10, va="bottom")

    def show():
        if state["i"] >= len(todo):
            write_labels(path, labels); plt.close(fig); return
        cid = todo[state["i"]]
        a1.clear(); a2.clear()
        a1.imshow(Image.open(cells / "crops" / f"{cid}.png"), cmap="gray", vmin=0, vmax=255)
        a1.set_title("세포 (확대)"); a1.axis("off")
        a2.imshow(Image.open(cells / "context" / f"{cid}.png")); a2.set_title("주변 (주황 = 이 세포)"); a2.axis("off")
        done = len(labels)
        fig.suptitle(f"{done} / {len(order)} 완료   ·   1 생존 / 0 사멸 / x 애매 / b 뒤로 / q 종료", fontsize=12)
        fig.canvas.draw_idle()

    def on_key(e):
        if e.key in ("1", "0", "x") and state["i"] < len(todo):
            cid = todo[state["i"]]
            labels[cid] = {"1": "1", "0": "0", "x": "-1"}[e.key]
            state["hist"].append(cid); state["i"] += 1
            if len(labels) % 20 == 0:
                write_labels(path, labels)            # 20개마다 자동 저장
            show()
        elif e.key == "b" and state["hist"]:
            cid = state["hist"].pop(); labels.pop(cid, None); state["i"] -= 1; show()
        elif e.key == "q":
            write_labels(path, labels); plt.close(fig)

    fig.canvas.mpl_connect("key_press_event", on_key)
    show(); plt.show()
    write_labels(path, labels)
    print(f"저장: {path} ({len(labels)}개)")


def agree(cells: Path, n1: str, n2: str):
    a, b = read_labels(cells / f"labels_{n1}.csv"), read_labels(cells / f"labels_{n2}.csv")
    both = [c for c in a if c in b and a[c] != "-1" and b[c] != "-1"]
    if not both:
        print("둘 다 라벨을 붙인 세포가 없습니다."); return
    po = sum(a[c] == b[c] for c in both) / len(both)
    pa = sum(a[c] == "1" for c in both) / len(both); pb = sum(b[c] == "1" for c in both) / len(both)
    pe = pa * pb + (1 - pa) * (1 - pb)
    kappa = (po - pe) / (1 - pe) if pe < 1 else 1.0
    print(f"공통 세포 {len(both)}개: 일치율 {po:.1%}, Cohen's kappa {kappa:.2f} (0.6 이상이면 상당히 일치)")


def export(cells: Path, name: str, out: Path, ratio=(0.5, 0.2, 0.3), seed=0):
    """라벨을 cellskill 형식(train/val/test jsonl)으로. 같은 사진의 세포는 한 split에만."""
    rows = {r["cell_id"]: r for r in read_cells(cells)}
    labels = {c: l for c, l in read_labels(cells / f"labels_{name}.csv").items() if l in ("0", "1")}
    by_img = defaultdict(list)
    for c, l in labels.items():
        by_img[rows[c]["image"]].append({"id": c, "image": str((cells / "crops" / f"{c}.png").resolve()),
                                         "answer": l, "source": rows[c]["image"]})
    imgs = sorted(by_img); random.Random(seed).shuffle(imgs)
    n = len(imgs); n_tr = max(1, round(n * ratio[0])); n_va = max(1, round(n * ratio[1]))
    splits = {"train": imgs[:n_tr], "val": imgs[n_tr:n_tr + n_va], "test": imgs[n_tr + n_va:]}
    out.mkdir(parents=True, exist_ok=True)
    for sp, ims in splits.items():
        items = [it for im in ims for it in by_img[im]]
        with open(out / f"{sp}.jsonl", "w", encoding="utf-8") as f:
            for it in items:
                f.write(json.dumps(it, ensure_ascii=False) + "\n")
        d = sum(i["answer"] == "0" for i in items)
        print(f"  {sp:5s}: 세포 {len(items):4d} (사멸 {d}, 생존 {len(items) - d}), 사진 {len(ims)}장")
    print(f"→ {out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", default="manual/cells")
    ap.add_argument("--name", help="라벨링하는 사람 이름 (파일 이름에 사용)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--agree", nargs=2, metavar=("NAME1", "NAME2"))
    ap.add_argument("--export", metavar="NAME")
    ap.add_argument("--out", default="cellskill/data/hacat_manual")
    a = ap.parse_args()
    cells = Path(a.cells)
    if a.agree:
        agree(cells, *a.agree)
    elif a.export:
        export(cells, a.export, Path(a.out))
    else:
        if not a.name:
            raise SystemExit("--name 을 정해 주세요 (예: --name song)")
        run_gui(cells, a.name, a.seed)