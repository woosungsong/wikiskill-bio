"""결과 집계와 paired bootstrap 검정 (논문 부록 C).

사용법: python -m harness.stats runs/livemath_noskill_s0 runs/livemath_wikiskill_s0 ...
같은 방법의 여러 seed는 문제별 점수를 평균낸 뒤 비교합니다.
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path


def load(run_dirs):
    by_method = defaultdict(list)
    for d in run_dirs:
        r = json.loads((Path(d) / "results.json").read_text(encoding="utf-8"))
        by_method[r["method"]].append(r)
    return by_method


def per_task_mean(results):
    ids = results[0]["test_scores"].keys()
    return {i: sum(r["test_scores"][i] for r in results) / len(results) for i in ids}


def paired_bootstrap(a: dict, b: dict, n=1000, seed=0):
    """b가 a보다 낫다는 차이가 우연일 확률(p)을 근사."""
    ids = sorted(set(a) & set(b))
    rng = random.Random(seed)
    obs = sum(b[i] - a[i] for i in ids) / len(ids)
    worse = 0
    for _ in range(n):
        s = [rng.choice(ids) for _ in ids]
        if sum(b[i] - a[i] for i in s) / len(s) <= 0:
            worse += 1
    return obs, worse / n


if __name__ == "__main__":
    groups = load(sys.argv[1:])
    print(f"{'method':<12}{'runs':>5}{'test mean':>11}{'per-run':>30}")
    for m, rs in groups.items():
        accs = [r["test"] for r in rs]
        print(f"{m:<12}{len(rs):>5}{sum(accs)/len(accs):>11.3f}   {', '.join(f'{x:.3f}' for x in accs)}")
    if "noskill" in groups and "wikiskill" in groups:
        diff, p = paired_bootstrap(per_task_mean(groups["noskill"]), per_task_mean(groups["wikiskill"]))
        print(f"\nWikiSkill - NoSkill = {diff:+.3f}, paired bootstrap p = {p:.3f} "
              f"({'유의함' if p < 0.05 else '유의하지 않음'}, p<0.05 기준)")
