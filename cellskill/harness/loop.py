"""WikiSkill 진화 루프 (세포 판별판). LiveMath 실험과 같은 구조:
풀기 → 위키 정리 → 스킬 제안 → val gating(균형 정확도가 최고보다 높으면 채택) → 기록."""
import difflib
import json
import random
import shutil
import os
import time
from pathlib import Path

import llm
from engine.maintainer import init_wiki, maintain_wiki
from engine.proposer import apply_proposal, propose_skill
from engine import agent
from harness.evaluate import evaluate, load_split, metrics

# 세포용 반례(거부권) gating: 지름길 = "애매하면 생존"처럼 생존 쪽으로 쏠리는 스킬.
# 반례 = 사멸 세포 (생존으로 쏠리면 틀리는 문항). LiveMath의 "가짜 catch-all 선택 ≤ 기준 + 1"과 같은 규칙으로
# "val 사멸 세포를 놓친 수 ≤ 스킬 없음 기준 + 1" 이어야만 채택.
GATING = os.getenv("CELL_GATING", "orig")   # orig | veto
VETO_TOL = 1


def dead_missed(traces: list[dict]) -> int:
    return sum(1 for t in traces if t["answer"] == "0" and t["score"] < 1)


TASK_DESC = ("classification of bright-field microscopy image patches of adherent cells as dead (0) "
             "or alive (1), from visible morphology only")


def skills_diff(old: Path, new: Path) -> str:
    def dump(d):
        lines = []
        for f in sorted(d.glob("*/SKILL.md")):
            lines += [f"### {f.parent.name}/SKILL.md\n"] + f.read_text(encoding="utf-8").splitlines(True)
        return lines
    return "".join(difflib.unified_diff(dump(old), dump(new), "before", "after"))


def log_impact(wiki: Path, k: int, proposal: dict, diff: str, val, decision: str):
    with open(wiki / "skill-impact.md", "a", encoding="utf-8") as f:
        f.write(f"\n## Iteration {k}\n- action: {proposal.get('action')} '{proposal.get('name', '')}'\n"
                f"- val balanced accuracy: {'n/a' if val is None else f'{val:.3f}'}\n- decision: **{decision}**\n"
                f"- diff:\n```diff\n{diff[:6000]}\n```\n")


def reset(ws: Path):
    """재실행 시 cache/만 남기고 지움 → 받아 둔 응답은 캐시에서 그대로 재생."""
    for d in ("raw", "wiki", "skills", "candidates"):
        if (ws / d).exists():
            shutil.rmtree(ws / d)
    for f in ("results.json",):
        if (ws / f).exists():
            (ws / f).unlink()


async def run_wikiskill(data_dir: str, ws: Path, seed: int, iterations: int) -> dict:
    rng = random.Random(seed)
    train, val, test = (load_split(data_dir, s) for s in ("train", "val", "test"))
    agent.prepare(train)
    if agent.FEWSHOT:
        ex_ids = {e["id"] for e in agent._EXAMPLES}
        train = [t for t in train if t["id"] not in ex_ids]   # 예시로 쓴 조각은 풀이 대상에서 제외
    ws.mkdir(parents=True, exist_ok=True)
    reset(ws)
    wiki, skills = ws / "wiki", ws / "skills"
    skills.mkdir(exist_ok=True)
    init_wiki(wiki)
    t0, history = time.time(), []

    best, tr = await evaluate(val, skills, ws / "raw/baseline/val")
    base_missed = dead_missed(tr)
    print(f"[baseline] val 균형 정확도 = {best:.3f}  {metrics(tr)}  gating={GATING} 놓친 사멸={base_missed}")
    history.append({"iter": "baseline", "val": best, "decision": "init", "val_metrics": metrics(tr)})

    for k in range(iterations):
        if best >= 1.0:
            break
        print(f"\n=== Iteration {k} (best val {best:.3f}) ===")
        trace_dir = ws / f"raw/iter_{k}/train"
        train_acc, traces = await evaluate(train, skills, trace_dir)
        print(f"  [train] 균형 정확도 = {train_acc:.3f}")
        await maintain_wiki(wiki, traces, k, rng)
        proposal = await propose_skill(ws, trace_dir, traces, TASK_DESC)
        cand = ws / f"candidates/iter_{k}"
        changed = apply_proposal(skills, proposal, cand)
        diff = skills_diff(skills, cand) if changed else ""
        vm = None
        if not changed:
            v, decision = None, "no_change"
        else:
            v, vt = await evaluate(val, cand, ws / f"raw/iter_{k}/val")
            vm = metrics(vt)
            vm["dead_missed"] = dead_missed(vt)
            ok = v > best and (GATING != "veto" or vm["dead_missed"] <= base_missed + VETO_TOL)
            if v > best and not ok:
                vm["vetoed"] = True      # val은 올랐지만 사멸 세포를 더 놓쳐 거절 (생존 쪽 쏠림)
            if ok:
                decision, best = "ACCEPTED", v
                shutil.rmtree(skills)
                shutil.copytree(cand, skills)
            else:
                decision = "REJECTED"
        extra = "" if vm is None else f"  놓친 사멸={vm['dead_missed']}" + ("  (거부권)" if vm.get("vetoed") else "")
        print(f"  [gate] val = {v if v is None else round(v, 3)} → {decision}{extra}")
        log_impact(wiki, k, proposal, diff, v, decision)
        history.append({"iter": k, "train": train_acc, "val": v, "val_metrics": vm, "decision": decision,
                        "proposal": {kk: proposal.get(kk) for kk in ("action", "name")}})

    _, te = await evaluate(test, skills, ws / "raw/test")
    m = metrics(te)
    print(f"\n[final] test {m}  (LLM calls {llm.USAGE['calls']}, {time.time() - t0:.0f}s)")
    result = {"method": "wikiskill", "gating": GATING, "seed": seed, "best_val": best, "test": m,
              "input": {"contrast": agent.CONTRAST, "fewshot": agent.FEWSHOT, "features": agent.FEATURES, "noimage": agent.NOIMAGE},
              "test_scores": {t["task_id"]: t["score"] for t in te},
              "test_predictions": {t["task_id"]: t["prediction"] for t in te},
              "history": history, "usage": dict(llm.USAGE),
              "final_skills": [p.parent.name for p in skills.glob("*/SKILL.md")]}
    (ws / "results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


async def run_noskill(data_dir: str, ws: Path, seed: int, split: str = "test") -> dict:
    agent.prepare(load_split(data_dir, "train"))
    test = load_split(data_dir, split)
    ws.mkdir(parents=True, exist_ok=True)
    reset(ws)
    (ws / "skills").mkdir(exist_ok=True)
    _, te = await evaluate(test, ws / "skills", ws / "raw/test")
    m = metrics(te)
    print(f"[no-skill] test {m}")
    result = {"method": "noskill", "seed": seed, "split": split, "test": m,
              "input": {"contrast": agent.CONTRAST, "fewshot": agent.FEWSHOT, "features": agent.FEATURES, "noimage": agent.NOIMAGE},
              "test_scores": {t["task_id"]: t["score"] for t in te},
              "test_predictions": {t["task_id"]: t["prediction"] for t in te}, "usage": dict(llm.USAGE)}
    (ws / "results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result
