"""brightfield/0, brightfield/1 폴더(JIMT-1 형식)에서 train/val/test jsonl 만들기.

같은 원본 이미지(파일 이름 앞 번호)의 조각은 한 split에만 들어가게 나눈다 (조각끼리 겹치므로).
  python cellskill/make_cell_splits.py --src "<brightfield 폴더>" --out cellskill/data/jimt1_sample --ratio 0.3 0.2 0.5
--src 아래에 train/val/test 폴더가 이미 있으면(JIMT-1 원본) 그 split을 그대로 쓴다.

JIMT-1 전체 (약 2만 개)에서 뽑기:
  python cellskill/make_cell_splits.py --src "<live_dead_patches_all\brightfield>" --out cellskill/data/jimt1_full ^
         --n 100 100 0 --max-per-source 4
  → train 100 / val 100 (생존·사멸 반반, 원본 이미지당 최대 4개) / test 원본 전부 (0 = 전부)
"""
import argparse
import json
import random
from collections import defaultdict
from pathlib import Path


def collect(folder: Path):
    items = []
    for lab in ("0", "1"):
        for p in sorted((folder / lab).glob("*.png")):
            items.append({"id": p.stem, "image": str(p.resolve()), "answer": lab, "source": p.stem.split("_")[0]})
    return items


def write(out: Path, name: str, items):
    with open(out / f"{name}.jsonl", "w", encoding="utf-8") as f:
        for it in items:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    d = sum(it["answer"] == "0" for it in items)
    print(f"  {name:5s}: {len(items):4d}개 (사멸 {d}, 생존 {len(items) - d}), 원본 이미지 {len({i['source'] for i in items})}장")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ratio", nargs=3, type=float, default=[0.3, 0.2, 0.5], help="train val test (원본 이미지 기준)")
    ap.add_argument("--per-split-max", type=int, default=0, help="split마다 최대 조각 수 (생존·사멸 반반, 0이면 전부)")
    ap.add_argument("--n", nargs=3, type=int, default=None, metavar=("TRAIN", "VAL", "TEST"),
                    help="split별 조각 수 (생존·사멸 반반). 0이면 그 split은 전부")
    ap.add_argument("--max-per-source", type=int, default=0, help="원본 이미지 하나에서 뽑을 최대 조각 수 (0이면 제한 없음)")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    src, out = Path(a.src), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rng = random.Random(a.seed)
    if (src / "train").exists():
        splits = {s: collect(src / s) for s in ("train", "val", "test")}
    else:
        items = collect(src)
        by_src = defaultdict(list)
        for it in items:
            by_src[it["source"]].append(it)
        # 사멸만 / 생존만 / 섞인 원본 이미지를 각각 비율대로 나눔 → split마다 생존·사멸이 다 들어가게
        kind = lambda its: "".join(sorted({i["answer"] for i in its}))
        groups = defaultdict(list)
        for s, its in by_src.items():
            groups[kind(its)].append(s)
        splits = {"train": [], "val": [], "test": []}
        for g in groups.values():
            rng.shuffle(g)
            n = len(g); n_tr = round(n * a.ratio[0]); n_va = round(n * a.ratio[1])
            for name, ss in (("train", g[:n_tr]), ("val", g[n_tr:n_tr + n_va]), ("test", g[n_tr + n_va:])):
                for s in ss:
                    splits[name] += by_src[s]
    def pick(its, n, cap):
        """생존·사멸 반반으로 n개. 원본 이미지마다 최대 cap개 → 여러 사진에서 고르게."""
        out = []
        for lab in ("0", "1"):
            pool = [i for i in its if i["answer"] == lab]
            rng.shuffle(pool)
            used, sel = defaultdict(int), []
            for i in pool:
                if cap and used[i["source"]] >= cap:
                    continue
                used[i["source"]] += 1
                sel.append(i)
                if len(sel) >= n // 2:
                    break
            if len(sel) < n // 2:
                print(f"  [주의] 라벨 {lab}: 요청 {n // 2}개 중 {len(sel)}개만 확보 (원본 이미지 수 부족)")
            out += sel
        return out

    if a.n:
        for name, n in zip(("train", "val", "test"), a.n):
            if n:
                splits[name] = pick(splits[name], n, a.max_per_source)
    if a.per_split_max:
        for name, its in splits.items():
            half = a.per_split_max // 2
            d = [i for i in its if i["answer"] == "0"]; l = [i for i in its if i["answer"] == "1"]
            rng.shuffle(d); rng.shuffle(l)
            splits[name] = d[:half] + l[:half]
    print(f"→ {out}")
    for name in ("train", "val", "test"):
        write(out, name, splits[name])
