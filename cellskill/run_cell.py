"""세포 생사 판별: VLM 단독(noskill) vs VLM + WikiSkill.

예)
  python cellskill/make_cell_splits.py --src "<brightfield 폴더>" --out cellskill/data/jimt1_sample
  python cellskill/run_cell.py --data cellskill/data/jimt1_sample --method noskill   --seed 0
  python cellskill/run_cell.py --data cellskill/data/jimt1_sample --method wikiskill --seed 0
환경변수: GEMINI_API_KEY (필수), WIKISKILL_MOCK=1 (API 없이 흐름 점검), WIKISKILL_CONCURRENCY
"""
import argparse
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))   # cellskill/ 안의 config, llm, engine, harness

import config  # noqa: E402
import llm  # noqa: E402
from engine import agent  # noqa: E402
from harness.loop import run_noskill, run_wikiskill  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", choices=["noskill", "wikiskill"], required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--iters", type=int, default=config.ITERATIONS)
    ap.add_argument("--out", default="cellskill/runs")
    ap.add_argument("--split", default="test", help="noskill에서 평가할 split (진단은 val)")
    a = ap.parse_args()
    tag = "mock" if config.MOCK else config.MODEL
    inp = ("_c" if agent.CONTRAST else "") + (f"_fs{agent.FEWSHOT}" if agent.FEWSHOT else "")
    inp += ("_feat" if agent.FEATURES else "") + ("_noimg" if agent.NOIMAGE else "")
    sp = f"_{a.split}" if a.method == "noskill" and a.split != "test" else ""
    import os
    if a.method == "wikiskill" and os.getenv("CELL_GATING", "orig") == "veto":
        sp += "_veto"
    ws = Path(a.out) / f"{Path(a.data).name}_{a.method}{inp}{sp}_{tag}_s{a.seed}"
    if (ws / "results.json").exists():
        raise SystemExit(f"{ws} 에 이미 결과가 있습니다. 다른 seed를 쓰거나 폴더를 옮기세요.")
    llm.CACHE_DIR = ws / "cache"
    print(f"model={tag}  run_dir={ws}  concurrency={config.CONCURRENCY}")
    try:
        asyncio.run(run_noskill(a.data, ws, a.seed, a.split) if a.method == "noskill"
                    else run_wikiskill(a.data, ws, a.seed, a.iters))
    except Exception as e:
        print(f"\n중단됨: {type(e).__name__}: {str(e)[:300]}")
        print("같은 명령을 다시 실행하면 받아 둔 응답은 캐시에서 이어집니다.")
        raise SystemExit(1)
