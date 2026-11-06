"""반례 val 생성: catch-all이 없는 val 문제에서 오답 보기 하나를 catch-all 문장으로 교체 (정답은 그대로).

control_catchall.py(test용 대조 실험)와 같은 방식을 val에만 적용한다. test 정보는 쓰지 않는다.
실행:  python make_cf_val.py        → data/livemath/val_cf.jsonl
"""
import json
import random
from collections import Counter
from pathlib import Path

from control_catchall import CATCH, PAT, split_options
from harness.evaluate import load_split

DATA = Path("data/livemath")


def build(seed: int = 0) -> list[dict]:
    rng = random.Random(seed)
    out = []
    for t in load_split(DATA, "val"):
        if PAT.search(t["input"]):
            continue
        head, opts = split_options(t["input"])
        wrong = [l for l, _ in opts if l != t["answer"]]
        lab = rng.choice(wrong)
        new = [(l, CATCH if l == lab else b) for l, b in opts]
        assert len(new) == len(opts) and t["answer"] in [l for l, _ in new]
        out.append({**t, "id": t["id"].replace("val_", "valcf_"), "orig_id": t["id"],
                    "input": head + "\n\n" + "\n".join(f"({l}) {b}" for l, b in new),
                    "catch_label": lab})
    return out


if __name__ == "__main__":
    items = build()
    with open(DATA / "val_cf.jsonl", "w", encoding="utf-8") as f:
        for t in items:
            f.write(json.dumps(t, ensure_ascii=False) + "\n")
    print(f"반례 val {len(items)}개 → {DATA / 'val_cf.jsonl'}")
    print("정답 위치:", dict(sorted(Counter(t["answer"] for t in items).items())))
    print("가짜 catch-all 위치:", dict(sorted(Counter(t["catch_label"] for t in items).items())))
