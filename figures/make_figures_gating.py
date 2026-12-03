"""반례 gating 비교 그래프 G7~G10 (원래 / 반례 점수 / 거부권 gating, seed 0·1·2).

수치 출처: compare_gating.py, control_catchall.py 출력과 vetogate results.json history.
실행: python make_figures_gating.py   (FIG_OUT=폴더, NOTITLE=1 이면 제목 없는 슬라이드용)
"""
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

OUT = Path(os.getenv("FIG_OUT", "figures"))
NOTITLE = os.getenv("NOTITLE") == "1"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "Noto Sans CJK KR", "font.size": 13,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#b9b8b2", "axes.linewidth": 1.0,
    "xtick.color": "#52514e", "ytick.color": "#52514e", "axes.labelcolor": "#52514e",
    "figure.facecolor": "#ffffff", "axes.facecolor": "#ffffff", "savefig.dpi": 200,
})
INK, INK2, MUTED, GRID = "#0b0b0b", "#52514e", "#8a8984", "#e6e5e0"
NEUTRAL, BLUE, ORANGE, AQUA = "#9a9993", "#2a78d6", "#eb6834", "#1baf7a"
EDGE = dict(edgecolor="#ffffff", linewidth=2)

# ── 데이터 (seed 0, 1, 2) ───────────────────────────────
COND = ["스킬 없음", "원래 gating", "반례 점수 gating", "거부권 gating"]
pick_correct = {  # catch-all이 정답인 66문제에서 catch-all을 고른 비율 (= 그 문제들의 정확도)
    "스킬 없음": [1 / 66], "원래 gating": [22 / 66, 18 / 66, 13 / 66],
    "반례 점수 gating": [1 / 66, 2 / 66, 3 / 66], "거부권 gating": [3 / 66, 2 / 66, 3 / 66]}
pick_wrong = {    # catch-all이 오답인 대조 58문제에서 가짜 catch-all을 고른 비율
    "스킬 없음": [0 / 58], "원래 gating": [14 / 58, 9 / 58, 2 / 58],
    "반례 점수 gating": [1 / 58, 1 / 58, 0 / 58], "거부권 gating": [0 / 58, 0 / 58, 0 / 58]}
non_catch = {     # catch-all 보기가 없는 원래 test 58문제 정확도
    "스킬 없음": [35 / 58], "원래 gating": [32 / 58, 36 / 58, 34 / 58],
    "반례 점수 gating": [35 / 58, 34 / 58, 35 / 58], "거부권 gating": [34 / 58, 39 / 58, 34 / 58]}
test_acc = {
    "스킬 없음": [36 / 124], "원래 gating": [54 / 124, 54 / 124, 47 / 124],
    "반례 점수 gating": [36 / 124, 36 / 124, 38 / 124], "거부권 gating": [37 / 124, 41 / 124, 37 / 124]}
disc = {c: [a - b for a, b in zip(pick_correct[c], pick_wrong[c])] for c in COND}

mean = lambda v: sum(v) / len(v)
pct = lambda v: [x * 100 for x in v]


def style(ax, ylabel, ymax=None, ymin=0):
    ax.yaxis.grid(True, color=GRID, linewidth=1)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0)
    ax.set_ylabel(ylabel)
    if ymax is not None:
        ax.set_ylim(ymin, ymax)


def title(fig, t, sub=None):
    if NOTITLE:
        return
    fig.text(0.04, 0.95, t, fontsize=17, fontweight="bold", color=INK, va="top")
    if sub:
        fig.text(0.04, 0.885, sub, fontsize=12, color=INK2, va="top")


def seeds(ax, x, vals, color="#3a3936"):
    if len(vals) > 1:
        ax.scatter([x] * len(vals), vals, s=22, color=color, zorder=4, alpha=0.75, linewidth=0)


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)
    print("saved", OUT / name)


seed_handle = Line2D([], [], marker="o", color="w", markerfacecolor="#3a3936", markersize=6, label="seed별 값")

# ── G7: catch-all 선택률 (정답일 때 vs 오답일 때) ─────────
fig, ax = plt.subplots(figsize=(10.5, 5.6))
fig.subplots_adjust(top=0.78 if not NOTITLE else 0.95)
x = np.arange(len(COND)); w = 0.34
for off, data, col, lab in [(-w / 2, pick_correct, BLUE, "catch-all이 정답일 때 고른 비율 (66문제)"),
                            (w / 2, pick_wrong, ORANGE, "catch-all이 오답일 때 고른 비율 (대조 58문제)")]:
    m = [mean(pct(data[c])) for c in COND]
    bars = ax.bar(x + off, m, w, color=col, label=lab, **EDGE)
    for xi, c, b in zip(x, COND, bars):
        seeds(ax, xi + off, pct(data[c]))
        ax.text(b.get_x() + b.get_width() / 2, max([b.get_height()] + pct(data[c])) + 0.8, f"{b.get_height():.1f}%",
                ha="center", va="bottom", fontsize=11.5, color=INK)
ax.set_xticks(x, COND)
style(ax, "선택 비율 (%)", 42)
ax.legend(handles=ax.get_legend_handles_labels()[0] + [seed_handle], frameon=False, loc="upper right", fontsize=11.5)
title(fig, "gating 방식별 catch-all 선택 (seed 3회 평균)",
      "반례를 쓴 두 방식 모두 가짜 catch-all 선택을 거의 0으로 줄였지만, 정답일 때 고르는 비율도 스킬 없음 수준으로 돌아감")
save(fig, "G7_gating_catchall_picks.png")

# ── G8: 구별 지수 ────────────────────────────────────────
fig, ax = plt.subplots(figsize=(9, 5.2))
fig.subplots_adjust(top=0.76 if not NOTITLE else 0.95)
m = [mean(disc[c]) for c in COND]
bars = ax.bar(COND, m, width=0.55, color=[NEUTRAL, BLUE, "#9cc1ec", "#9cc1ec"], **EDGE)
for xi, c, b in zip(range(len(COND)), COND, bars):
    seeds(ax, xi, disc[c])
    ax.text(b.get_x() + b.get_width() / 2, max([b.get_height()] + disc[c]) + 0.006, f"{b.get_height():.3f}",
            ha="center", va="bottom", fontsize=12, color=INK)
style(ax, "구별 지수", 0.20)
ax.legend(handles=[seed_handle], frameon=False, loc="upper right", fontsize=11.5)
title(fig, "catch-all 구별 지수 = 정답일 때 선택률 − 오답일 때 선택률",
      "0이면 무작정 고르거나 안 고름, 1이면 완벽 구별. 원래 스킬에는 약간의 구별 능력과 지름길이 섞여 있었음")
save(fig, "G8_discrimination_index.png")

# ── G9: 거부권 gating 후보 (가짜 선택 vs val 향상) ──────────
# (seed, iter, 원래 val, 반례 val 14문제 중 가짜 선택, 결정) / 기준 val: s0 0.444, s1 0.500, s2 0.389
base = {0: 0.444, 1: 0.500, 2: 0.389}
cands = [(0, 0, 0.556, 0, "A"), (0, 1, 0.611, 2, "V"), (0, 2, 0.444, 5, "R"),
         (1, 0, 0.500, 0, "R"), (1, 1, 0.556, 7, "V"), (1, 5, 0.722, 3, "V"),
         (2, 3, 0.500, 0, "A"), (2, 4, 0.500, 0, "R"), (2, 5, 0.500, 1, "R")]
fig, ax = plt.subplots(figsize=(9.5, 5.6))
fig.subplots_adjust(top=0.78 if not NOTITLE else 0.95)
ax.axvspan(-0.5, 1.5, color="#eef4fc", zorder=0)
ax.text(0.5, 35.5, "허용 범위\n(기준 + 1개 이하)", ha="center", va="top", fontsize=11, color=BLUE)
ax.axhline(0, color=MUTED, linewidth=1, linestyle=(0, (4, 3)))
sty = {"A": dict(color=BLUE, marker="o", label="채택"),
       "V": dict(color=ORANGE, marker="X", label="거부권으로 거절 (val은 올랐지만 가짜 선택 많음)"),
       "R": dict(color=NEUTRAL, marker="o", label="거절 (그때까지 최고 val을 넘지 못함)")}
groups = {}
for s, it, v, f, d in cands:
    key = (f, round((v - base[s]) * 100))
    dx = 0.16 * len(groups.get(key, []))
    groups.setdefault(key, []).append(f"s{s}·{it}")
    ax.scatter(f + dx, (v - base[s]) * 100, s=110, zorder=3, edgecolor="#ffffff", linewidth=1.5,
               **{k: vv for k, vv in sty[d].items() if k != "label"})
for (f, g), names in groups.items():
    below = len(names) > 1          # 여러 점이 겹친 묶음은 아래쪽에 라벨
    ax.annotate(", ".join(names), (f, g), textcoords="offset points",
                xytext=(-6, -22) if below else (9, 5), fontsize=10.5, color=INK2)
ax.set_xlim(-0.5, 7.8); ax.set_xticks(range(8))
style(ax, "원래 val 향상 (%p, 기준 대비)", 38, -8)
ax.set_xlabel("반례 val 14문제 중 가짜 catch-all 선택 수")
ax.legend(handles=[Line2D([], [], linestyle="", markersize=10, markeredgecolor="#ffffff", **{k: v for k, v in sty[d].items()})
                   for d in ("A", "V", "R")], frameon=False, loc="upper right", fontsize=11)
title(fig, "거부권 gating 후보 9개: val을 가장 크게 올린 후보는 가짜 catch-all을 고름",
      "점 하나 = 한 반복의 스킬 후보 (s=seed·반복). 지름길 없이 val을 올린 후보는 +11%p 이하에 그침")
save(fig, "G9_veto_candidates.png")

# ── G10: test 정확도 분해 ─────────────────────────────────
fig, ax = plt.subplots(figsize=(10.5, 5.6))
fig.subplots_adjust(top=0.78 if not NOTITLE else 0.95)
groups = [("원래 test 전체 (124)", test_acc), ("catch-all 정답 문제 (66)", pick_correct), ("나머지 문제 (58)", non_catch)]
cols = [NEUTRAL, BLUE, "#7fb0e6", "#c4dbf3"]
x = np.arange(len(groups)); w = 0.2
for i, c in enumerate(COND):
    vals = [mean(pct(g[c])) for _, g in groups]
    b = ax.bar(x + (i - 1.5) * w, vals, w, color=cols[i], label=c, **EDGE)
    for xi, (_, g), bb in zip(x, groups, b):
        seeds(ax, xi + (i - 1.5) * w, pct(g[c]))
        ax.text(bb.get_x() + bb.get_width() / 2, max([bb.get_height()] + pct(g[c])) + 0.8, f"{bb.get_height():.1f}",
                ha="center", va="bottom", fontsize=10.5, color=INK)
ax.set_xticks(x, [g for g, _ in groups])
style(ax, "정확도 (%)", 78)
ax.legend(handles=ax.get_legend_handles_labels()[0] + [seed_handle], frameon=False, ncol=5,
          loc="upper left", bbox_to_anchor=(0, 1.06), fontsize=11)
title(fig, "정확도 차이는 catch-all 문제에서만 발생",
      "나머지 문제 정확도는 네 조건 모두 58.6~61.5%로 비슷함 → 반례 gating이 없앤 향상은 대부분 catch-all 선택에서 나온 것")
save(fig, "G10_test_breakdown.png")
