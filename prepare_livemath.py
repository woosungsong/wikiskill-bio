"""LiveMathematicianBench(Hugging Face)를 data/livemath/{train,val,test}.jsonl 로 변환합니다.

python prepare_livemath.py                       # 기본: 2025-11 ~ 2026-02 (177문제) → 35/18/124
python prepare_livemath.py --months all          # 전체 608문제 사용
"""
import argparse
import json
import random
from collections import Counter
from pathlib import Path

LETTERS = "ABCDEFGHIJKLMNOP"

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--months", default="202511,202512,202601,202602")
    ap.add_argument("--sizes", default="35,18,124")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default="data/livemath")
    args = ap.parse_args()

    from datasets import load_dataset
    d = load_dataset("LiveMathematicianBench/LiveMathematicianBench")["train"]
    months = None if args.months == "all" else set(args.months.split(","))
    rng = random.Random(args.seed)

    items, orig_labels, n_choices = [], Counter(), Counter()
    for r in d:
        if months and r["month"] not in months:
            continue
        m = r["mcq"]
        correct = m["correct_choice"]
        others = [c for c in m["choices"] if c["text"] != correct["text"]]
        orig_labels[correct["label"]] += 1
        # 원본은 정답이 한쪽 라벨에 몰려 있을 수 있어서 보기를 섞고 라벨을 다시 붙임
        opts = [correct["text"]] + [c["text"] for c in others]
        rng.shuffle(opts)
        ans = LETTERS[opts.index(correct["text"])]
        n_choices[len(opts)] += 1
        text = m["question"].strip() + "\n\n" + "\n".join(
            f"({LETTERS[i]}) {t}" for i, t in enumerate(opts))
        items.append({"src_id": f"{r['month']}_{r['no']}", "month": r["month"],
                      "theorem_type": r.get("theorem_type"), "input": text, "answer": ans})

    print(f"사용 월: {sorted(months) if months else '전체'}  →  {len(items)}문제")
    print(f"원본 정답 라벨 분포: {dict(orig_labels)}")
    print(f"보기 개수 분포: {dict(n_choices)}")
    print(f"섞은 뒤 정답 분포: {dict(Counter(i['answer'] for i in items))}")

    n_tr, n_va, n_te = map(int, args.sizes.split(","))
    if n_tr + n_va + n_te != len(items):
        n_tr, n_va = round(len(items) * 0.2), round(len(items) * 0.1)
        n_te = len(items) - n_tr - n_va
        print(f"문제 수가 {len(items)}개라 20/10/70% 비율로 나눕니다.")
    rng.shuffle(items)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    start = 0
    for split, n in [("train", n_tr), ("val", n_va), ("test", n_te)]:
        with open(out / f"{split}.jsonl", "w", encoding="utf-8") as f:
            for j, it in enumerate(items[start:start + n]):
                f.write(json.dumps({"id": f"{split}_{j:03d}", **it}, ensure_ascii=False) + "\n")
        start += n
        print(f"  {split}: {n}개 → {out / (split + '.jsonl')}")
    print("\n확인용 첫 문제:\n" + items[0]["input"][:700] + f"\n정답: {items[0]['answer']}")