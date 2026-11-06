"""원래 gating vs 반례 gating 비교 (seed 0, 1, 2).

먼저 필요한 것:
  python run.py --method wikiskill --gating cf --seed 0   (1, 2도)
  python control_catchall.py                              (새 실행의 대조 58문제 평가)
실행:  python compare_gating.py   → 표 출력 + runs/gating_compare.json

지표
  test         : 원래 test 124문제 정확도 (catch-all은 항상 정답)
  catch 정답    : catch-all이 정답인 66문제 정확도
  대조          : catch-all이 오답인 58문제 정확도
  가짜 선택      : 대조 58문제에서 가짜 catch-all을 고른 수 (지름길 지표, 낮을수록 좋음)
  공정 세트      : catch 정답 66 + 대조 58 = 124문제 정확도 (실제 판단 지표)
  채택           : 8회 반복 중 채택된 스킬 수
"""
import json
from pathlib import Path

from control_catchall import MODEL_TAG, OUT as CTRL, PAT
from harness.evaluate import load_split
from harness.stats import paired_bootstrap

SEEDS = (0, 1, 2)
GATES = {"orig": ("livemath_wikiskill_{m}_s{s}", "wikiskill_s{s}"),
         "cf": ("livemath_wikiskill_cfgate_{m}_s{s}", "wikiskill_cfgate_s{s}"),
         "veto": ("livemath_wikiskill_vetogate_{m}_s{s}", "wikiskill_vetogate_s{s}")}

test = load_split("data/livemath", "test")
catch_ids = [t["id"] for t in test if PAT.search(t["input"])]
ctrl = {t["id"]: t for t in load_split(CTRL, "test_control")}


def load_seed(gate, s):
    run_tpl, ctrl_tpl = GATES[gate]
    run = Path("runs", run_tpl.format(m=MODEL_TAG, s=s))
    craw = CTRL / ctrl_tpl.format(s=s) / "raw"
    if not (run / "results.json").exists() or not craw.exists():
        return None
    r = json.loads((run / "results.json").read_text(encoding="utf-8"))
    ctr = {i: json.loads((craw / f"{i}.json").read_text(encoding="utf-8")) for i in ctrl}
    fair = {f"catch_{i}": r["test_scores"][i] for i in catch_ids}
    fair.update({f"ctrl_{i}": ctr[i]["score"] for i in ctrl})
    fake = {i: float(ctr[i]["prediction"] == ctrl[i]["catch_label"]) for i in ctrl}
    hist = [h for h in r["history"] if h["iter"] != "baseline"]
    return {"test": r["test"],
            "catch": sum(r["test_scores"][i] for i in catch_ids) / len(catch_ids),
            "ctrl": sum(c["score"] for c in ctr.values()) / len(ctr),
            "fake": int(sum(fake.values())),
            "fair_acc": sum(fair.values()) / len(fair),
            "accepted": sum(h["decision"] == "ACCEPTED" for h in hist),
            "disagree": sum(1 for h in hist if "orig_rule" in h and h["orig_rule"] != h["decision"]),
            "skills": r.get("final_skills", []), "_fair": fair, "_fake": fake}


def mean_items(rows, key):
    ids = rows[0][key].keys()
    return {i: sum(r[key][i] for r in rows) / len(rows) for i in ids}


rows = {g: {s: load_seed(g, s) for s in SEEDS} for g in GATES}
print(f"{'gating':<7}{'seed':>5}{'test':>8}{'catch정답':>10}{'대조':>8}{'가짜선택':>9}{'공정세트':>10}{'채택':>6}{'판단차이':>9}")
for g in GATES:
    for s in SEEDS:
        r = rows[g][s]
        if r is None:
            print(f"{g:<7}{s:>5}   (아직 없음)")
            continue
        print(f"{g:<7}{s:>5}{r['test']:>8.3f}{r['catch']:>10.3f}{r['ctrl']:>8.3f}{r['fake']:>6d}/58"
              f"{r['fair_acc']:>10.3f}{r['accepted']:>6d}{r['disagree'] if g == 'cf' else '-':>9}")

done = {g: [r for r in rows[g].values() if r] for g in GATES}
summary = {}
for g, rs in done.items():
    if rs:
        summary[g] = {k: sum(r[k] for r in rs) / len(rs) for k in ("test", "catch", "ctrl", "fake", "fair_acc", "accepted")}
        summary[g]["n_seeds"] = len(rs)
print()
for g, m in summary.items():
    print(f"{g:<7} 평균({m['n_seeds']}회): test {m['test']:.3f} · 공정 세트 {m['fair_acc']:.3f} · 가짜 선택 {m['fake']:.1f}/58 · 채택 {m['accepted']:.1f}")

neg = lambda d: {i: -v for i, v in d.items()}
for g in ("cf", "veto"):
    if done["orig"] and done[g]:
        d_fair, p_fair = paired_bootstrap(mean_items(done["orig"], "_fair"), mean_items(done[g], "_fair"))
        # 가짜 선택은 낮을수록 좋으므로 부호를 바꿔 '감소량'으로 검정
        d_fake, p_fake = paired_bootstrap(neg(mean_items(done["orig"], "_fake")), neg(mean_items(done[g], "_fake")))
        print(f"\n[{g}] 공정 세트 정확도 ({g} - 원래) = {d_fair:+.3f}, paired bootstrap p = {p_fair:.3f}")
        print(f"[{g}] 가짜 catch-all 선택률 감소 (원래 - {g}) = {d_fake:+.3f}, paired bootstrap p = {p_fake:.3f}")
        summary[f"{g}_fair"] = {"diff": d_fair, "p": p_fair}
        summary[f"{g}_fake_reduction"] = {"diff": d_fake, "p": p_fake}

clean = {g: {s: ({k: v for k, v in r.items() if not k.startswith("_")} if r else None) for s, r in rows[g].items()} for g in GATES}
Path("runs/gating_compare.json").write_text(json.dumps({"per_seed": clean, "summary": summary}, ensure_ascii=False, indent=2), encoding="utf-8")
print("\n→ runs/gating_compare.json")
