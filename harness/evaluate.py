"""데이터 로딩, 채점, 문제 묶음 평가 (병렬)."""
import asyncio
import json
from pathlib import Path

from engine.agent import solve


def load_split(data_dir: str | Path, split: str) -> list[dict]:
    with open(Path(data_dir) / f"{split}.jsonl", encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def score(prediction: str | None, answer: str) -> float:
    """LiveMath: 보기 라벨이 정확히 같으면 1, 아니면(형식 오류 포함) 0."""
    return 1.0 if prediction is not None and prediction == str(answer).strip().upper() else 0.0


async def evaluate(tasks: list[dict], skills_dir: Path, out_dir: Path) -> tuple[float, list[dict]]:
    """모든 문제를 병렬로 풀고 trace를 out_dir에 저장(raw layer, 덮어쓰지 않음)."""
    out_dir.mkdir(parents=True, exist_ok=True)

    async def run(t):
        tr = await solve(t, skills_dir)
        tr["score"] = score(tr["prediction"], t["answer"])
        (out_dir / f"{t['id']}.json").write_text(json.dumps(tr, ensure_ascii=False, indent=2),
                                                 encoding="utf-8")
        return tr

    traces = await asyncio.gather(*(run(t) for t in tasks))  # 동시 요청 수는 llm.py의 세마포어가 제한
    return sum(t["score"] for t in traces) / max(1, len(traces)), list(traces)
