"""데이터 로딩, 채점, 평가. 생존/사멸 수가 달라서 gating과 결과는 균형 정확도로 본다."""
import asyncio
import json
from pathlib import Path

from engine.agent import solve


def load_split(data_dir: str | Path, split: str) -> list[dict]:
    with open(Path(data_dir) / f"{split}.jsonl", encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def score(prediction, answer) -> float:
    return 1.0 if prediction is not None and prediction == str(answer) else 0.0


def metrics(traces: list[dict]) -> dict:
    n = len(traces)
    rec = {}
    for c in ("0", "1"):
        sub = [t for t in traces if t["answer"] == c]
        rec[c] = sum(t["score"] for t in sub) / len(sub) if sub else None
    present = [v for v in rec.values() if v is not None]
    return {"n": n, "accuracy": sum(t["score"] for t in traces) / max(1, n),
            "balanced_accuracy": sum(present) / len(present) if present else 0.0,
            "recall_dead": rec["0"], "recall_alive": rec["1"],
            "pred_alive_rate": sum(t["prediction"] == "1" for t in traces) / max(1, n),
            "format_errors": sum(t["prediction"] is None for t in traces)}


async def evaluate(tasks: list[dict], skills_dir: Path, out_dir: Path) -> tuple[float, list[dict]]:
    """반환값의 점수 = 균형 정확도 (gating에 사용). 상세 지표는 metrics(traces)."""
    out_dir.mkdir(parents=True, exist_ok=True)

    async def run(t):
        tr = await solve(t, skills_dir)
        tr["score"] = score(tr["prediction"], t["answer"])
        (out_dir / f"{t['id']}.json").write_text(json.dumps(tr, ensure_ascii=False, indent=2), encoding="utf-8")
        return tr

    traces = list(await asyncio.gather(*(run(t) for t in tasks)))
    return metrics(traces)["balanced_accuracy"], traces
