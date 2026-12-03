"""HaCaT 교차검증 분할 + 사진 간 전이 분할.

  python cellskill/make_hacat_cv.py --cells manual/cells --labels manual/cells/labels_song.csv --out data/hacat_cv

결과
  data_cv/fold0, fold1, fold2 : 세포를 생존/사멸 비율 유지하며 3등분. 각 fold에서 1/3 = test,
                                 나머지 2/3를 train 60% / val 40%로 나눔 → 세 fold의 test를 합치면 322개 전부.
  data_cv/b2_to_live10       : B2 세포로 train/val, live10 세포 전부를 test (처음 보는 사진에서도 되는가).
"""
import argparse
import csv
import json
import os
import random
from pathlib import Path


def load(cells: Path, labels: str):
    with open(cells / "cells.csv", encoding="utf-8") as f:
        rows = {r["cell_id"]: r for r in csv.DictReader(f)}
    with open(labels, encoding="utf-8") as f:
        lab = {r["cell_id"]: r["label"] for r in csv.DictReader(f) if r["label"] in ("0", "1")}
    items = []
    for c, l in lab.items():
        crop = (cells / "crops" / f"{c}.png").resolve()
        if c in rows and crop.exists():
            try:                      # 저장소 루트 기준 상대 경로 (다른 PC에서도 그대로 동작)
                img = os.path.relpath(crop)
            except ValueError:        # Windows에서 드라이브가 다르면 절대 경로
                img = str(crop)
            items.append({"id": c, "image": img.replace("\\", "/"), "answer": l, "source": rows[c]["image"]})
    return items


def strat_split(items, fracs, rng):
    """클래스별로 섞어 fracs 비율로 나눔 (마지막 조각이 나머지)."""
    parts = [[] for _ in fracs]
    for cls in ("0", "1"):
        g = sorted([it for it in items if it["answer"] == cls], key=lambda x: x["id"])
        rng.shuffle(g)
        cut, start = [], 0
        for f in fracs[:-1]:
            n = round(len(g) * f); cut.append(g[start:start + n]); start += n
        cut.append(g[start:])
        for i, c in enumerate(cut):
            parts[i] += c
    return parts


def write(out: Path, splits: dict, rng):
    out.mkdir(parents=True, exist_ok=True)
    for sp, its in splits.items():
        its = list(its); rng.shuffle(its)
        with open(out / f"{sp}.jsonl", "w", encoding="utf-8") as f:
            for it in its:
                f.write(json.dumps(it, ensure_ascii=False) + "\n")
        d = sum(i["answer"] == "0" for i in its)
        print(f"  {out.name:14s} {sp:5s}: {len(its):3d} (사멸 {d})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cells", required=True)
    ap.add_argument("--labels", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    items = load(Path(a.cells), a.labels)
    rng = random.Random(a.seed)
    folds = strat_split(items, [1 / 3, 1 / 3, 1 / 3], rng)
    for k in range(3):
        rest = [it for j in range(3) if j != k for it in folds[j]]
        tr, va = strat_split(rest, [0.6, 0.4], random.Random(a.seed + 10 + k))
        write(Path(a.out) / f"fold{k}", {"train": tr, "val": va, "test": folds[k]}, random.Random(k))
    b2 = [it for it in items if it["source"].startswith("B2")]
    lv = [it for it in items if not it["source"].startswith("B2")]
    tr, va = strat_split(b2, [0.6, 0.4], random.Random(a.seed + 99))
    write(Path(a.out) / "b2_to_live10", {"train": tr, "val": va, "test": lv}, random.Random(99))


if __name__ == "__main__":
    main()
