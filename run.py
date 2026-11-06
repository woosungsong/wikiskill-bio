"""실행 진입점.

예)
  python run.py --method noskill   --seed 0
  python run.py --method wikiskill --seed 0 --iters 8
  python run.py --method wikiskill --gating cf --seed 0     (반례 gating, 먼저 python make_cf_val.py)
"""
import argparse
import asyncio
from pathlib import Path

import config
import llm
from harness.loop import run_noskill, run_wikiskill

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", choices=["noskill", "wikiskill"], required=True)
    ap.add_argument("--data", default="data/livemath")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--iters", type=int, default=config.ITERATIONS)
    ap.add_argument("--out", default="runs")
    ap.add_argument("--gating", choices=["orig", "cf", "veto"], default="orig",
                    help="orig: val로만 채택 판단 / cf: val + 반례 val(catch-all이 오답)로 판단")
    a = ap.parse_args()

    tag = "mock" if config.MOCK else config.MODEL
    suffix = {"orig": "", "cf": "_cfgate", "veto": "_vetogate"}[a.gating]
    run_dir = Path(a.out) / f"{Path(a.data).name}_{a.method}{suffix}_{tag}_s{a.seed}"
    if a.gating in ("cf", "veto") and not (Path(a.data) / "val_cf.jsonl").exists():
        raise SystemExit("반례 val이 없습니다. 먼저 python make_cf_val.py 를 실행하세요.")
    if (run_dir / "results.json").exists():
        raise SystemExit(f"{run_dir} 에 이미 결과가 있습니다. 다른 seed를 쓰거나 폴더를 옮기세요.")
    llm.CACHE_DIR = run_dir / "cache"
    if llm.CACHE_DIR.exists():
        print("이전 실행의 캐시가 있습니다 → 이미 받은 응답은 재사용하고 이어서 진행합니다.")
    print(f"model={tag}  run_dir={run_dir}  concurrency={config.CONCURRENCY}  rpm={config.RPM or '제한없음'}")

    try:
        if a.method == "noskill":
            asyncio.run(run_noskill(a.data, run_dir, a.seed))
        else:
            asyncio.run(run_wikiskill(a.data, run_dir, a.seed, a.iters, a.gating))
    except Exception as e:
        print(f"\n중단됨: {type(e).__name__}: {str(e)[:300]}")
        print(f"(API 호출 {llm.USAGE['calls']}회, 캐시 재사용 {llm.USAGE['cache_hits']}회)")
        print("한도 초과라면 나중에 '같은 명령'을 다시 실행하세요. 받아 둔 응답은 캐시에서 이어집니다.")
        raise SystemExit(1)
