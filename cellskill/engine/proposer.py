"""Skill Proposer (요약노트 AI): ReAct 방식으로 위키·trace를 골라 읽고 스킬 수정안 1개를 냅니다."""
import json
import re
import shutil
from pathlib import Path

import config
import llm
from engine.patch import apply_edits
from engine.prompts import SKILL_PROPOSER


def _read(ws: Path, trace_dir: Path, path: str) -> str:
    path = path.strip().lstrip("/")
    if path.startswith("traces/"):
        f = trace_dir / (Path(path).name.removesuffix(".json") + ".json")
    else:
        f = (ws / path).resolve()
        if not str(f).startswith(str(ws.resolve())):
            return "ERROR: path outside workspace"
    if not f.exists():
        return f"ERROR: file not found: {path}"
    if f.is_dir():   # 모델이 폴더 경로를 읽으려 할 때 (Windows에서는 PermissionError가 남) → 목록을 보여줌
        items = sorted(str(q.relative_to(ws.resolve())).replace("\\", "/") for q in f.rglob("*") if q.is_file())
        return f"[directory {path}] files:\n" + ("\n".join(items[:50]) or "(empty)")
    try:
        text = f.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        return f"ERROR: cannot read {path}: {type(e).__name__}"
    if f.suffix == ".json":  # trace는 읽기 쉬운 형태로
        t = json.loads(text)
        text = (f"[{'PASS' if t['score'] >= 1 else 'FAIL'}] pred={t['prediction']} gold={t['answer']}\n"
                f"[QUESTION]\n{t['question']}\n[AGENT RESPONSE]\n{t['response']}")
    return text[:config.TRACE_CHAR_LIMIT]


async def propose_skill(ws: Path, trace_dir: Path, traces: list[dict], task_desc: str) -> dict:
    system = SKILL_PROPOSER.format(task_desc=task_desc, min_traces=config.PROPOSER_MIN_TRACES)
    skills = [p.parent.name for p in (ws / "skills").glob("*/SKILL.md")]
    summary = "\n".join(f"- {t['task_id']}: {'PASS' if t['score'] >= 1 else 'FAIL'} "
                        f"(pred={t['prediction']}, gold={t['answer']})" for t in traces)
    acc = sum(t["score"] for t in traces) / max(1, len(traces))
    first = (f"## Wiki index\n{(ws / 'wiki/index.md').read_text(encoding='utf-8')}\n\n"
             f"## Active skills: {skills or 'none'}\n\n"
             f"## Training outcomes (accuracy {acc:.3f})\n{summary}\n\nBegin.")
    messages = [{"role": "user", "text": first}]
    read_traces: set[str] = set()

    for turn in range(config.PROPOSER_MAX_TURNS):
        try:
            raw = await llm.generate(system, messages, json_mode=True)
        except llm.BadRequest as e:
            if len(messages) > 5:   # 대화가 context를 넘음 → 첫 메시지 + 최근 4개만 남기고 계속
                print(f"  [proposer] 입력이 너무 김 → 앞쪽 대화 줄여서 계속 ({str(e)[:80]})")
                messages = messages[:1] + messages[-4:]
                if messages[1]["role"] == "model":
                    messages = messages[:1] + messages[2:]
                continue
            print(f"  [proposer] 입력이 너무 김 → no_action ({str(e)[:80]})")
            return {"action": "no_action"}
        messages.append({"role": "model", "text": raw})
        try:
            step = llm.parse_json(raw)
        except Exception:
            messages.append({"role": "user", "text": "ERROR: respond with ONE valid JSON object."})
            continue

        tool, args = step.get("tool"), step.get("args", {}) or {}
        if tool == "read_file":
            path = str(args.get("path", ""))
            if path.startswith("traces/"):
                read_traces.add(path)
            obs = _read(ws, trace_dir, path)
            messages.append({"role": "user", "text": f"[read_file {path}]\n{obs}"})
        elif tool == "finish":
            if len(read_traces) < config.PROPOSER_MIN_TRACES:
                messages.append({"role": "user", "text":
                    f"ERROR: you have read {len(read_traces)} traces; read at least "
                    f"{config.PROPOSER_MIN_TRACES} before finishing."})
                continue
            # 모델이 proposal을 args 안에 넣기도, 밖(최상위)에 넣기도, args 자체에 바로 쓰기도 함 → 셋 다 받음
            proposal = (args.get("proposal") or step.get("proposal")
                        or (args if "action" in args else {}) or {})
            pname = re.sub(r"[^a-zA-Z0-9_\-]", "_", str(proposal.get("name", "")))
            if proposal.get("action") == "patch" and pname not in skills:
                # 거절된 후보는 skills/에 없으므로 patch할 수 없음 → 다시 요청 (기존 실행에서는 발생하지 않은 경우)
                print(f"  [proposer] 활성 스킬이 아닌 '{pname}' patch 시도 → 다시 요청")
                messages.append({"role": "user", "text":
                    f"ERROR: skill '{pname}' is not active (it was rejected at gating or never created). "
                    f"Active skills: {skills or 'none'}. Only active skills can be patched. "
                    f"Use action 'create' with a complete skill_md, or 'no_action'."})
                continue
            print(f"  [proposer] {turn + 1}턴, trace {len(read_traces)}개 읽음 → "
                  f"{proposal.get('action')} {proposal.get('name', '')}")
            return proposal
        else:
            messages.append({"role": "user", "text": f"ERROR: unknown tool {tool!r}"})

    print("  [proposer] 최대 턴 도달 → no_action")
    return {"action": "no_action"}


def apply_proposal(skills_dir: Path, proposal: dict, out_dir: Path) -> bool:
    """현재 스킬을 out_dir에 복사한 뒤 수정안을 적용. 변경이 있으면 True."""
    if out_dir.exists():
        shutil.rmtree(out_dir)
    shutil.copytree(skills_dir, out_dir)
    action = proposal.get("action")
    name = re.sub(r"[^a-zA-Z0-9_\-]", "_", str(proposal.get("name", "")))
    if action == "create" and name and proposal.get("skill_md"):
        d = out_dir / name
        d.mkdir(parents=True, exist_ok=True)
        (d / "SKILL.md").write_text(proposal["skill_md"], encoding="utf-8")
        (d / "PURPOSE.md").write_text(proposal.get("purpose_md", ""), encoding="utf-8")
        return True
    if action == "patch" and name and (out_dir / name / "SKILL.md").exists():
        f = out_dir / name / "SKILL.md"
        old = f.read_text(encoding="utf-8")
        new = apply_edits(old, proposal.get("edits", []))
        f.write_text(new, encoding="utf-8")
        return new != old
    return False
