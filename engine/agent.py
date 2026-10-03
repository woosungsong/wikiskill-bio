"""Inference Agent (학생 AI): 현재 스킬을 시스템 프롬프트에 모두 넣고 문제를 풉니다. 위키는 보지 않습니다."""
import re
from pathlib import Path

import llm
from engine.prompts import INFERENCE_LIVEMATH


def load_skill_section(skills_dir: str | Path) -> str:
    files = sorted(Path(skills_dir).glob("*/SKILL.md"))
    if not files:
        return ""
    body = "\n\n".join(f.read_text(encoding="utf-8") for f in files)
    return "\n## Skills (follow these when applicable)\n" + body + "\n"


def extract_answer(text: str) -> str | None:
    found = re.findall(r"<answer>\s*\(?([A-Za-z])\)?\s*</answer>", text)
    return found[-1].upper() if found else None


async def solve(task: dict, skills_dir: str | Path) -> dict:
    system = INFERENCE_LIVEMATH.format(skill_section=load_skill_section(skills_dir))
    text = await llm.generate(system, [{"role": "user", "text": task["input"]}])
    return {
        "task_id": task["id"],
        "question": task["input"],
        "response": text,
        "prediction": extract_answer(text),
        "answer": task["answer"],
    }


def format_trace(trace: dict, limit: int) -> str:
    """Maintainer/Proposer에게 보여줄 trace 문자열 (길이 제한)."""
    status = "PASS" if trace.get("score", 0) >= 1 else "FAIL"
    s = (f"### Task {trace['task_id']} [{status}] prediction={trace['prediction']} "
         f"ground_truth={trace['answer']}\n[QUESTION]\n{trace['question']}\n"
         f"[AGENT RESPONSE]\n{trace['response']}\n")
    return s if len(s) <= limit else s[:limit] + "\n...[truncated]"
