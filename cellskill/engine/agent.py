"""Inference Agent (세포 판별): 스킬을 시스템 프롬프트에 넣고, baseline과 같은 프롬프트 + 이미지로 판별. 위키는 보지 않음."""
import json
import os
import random
import sys
from pathlib import Path

import llm
from engine.prompts import INFERENCE_CELL

sys.path.append(str(Path(__file__).resolve().parents[2]))   # bio-wikiskill 루트 (base_prompt.py)
from base_prompt import PROMPT  # noqa: E402  ← VLM 단독 baseline과 글자까지 같은 프롬프트


# 입력 방식 옵션 (VLM 단독과 WikiSkill에 똑같이 적용)
CONTRAST = os.getenv("CELL_CONTRAST", "0") == "1"          # 밝기 대비 조정 (상하위 1% 기준으로 펼침)
FEWSHOT = int(os.getenv("CELL_FEWSHOT", "0"))              # 라벨별 예시 사진 수 (train에서 고정 선택)
FEATURES = os.getenv("CELL_FEATURES", "0") == "1"          # 질감 수치 텍스트 추가 (features.py)
NOIMAGE = os.getenv("CELL_NOIMAGE", "0") == "1"            # 사진 없이 수치만 (FEATURES와 같이 사용)
CELL_SCHEMA = {   # 친구 base.py와 동일한 출력 스키마
    "type": "object",
    "properties": {
        "result": {"type": "integer", "enum": [0, 1]},
        "observation": {"type": "array", "items": {"type": "string"}, "minItems": 3, "maxItems": 3},
        "description": {"type": "array", "items": {"type": "string"}, "minItems": 3, "maxItems": 3},
    },
    "required": ["result", "observation", "description"],
    "additionalProperties": False,
}
_EXAMPLES = None
_REF = None


def prepare(train: list[dict]):
    """예시 사진과 수치 기준 분포를 train에서 준비 (VLM 단독과 WikiSkill에 똑같이)."""
    global _REF
    if FEWSHOT:
        set_examples(train)
    if FEATURES:
        from features import Reference
        _REF = Reference([t["image"] for t in train])


def set_examples(train: list[dict], k: int = FEWSHOT, seed: int = 1234):
    """train에서 라벨별 k개, 서로 다른 원본 이미지로 예시 고정 (모든 문제에 같은 예시)."""
    global _EXAMPLES
    rng = random.Random(seed)
    ex = []
    for lab in ("1", "0"):
        pool = [t for t in train if t["answer"] == lab]
        rng.shuffle(pool)
        seen = set()
        for t in pool:
            if t.get("source") in seen:
                continue
            seen.add(t.get("source"))
            ex.append(t)
            if sum(e["answer"] == lab for e in ex) >= k:
                break
    _EXAMPLES = ex
    return ex


def _patch(path) -> list[dict]:
    out = [] if NOIMAGE else [{"image": path, "contrast": CONTRAST}]
    if FEATURES and _REF is not None:
        out.append({"text": _REF.text(path)})
    return out


def build_items(task: dict) -> list[dict]:
    items = []
    if FEWSHOT and _EXAMPLES:
        items.append({"text": "Reference examples with known labels (0 = dead, 1 = alive):"})
        for e in _EXAMPLES:
            items += _patch(e["image"])
            items.append({"text": f"Correct result for the example above: {e['answer']} ({'dead' if e['answer'] == '0' else 'alive'})"})
        items.append({"text": "Now classify the following new image."})
    items.append({"text": PROMPT})
    items += _patch(task["image"])
    return items


def load_skill_section(skills_dir: str | Path) -> str:
    files = sorted(Path(skills_dir).glob("*/SKILL.md"))
    if not files:
        return ""
    body = "\n\n".join(f.read_text(encoding="utf-8") for f in files)
    return "## Skills (follow these when applicable)\n" + body + "\n"


def extract_answer(text: str):
    """JSON의 result(0/1)를 문자열 '0'/'1'로. 형식이 틀리면 None (오답 처리)."""
    try:
        d = llm.parse_json(text)
        r = d.get("result", d.get("label"))   # 작은 모델이 예시 문구를 따라 'label' 키를 쓰는 경우 허용
    except Exception:
        return None
    if isinstance(r, str) and r.strip() in ("0", "1"):
        r = int(r.strip())
    return str(r) if r in (0, 1) and not isinstance(r, bool) else None


async def solve(task: dict, skills_dir: str | Path) -> dict:
    system = INFERENCE_CELL.format(skill_section=load_skill_section(skills_dir)).strip()
    text = await llm.generate(system, [{"role": "user", "text": PROMPT, "items": build_items(task)}], json_mode=True, schema=CELL_SCHEMA)
    return {
        "task_id": task["id"],
        "question": f"[bright-field image patch {task['id']} (source image {task.get('source', '?')}); "
                    f"0 = dead, 1 = alive]",
        "response": text,
        "prediction": extract_answer(text),
        "answer": str(task["answer"]),
    }


def format_trace(trace: dict, limit: int) -> str:
    """Maintainer/Proposer에게 보여줄 trace. 이들은 이미지를 보지 않고, 판별 AI의 관찰·이유 글과 정답만 본다."""
    status = "PASS" if trace.get("score", 0) >= 1 else "FAIL"
    s = (f"### Task {trace['task_id']} [{status}] prediction={trace['prediction']} "
         f"ground_truth={trace['answer']} (0 = dead, 1 = alive)\n[INPUT]\n{trace['question']}\n"
         f"[AGENT RESPONSE: observations and reasons]\n{trace['response']}\n")
    return s if len(s) <= limit else s[:limit] + "\n...[truncated]"
