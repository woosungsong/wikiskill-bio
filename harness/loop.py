"""WikiSkill 진화 루프 (논문 Algorithm 1): 풀기 → 위키 정리 → 스킬 제안 → val gating → 기록."""
import difflib
import json
import random
import shutil
import time
from pathlib import Path

import config
import llm
from engine.maintainer import init_wiki, maintain_wiki
from engine.proposer import apply_proposal, propose_skill
from harness.evaluate import evaluate, load_split

TASK_DESC = "multiple-choice mathematical reasoning questions (LiveMathematicianBench)"


def skills_diff(old: Path, new: Path) -> str:
    def dump(d):
        lines = []
        for f in sorted(d.glob("*/SKILL.md")):
            lines += [f"### {f.parent.name}/SKILL.md\n"] + f.read_text(encoding="utf-8").splitlines(True)
        return lines
    return "".join(difflib.unified_diff(dump(old), dump(new), "before", "after"))


def log_impact(wiki: Path, k: int, proposal: dict, diff: str, val: float | None, decision: str):
    with open(wiki / "skill-impact.md", "a", encoding="utf-8") as f:
        f.write(f"\n## Iteration {k}\n- action: {proposal.get('action')} "
                f"'{proposal.get('name', '')}'\n- val score: "
                f"{'n/a' if val is None else f'{val:.3f}'}\n- decision: **{decision}**\n"
                f"- diff:\n```diff\n{diff[:6000]}\n```\n")


async def gate_eval(val: list[dict], val_cf: list[dict], skills_dir: Path, out: Path) -> tuple[float, dict]:
    """gating 점수 계산.
    원래 gating: val 정확도.
    반례 gating: val + 반례 val(catch-all이 오답) 전체 정확도. 두 부분 점수와 가짜 catch-all 선택 수도 기록."""
    if not val_cf:
        acc, _ = await evaluate(val, skills_dir, out)
        return acc, {"val_orig": acc}
    acc, traces = await evaluate(val + val_cf, skills_dir, out)
    to, tc = traces[:len(val)], traces[len(val):]
    info = {"val_orig": sum(t["score"] for t in to) / len(to),
            "val_cf": sum(t["score"] for t in tc) / len(tc),
            "fake_picks": sum(tr["prediction"] == t["catch_label"] for tr, t in zip(tc, val_cf)),
            "n_cf": len(val_cf)}
    return acc, info


async def run_wikiskill(data_dir: str, run_dir: Path, seed: int, iterations: int,
                        gating: str = "orig") -> dict:
    rng = random.Random(seed)
    train, val, test = (load_split(data_dir, s) for s in ("train", "val", "test"))
    val_cf = load_split(data_dir, "val_cf") if gating in ("cf", "veto") else []
    VETO_TOL = 1   # 거부권: 가짜 catch-all 선택이 기준보다 이만큼 넘게 늘면 거절
    run_dir.mkdir(parents=True, exist_ok=True)
    ws = run_dir                      # workspace = raw/ + wiki/ + skills/
    # 재실행(이어하기) 시: cache/만 남기고 이전 상태를 지운 뒤 처음부터 다시 진행.
    # 받아 둔 응답은 캐시에서 그대로 재생되므로 처음 실행과 똑같은 경로를 따라감.
    for d in ("raw", "wiki", "skills", "candidates"):
        if (ws / d).exists():
            shutil.rmtree(ws / d)
    for f in ("results.json", "maintainer_errors.log"):
        if (ws / f).exists():
            (ws / f).unlink()
    wiki, skills = ws / "wiki", ws / "skills"
    skills.mkdir(exist_ok=True)
    init_wiki(wiki)
    history = []
    t0 = time.time()

    # 기준 점수: 스킬 없이 val (반례 gating이면 val + 반례 val)
    best, info = await gate_eval(val, val_cf, skills, ws / "raw/baseline/val")
    cur_orig = info["val_orig"]   # 현재 채택된 스킬의 원래 val 점수 (원래 규칙이라면 어떻게 판단했을지 기록용)
    base_fake = info.get("fake_picks", 0)
    if gating == "veto":
        best = info["val_orig"]      # 거부권 방식은 원래 val로 비교
    print(f"[baseline] gate = {best:.3f}  {info}")
    history.append({"iter": "baseline", "val": best, "decision": "init", **info})

    for k in range(iterations):
        if best >= 1.0:
            print("val 만점 → 조기 종료")
            break
        print(f"\n=== Iteration {k} (best val {best:.3f}) ===")

        # ① 풀기 (Inference Agent, 위키 접근 없음)
        trace_dir = ws / f"raw/iter_{k}/train"
        train_acc, traces = await evaluate(train, skills, trace_dir)
        print(f"  [train] acc = {train_acc:.3f}")

        # ② 위키 정리 (Wiki Maintainer)
        await maintain_wiki(wiki, traces, k, rng)

        # ③ 스킬 제안 (Skill Proposer, ReAct)
        proposal = await propose_skill(ws, trace_dir, traces, TASK_DESC)
        cand = ws / f"candidates/iter_{k}"
        changed = apply_proposal(skills, proposal, cand)
        diff = skills_diff(skills, cand) if changed else ""

        # ④ Gating & Rollback
        info = {}
        if not changed:
            v, decision = None, "no_change"
        else:
            v, info = await gate_eval(val, val_cf, cand, ws / f"raw/iter_{k}/val")
            if val_cf:   # 같은 후보를 원래 규칙(val만)으로 판단했다면?
                info["orig_rule"] = "ACCEPTED" if info["val_orig"] > cur_orig else "REJECTED"
            if gating == "veto":
                ok, score = (info["val_orig"] > best and info["fake_picks"] <= base_fake + VETO_TOL), info["val_orig"]
                if info["val_orig"] > best and not ok:
                    info["vetoed"] = True    # 원래 val은 올랐지만 지름길로 판단되어 거절
            else:
                ok, score = v > best, v
            if ok:
                decision, best = "ACCEPTED", score
                cur_orig = info["val_orig"]
                shutil.rmtree(skills)
                shutil.copytree(cand, skills)
            else:
                decision = "REJECTED"          # 스킬은 그대로 = 롤백. 위키는 유지.
        print(f"  [gate] score = {v if v is None else round(v, 3)} → {decision}  {info}")

        # ⑤ 기록 (위키는 절대 되돌리지 않음)
        log_impact(wiki, k, proposal, diff, v, decision)
        history.append({"iter": k, "train": train_acc, "val": v, "decision": decision, **info,
                        "proposal": {kk: proposal.get(kk) for kk in ("action", "name")}})

    # 최종 test
    test_acc, test_traces = await evaluate(test, skills, ws / "raw/test")
    print(f"\n[final] test = {test_acc:.3f}  (LLM calls {llm.USAGE['calls']}, "
          f"{time.time() - t0:.0f}s)")
    result = {"method": {"orig": "wikiskill", "cf": "wikiskill_cfgate", "veto": "wikiskill_vetogate"}[gating], "gating": gating,
              "seed": seed, "best_val": best, "test": test_acc,
              "test_scores": {t["task_id"]: t["score"] for t in test_traces},
              "history": history, "usage": dict(llm.USAGE),
              "final_skills": [p.parent.name for p in skills.glob("*/SKILL.md")]}
    (ws / "results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


async def run_noskill(data_dir: str, run_dir: Path, seed: int) -> dict:
    test = load_split(data_dir, "test")
    empty = run_dir / "skills"
    empty.mkdir(parents=True, exist_ok=True)
    acc, traces = await evaluate(test, empty, run_dir / "raw/test")
    print(f"[no-skill] test = {acc:.3f}")
    result = {"method": "noskill", "seed": seed, "test": acc,
              "test_scores": {t["task_id"]: t["score"] for t in traces}, "usage": dict(llm.USAGE)}
    (run_dir / "results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result
