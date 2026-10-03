"""실행 진입점.

예)
  python run.py --method noskill   --seed 0
  python run.py --method wikiskill --seed 0 --iters 8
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
    a = ap.parse_args()

    tag = "mock" if config.MOCK else config.MODEL
    run_dir = Path(a.out) / f"{Path(a.data).name}_{a.method}_{tag}_s{a.seed}"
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
            asyncio.run(run_wikiskill(a.data, run_dir, a.seed, a.iters))
    except Exception as e:
        print(f"\n중단됨: {type(e).__name__}: {str(e)[:300]}")
        print(f"(API 호출 {llm.USAGE['calls']}회, 캐시 재사용 {llm.USAGE['cache_hits']}회)")
        print("한도 초과라면 나중에 '같은 명령'을 다시 실행하세요. 받아 둔 응답은 캐시에서 이어집니다.")
        raise SystemExit(1)
