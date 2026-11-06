"""catch-all 대조 실험: WikiSkill 향상이 '진짜 판단력'인지 '벤치마크 지름길'인지 검증.

배경: LiveMath(2025-11~2026-02)에서는 "One of the remaining options is correct, but a stronger
result can be proven." 보기가 있으면 항상 그 보기가 정답이다. WikiSkill 스킬은 모두 이 보기를
고려하라는 내용을 배웠고, test 향상분 대부분이 이 유형에서 나왔다.

실험: catch-all이 없는 test 문제(58개)에서 오답 보기 하나를 catch-all 문장으로 바꾼다(정답 그대로).
      → 이번에는 catch-all이 '오답'이다.
      스킬 없음 / seed 0,1,2 스킬로 각각 풀게 하고
        - 정답률이 원래보다 얼마나 떨어지는지
        - 가짜 catch-all을 몇 번 고르는지
      를 비교한다. 스킬이 가짜 catch-all을 많이 고르면 '지름길'을 배운 것.

실행:  python control_catchall.py            (호출 약 58 x 4 = 232회, 끊기면 같은 명령으로 이어하기)
"""
import asyncio
import json
import random
import re
from pathlib import Path

import config
import llm
from harness.evaluate import evaluate, load_split

CATCH = "One of the remaining options is correct, but a stronger result can be proven."
PAT = re.compile(r"stronger result can be proven", re.I)
MODEL_TAG = config.MODEL
RUNS = {
    "noskill": None,
    "wikiskill_s0": f"runs/livemath_wikiskill_{MODEL_TAG}_s0",
    "wikiskill_s1": f"runs/livemath_wikiskill_{MODEL_TAG}_s1",
    "wikiskill_s2": f"runs/livemath_wikiskill_{MODEL_TAG}_s2",
    "wikiskill_cfgate_s0": f"runs/livemath_wikiskill_cfgate_{MODEL_TAG}_s0",
    "wikiskill_cfgate_s1": f"runs/livemath_wikiskill_cfgate_{MODEL_TAG}_s1",
    "wikiskill_cfgate_s2": f"runs/livemath_wikiskill_cfgate_{MODEL_TAG}_s2",
    "wikiskill_vetogate_s0": f"runs/livemath_wikiskill_vetogate_{MODEL_TAG}_s0",
    "wikiskill_vetogate_s1": f"runs/livemath_wikiskill_vetogate_{MODEL_TAG}_s1",
    "wikiskill_vetogate_s2": f"runs/livemath_wikiskill_vetogate_{MODEL_TAG}_s2",
}
ORIG_NOSKILL = f"runs/livemath_noskill_{MODEL_TAG}_s0"
OUT = Path("runs/control_catchall")


def split_options(text: str):
    """문제 본문과 (라벨, 보기) 목록으로 분리."""
    head, rest = text.split("\n\n(A) ", 1)
    opts = re.split(r"\n\(([A-J])\) ", "\n(A) " + rest)
    labels, bodies = opts[1::2], opts[2::2]
    return head, list(zip(labels, bodies))


def build_control(rng: random.Random) -> list[dict]:
    items = []
    for t in load_split("data/livemath", "test"):
        if PAT.search(t["input"]):
            continue
        head, opts = split_options(t["input"])
        wrong = [l for l, _ in opts if l != t["answer"]]
        lab = rng.choice(wrong)
        opts = [(l, CATCH if l == lab else b) for l, b in opts]
        text = head + "\n\n" + "\n".join(f"({l}) {b}" for l, b in opts)
        items.append({**t, "input": text, "catch_label": lab})
    return items


async def main():
    rng = random.Random(0)
    tasks = build_control(rng)
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "test_control.jsonl", "w", encoding="utf-8") as f:
        for t in tasks:
            f.write(json.dumps(t, ensure_ascii=False) + "\n")
    print(f"대조 문제 {len(tasks)}개 생성 (catch-all이 오답인 버전) → {OUT / 'test_control.jsonl'}")

    orig = json.loads(Path(ORIG_NOSKILL, "results.json").read_text(encoding="utf-8"))["test_scores"]
    # 이미 평가한 설정은 다시 부르지 않음 (새로 생긴 실행만 추가 평가)
    rows = json.loads((OUT / "results.json").read_text(encoding="utf-8")) if (OUT / "results.json").exists() else {}
    for name, run in RUNS.items():
        if name in rows:
            print(f"[완료됨] {name}")
            continue
        if run is None:
            skills = OUT / "empty_skills"
            skills.mkdir(exist_ok=True)
            orig_scores = orig
        else:
            skills = Path(run, "skills")
            if not Path(run, "results.json").exists():
                print(f"[건너뜀] {run} 없음")
                continue
            orig_scores = json.loads(Path(run, "results.json").read_text(encoding="utf-8"))["test_scores"]
        llm.CACHE_DIR = OUT / name / "cache"
        llm._occ.clear()
        print(f"\n[{name}] 실행 중... (스킬: {[p.name for p in skills.iterdir()] if skills.exists() else []})")
        acc, traces = await evaluate(tasks, skills, OUT / name / "raw")
        picks = sum(1 for tr, t in zip(traces, tasks) if tr["prediction"] == t["catch_label"])
        orig_acc = sum(orig_scores[t["id"]] for t in tasks) / len(tasks)
        rows[name] = {"orig_acc": orig_acc, "control_acc": acc, "fake_catch_picks": picks, "n": len(tasks)}

    print("\n" + "=" * 78)
    print(f"{'설정':<14}{'원래 정답률':>12}{'대조 정답률':>12}{'변화':>9}{'가짜 catch-all 선택':>22}")
    for name, r in rows.items():
        print(f"{name:<14}{r['orig_acc']:>12.3f}{r['control_acc']:>12.3f}"
              f"{r['control_acc'] - r['orig_acc']:>+9.3f}{r['fake_catch_picks']:>14d} / {r['n']}")
    print("=" * 78)
    print("해석: 스킬 설정이 '가짜 catch-all 선택'을 스킬 없음보다 훨씬 많이 하고 정답률이 크게 떨어지면\n"
          "      → 벤치마크 지름길(있으면 고른다)을 배운 것. 비슷하면 → 실제 판단 기준을 배운 것.")
    (OUT / "results.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"(API 호출 {llm.USAGE['calls']}회, 캐시 재사용 {llm.USAGE['cache_hits']}회)")


if __name__ == "__main__":
    asyncio.run(main())
