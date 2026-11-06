"""거부권(veto) gating 추가 패치. wikiskill 폴더에서 한 번만 실행:  python patch_veto.py

규칙: 원래 val 점수가 지금까지 최고보다 높고,
      반례 val의 가짜 catch-all 선택 수가 (스킬 없음 기준 + 1) 이하일 때만 채택.
실행:  python run.py --method wikiskill --gating veto --seed 0
"""
from pathlib import Path


def patch(path, pairs):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for a, b in pairs:
        if b in s:
            continue                      # 이미 적용됨
        assert s.count(a) == 1, f"{path}: 바꿀 위치를 찾지 못함 → {a[:50]!r}"
        s = s.replace(a, b)
    p.write_text(s, encoding="utf-8")
    print("수정:", path)


patch("harness/loop.py", [
    ('''    val_cf = load_split(data_dir, "val_cf") if gating == "cf" else []''',
     '''    val_cf = load_split(data_dir, "val_cf") if gating in ("cf", "veto") else []
    VETO_TOL = 1   # 거부권: 가짜 catch-all 선택이 기준보다 이만큼 넘게 늘면 거절'''),
    ('''    cur_orig = info["val_orig"]   # 현재 채택된 스킬의 원래 val 점수 (원래 규칙이라면 어떻게 판단했을지 기록용)''',
     '''    cur_orig = info["val_orig"]   # 현재 채택된 스킬의 원래 val 점수 (원래 규칙이라면 어떻게 판단했을지 기록용)
    base_fake = info.get("fake_picks", 0)
    if gating == "veto":
        best = info["val_orig"]      # 거부권 방식은 원래 val로 비교'''),
    ('''            if v > best:
                decision, best = "ACCEPTED", v''',
     '''            if gating == "veto":
                ok, score = (info["val_orig"] > best and info["fake_picks"] <= base_fake + VETO_TOL), info["val_orig"]
                if info["val_orig"] > best and not ok:
                    info["vetoed"] = True    # 원래 val은 올랐지만 지름길로 판단되어 거절
            else:
                ok, score = v > best, v
            if ok:
                decision, best = "ACCEPTED", score'''),
    ('''    result = {"method": "wikiskill" if gating == "orig" else "wikiskill_cfgate", "gating": gating,''',
     '''    result = {"method": {"orig": "wikiskill", "cf": "wikiskill_cfgate", "veto": "wikiskill_vetogate"}[gating], "gating": gating,'''),
])

patch("run.py", [
    ('''choices=["orig", "cf"], default="orig",''', '''choices=["orig", "cf", "veto"], default="orig",'''),
    ('''    suffix = "_cfgate" if a.gating == "cf" else ""''',
     '''    suffix = {"orig": "", "cf": "_cfgate", "veto": "_vetogate"}[a.gating]'''),
    ('''    if a.gating == "cf" and not''', '''    if a.gating in ("cf", "veto") and not'''),
])

patch("control_catchall.py", [
    ('''    "wikiskill_cfgate_s2": f"runs/livemath_wikiskill_cfgate_{MODEL_TAG}_s2",
}''', '''    "wikiskill_cfgate_s2": f"runs/livemath_wikiskill_cfgate_{MODEL_TAG}_s2",
    "wikiskill_vetogate_s0": f"runs/livemath_wikiskill_vetogate_{MODEL_TAG}_s0",
    "wikiskill_vetogate_s1": f"runs/livemath_wikiskill_vetogate_{MODEL_TAG}_s1",
    "wikiskill_vetogate_s2": f"runs/livemath_wikiskill_vetogate_{MODEL_TAG}_s2",
}'''),
])

patch("compare_gating.py", [
    ('''         "cf": ("livemath_wikiskill_cfgate_{m}_s{s}", "wikiskill_cfgate_s{s}")}''',
     '''         "cf": ("livemath_wikiskill_cfgate_{m}_s{s}", "wikiskill_cfgate_s{s}"),
         "veto": ("livemath_wikiskill_vetogate_{m}_s{s}", "wikiskill_vetogate_s{s}")}'''),
    ('''if done["orig"] and done["cf"]:
    d_fair, p_fair = paired_bootstrap(mean_items(done["orig"], "_fair"), mean_items(done["cf"], "_fair"))
    # 가짜 선택은 낮을수록 좋으므로 부호를 바꿔 '감소량'으로 검정
    neg = lambda d: {i: -v for i, v in d.items()}
    d_fake, p_fake = paired_bootstrap(neg(mean_items(done["orig"], "_fake")), neg(mean_items(done["cf"], "_fake")))
    print(f"\\n공정 세트 정확도 (반례 - 원래) = {d_fair:+.3f}, paired bootstrap p = {p_fair:.3f}")
    print(f"가짜 catch-all 선택률 감소 (원래 - 반례) = {d_fake:+.3f}, paired bootstrap p = {p_fake:.3f}")
    summary["test_fair"] = {"diff": d_fair, "p": p_fair}
    summary["test_fake_reduction"] = {"diff": d_fake, "p": p_fake}''',
     '''neg = lambda d: {i: -v for i, v in d.items()}
for g in ("cf", "veto"):
    if done["orig"] and done[g]:
        d_fair, p_fair = paired_bootstrap(mean_items(done["orig"], "_fair"), mean_items(done[g], "_fair"))
        # 가짜 선택은 낮을수록 좋으므로 부호를 바꿔 '감소량'으로 검정
        d_fake, p_fake = paired_bootstrap(neg(mean_items(done["orig"], "_fake")), neg(mean_items(done[g], "_fake")))
        print(f"\\n[{g}] 공정 세트 정확도 ({g} - 원래) = {d_fair:+.3f}, paired bootstrap p = {p_fair:.3f}")
        print(f"[{g}] 가짜 catch-all 선택률 감소 (원래 - {g}) = {d_fake:+.3f}, paired bootstrap p = {p_fake:.3f}")
        summary[f"{g}_fair"] = {"diff": d_fair, "p": p_fair}
        summary[f"{g}_fake_reduction"] = {"diff": d_fake, "p": p_fake}'''),
])
print("완료. 점검: $env:WIKISKILL_MOCK=1; python run.py --method wikiskill --gating veto --seed 0 --iters 2 --out mocktest; $env:WIKISKILL_MOCK=$null")
