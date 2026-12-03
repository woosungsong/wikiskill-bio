"""HaCaT 수동 라벨 → cellskill 형식 train/val/test jsonl.

사진이 1~2장뿐일 때를 위해 '세포 단위' 층화 분할을 지원한다 (생존/사멸 비율을 split마다 같게).
사진이 여러 장이면 --by image 로 같은 사진의 세포가 한 split에만 들어가게 할 것 (더 엄격).

실행 (crops 폴더가 있는 PC에서):
  python cellskill/make_hacat_splits.py --cells <manual/cells 폴더> --labels <labels_song.csv> --out cellskill/data/hacat_b2
"""
import argparse
import csv
import json
import random
from collections import defaultdict
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", required=True, help="cells.csv 와 crops/ 가 있는 폴더")
    ap.add_argument("--labels", required=True, help="labels_<이름>.csv")
    ap.add_argument("--out", required=True)
    ap.add_argument("--by", choices=["cell", "image"], default="cell")
    ap.add_argument("--ratio", default="0.4,0.25,0.35", help="train,val,test")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()

    cells = Path(a.cells)
    with open(cells / "cells.csv", encoding="utf-8") as f:
        rows = {r["cell_id"]: r for r in csv.DictReader(f)}
    with open(a.labels, encoding="utf-8") as f:
        labels = {r["cell_id"]: r["label"] for r in csv.DictReader(f) if r["label"] in ("0", "1")}

    items, missing = [], 0
    for c, l in labels.items():
        crop = (cells / "crops" / f"{c}.png").resolve()
        if c not in rows or not crop.exists():
            missing += 1
            continue
        items.append({"id": c, "image": str(crop), "answer": l, "source": rows[c]["image"]})
    if missing:
        print(f"[주의] crop/cells.csv에 없는 라벨 {missing}개 제외")

    r = [float(x) for x in a.ratio.split(",")]
    rng = random.Random(a.seed)
    splits = {"train": [], "val": [], "test": []}
    if a.by == "cell":                      # 클래스별로 섞어서 비율대로 나눔
        for cls in ("0", "1"):
            g = [it for it in items if it["answer"] == cls]
            rng.shuffle(g)
            n_tr, n_va = round(len(g) * r[0]), round(len(g) * r[1])
            splits["train"] += g[:n_tr]; splits["val"] += g[n_tr:n_tr + n_va]; splits["test"] += g[n_tr + n_va:]
    else:
        by_img = defaultdict(list)
        for it in items:
            by_img[it["source"]].append(it)
        imgs = sorted(by_img); rng.shuffle(imgs)
        n_tr, n_va = max(1, round(len(imgs) * r[0])), max(1, round(len(imgs) * r[1]))
        for sp, ims in (("train", imgs[:n_tr]), ("val", imgs[n_tr:n_tr + n_va]), ("test", imgs[n_tr + n_va:])):
            splits[sp] = [it for im in ims for it in by_img[im]]

    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    for sp, its in splits.items():
        rng.shuffle(its)
        with open(out / f"{sp}.jsonl", "w", encoding="utf-8") as f:
            for it in its:
                f.write(json.dumps(it, ensure_ascii=False) + "\n")
        d = sum(i["answer"] == "0" for i in its)
        print(f"  {sp:5s}: 세포 {len(its):4d} (사멸 {d}, 생존 {len(its) - d})")
    print(f"→ {out}  (분할 기준: {a.by})")


if __name__ == "__main__":
    main()
