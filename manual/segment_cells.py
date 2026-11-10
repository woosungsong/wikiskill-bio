"""10× 명시야 TIFF → Cellpose로 세포 분할 → 세포마다 잘라 저장 (수동 라벨링 준비).

  pip install cellpose tifffile
  python manual/segment_cells.py --src "<TIFF 폴더>" --out manual/cells --diameter 60

- 사진 가장자리에 걸린 세포, 너무 작은 것(찌꺼기)은 제외
- 출력: cells/crops/<cell_id>.png (128×128, 세포 테두리 표시 없는 원본 조각)
        cells/context/<cell_id>.png (주변 256×256 + 이 세포 테두리, 라벨링 때 참고용)
        cells/cells.csv (cell_id, image, mask_id, 위치, 면적, 원형도)
- 처음엔 --limit 2 로 사진 2장만 해 보고 cells/check_*.png 로 분할이 잘 됐는지 확인하세요.
"""
import argparse
import csv
from pathlib import Path

import numpy as np
from PIL import Image


def load(path):
    import tifffile
    a = tifffile.imread(str(path)).astype(np.float32)
    if a.ndim > 2:
        a = a.reshape(-1, *a.shape[-2:])[0]
    lo, hi = np.percentile(a, [0.5, 99.5])
    return np.clip((a - lo) / (hi - lo + 1e-9), 0, 1)


def segment(img, diameter, gpu):
    from cellpose import models
    try:                                   # Cellpose 3 (cyto3)
        model = models.CellposeModel(gpu=gpu, model_type="cyto3")
    except TypeError:                      # Cellpose 4 (cpsam): model_type 없음
        model = models.CellposeModel(gpu=gpu)
    out = model.eval(img, diameter=diameter or None, channels=[0, 0]) if _has_channels(model) \
        else model.eval(img, diameter=diameter or None)
    return out[0]


def _has_channels(model):
    import inspect
    return "channels" in inspect.signature(model.eval).parameters


def outline(mask):
    m = mask.astype(bool)
    edge = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1))
    return edge


def crop(a, cy, cx, size):
    h = size // 2
    pad = np.pad(a, h, mode="reflect")
    return pad[cy:cy + size, cx:cx + size]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--out", default="manual/cells")
    ap.add_argument("--diameter", type=float, default=0, help="세포 지름(픽셀). 0이면 Cellpose가 추정")
    ap.add_argument("--min-area", type=int, default=300, help="이보다 작은 것은 찌꺼기로 보고 제외")
    ap.add_argument("--gpu", action="store_true")
    ap.add_argument("--limit", type=int, default=0, help="앞에서 N장만 (점검용)")
    a = ap.parse_args()
    out = Path(a.out); (out / "crops").mkdir(parents=True, exist_ok=True); (out / "context").mkdir(exist_ok=True)
    files = sorted(p for p in Path(a.src).rglob("*") if p.suffix.lower() in (".tif", ".tiff"))
    if a.limit:
        files = files[: a.limit]
    rows = []
    for f in files:
        img = load(f)
        masks = segment(img, a.diameter, a.gpu)
        np.save(out / f"{f.stem}_masks.npy", masks.astype(np.int32))
        stem = f.name.split(".")[0]
        n_keep = 0
        for mid in range(1, int(masks.max()) + 1):
            m = masks == mid
            area = int(m.sum())
            if area < a.min_area:
                continue
            ys, xs = np.nonzero(m)
            if ys.min() == 0 or xs.min() == 0 or ys.max() == m.shape[0] - 1 or xs.max() == m.shape[1] - 1:
                continue                                  # 사진 가장자리에 걸린 세포 제외
            cy, cx = int(ys.mean()), int(xs.mean())
            perim = max(1, int(outline(m).sum()))
            circ = round(4 * np.pi * area / perim ** 2, 3)
            cid = f"{stem}_{mid:04d}"
            Image.fromarray((crop(img, cy, cx, 128) * 255).astype(np.uint8)).save(out / "crops" / f"{cid}.png")
            ctx = np.stack([crop(img, cy, cx, 256)] * 3, -1)
            e = crop(outline(m).astype(float), cy, cx, 256) > 0
            ctx[e] = [1.0, 0.45, 0.1]
            Image.fromarray((ctx * 255).astype(np.uint8)).save(out / "context" / f"{cid}.png")
            rows.append([cid, f.name, mid, cy, cx, area, circ])
            n_keep += 1
        # 분할 확인용 그림 (테두리 겹쳐 그림)
        vis = np.stack([img] * 3, -1)
        sh = masks != np.roll(masks, 1, 0); sw = masks != np.roll(masks, 1, 1)
        edges = (sh | sw) & (masks > 0)
        vis[edges] = [1.0, 0.45, 0.1]
        Image.fromarray((vis * 255).astype(np.uint8)).resize((1024, 1024)).save(out / f"check_{stem}.png")
        print(f"{f.name}: 분할 {int(masks.max())}개 → 사용 {n_keep}개")
    new = not (out / "cells.csv").exists()
    with open(out / "cells.csv", "a", newline="", encoding="utf-8") as fp:
        w = csv.writer(fp)
        if new:
            w.writerow(["cell_id", "image", "mask_id", "cy", "cx", "area", "circularity"])
        w.writerows(rows)
    print(f"→ {out}/cells.csv ({len(rows)}개 세포), crops/, context/, check_*.png")