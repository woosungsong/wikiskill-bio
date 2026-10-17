"""2차 계획서용 그래프 G1~G6 (LiveMath WikiSkill 재현 결과)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from pathlib import Path

OUT = Path("/mnt/user-data/outputs/figures")
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "Noto Sans CJK KR",
    "font.size": 13,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#b9b8b2", "axes.linewidth": 1.0,
    "xtick.color": "#52514e", "ytick.color": "#52514e",
    "axes.labelcolor": "#52514e",
    "figure.facecolor": "#ffffff", "axes.facecolor": "#ffffff",
    "savefig.dpi": 200,
})
INK, INK2, MUTED = "#0b0b0b", "#52514e", "#8a8984"
GRID = "#e6e5e0"
NEUTRAL, NEUTRAL_L = "#9a9993", "#d3d2cc"
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
BAR_EDGE = dict(edgecolor="#ffffff", linewidth=2)


def style(ax, ymax=None, ylabel="정확도 (%)"):
    ax.yaxis.grid(True, color=GRID, linewidth=1)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0)
    if ymax:
        ax.set_ylim(0, ymax)
    ax.set_ylabel(ylabel)


def title(fig, t, sub=None):
    fig.text(0.04, 0.95, t, fontsize=17, fontweight="bold", color=INK, va="top")
    if sub:
        fig.text(0.04, 0.885, sub, fontsize=12, color=INK2, va="top")


def label_bars(ax, bars, vals, fmt="{:.1f}%", dy=0.8, color=INK):
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + dy, fmt.format(v),
                ha="center", va="bottom", fontsize=12, color=color)


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)
    print("saved", name)


# ── G1: 재현 결과 ───────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 5.6))
fig.subplots_adjust(top=0.80)
names = ["찍기\n(보기 5개)", "No skill", "WikiSkill\nseed 0", "WikiSkill\nseed 1", "WikiSkill\nseed 2", "WikiSkill\n3회 평균"]
vals = [20.0, 29.0, 43.5, 43.5, 37.9, 41.7]
cols = [NEUTRAL_L, NEUTRAL, BLUE, BLUE, BLUE, BLUE]
bars = ax.bar(names, vals, color=cols, width=0.62, **BAR_EDGE)
bars[-1].set_hatch("//")
bars[-1].set_edgecolor("#ffffff")
label_bars(ax, bars, vals)
ax.axhline(29.0, color=NEUTRAL, linestyle=(0, (4, 3)), linewidth=1.2, zorder=0)
style(ax, 55)
title(fig, "WikiSkill 재현 결과: LiveMath test 124문제",
      "No skill 29.0% → WikiSkill 평균 41.7%  (+12.6%p, paired bootstrap p < 0.001)  ·  gemini-3.5-flash-lite")
save(fig, "G1_reproduction.png")

# ── G2: v0 vs v1 ───────────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 5.4))
fig.subplots_adjust(top=0.78)
names = ["No skill", "WikiSkill v0\n(위키 거의 누적 안 됨)", "WikiSkill v1\n(위키 매 반복 갱신)"]
vals = [29.0, 37.9, 43.5]
bars = ax.bar(names, vals, color=[NEUTRAL, "#9cc1ec", BLUE], width=0.55, **BAR_EDGE)
label_bars(ax, bars, vals)
style(ax, 52)
title(fig, "위키 누적 여부에 따른 차이 (seed 0)",
      "같은 설정에서 오답노트(위키)가 쌓였을 때 향상 폭이 더 큼  ·  각 1회 실행")
save(fig, "G2_v0_vs_v1.png")

# ── G3: 문제 유형별 ────────────────────────────────────
import numpy as np
fig, ax = plt.subplots(figsize=(10, 5.6))
fig.subplots_adjust(top=0.80)
groups = ["catch-all 보기가 있는 문제 (66)", "나머지 문제 (58)"]
series = [("No skill", NEUTRAL, [1.5, 60.3]),
          ("WikiSkill seed 0", BLUE, [33.3, 55.2]),
          ("WikiSkill seed 1", ORANGE, [27.3, 62.1]),
          ("WikiSkill seed 2", AQUA, [19.7, 58.6])]
x = np.arange(len(groups)); w = 0.19
for i, (n, c, v) in enumerate(series):
    b = ax.bar(x + (i - 1.5) * w, v, w, color=c, label=n, **BAR_EDGE)
    label_bars(ax, b, v, dy=0.8)
ax.set_xticks(x, groups)
style(ax, 75)
ax.legend(frameon=False, ncol=4, loc="upper left", bbox_to_anchor=(0, 1.02), fontsize=12)
title(fig, "향상은 catch-all 유형에서만 나타남",
      "\"…but a stronger result can be proven\" 보기는 이 데이터에서 85/85 항상 정답. 나머지 문제 정답률은 거의 그대로")
save(fig, "G3_by_question_type.png")

# ── G4: 대조 실험 (진짜 vs 가짜 catch-all 선택률) ───────
fig, ax = plt.subplots(figsize=(10, 5.6))
fig.subplots_adjust(top=0.80)
cats = ["No skill", "seed 0", "seed 1", "seed 2"]
true_r = [1.5, 33.3, 27.3, 19.7]
fake_r = [0.0, 24.1, 15.5, 3.4]
x = np.arange(len(cats)); w = 0.34
b1 = ax.bar(x - w / 2, true_r, w, color=BLUE, label="catch-all이 정답일 때 고른 비율 (66문제)", **BAR_EDGE)
b2 = ax.bar(x + w / 2, fake_r, w, color=ORANGE, label="catch-all이 오답일 때 고른 비율 (대조 58문제)", **BAR_EDGE)
label_bars(ax, b1, true_r); label_bars(ax, b2, fake_r)
ax.set_xticks(x, cats)
for xi, t in zip(x, ["안 고름", "지름길", "일부 지름길", "실제로 구별"]):
    ax.text(xi, -7.5, t, ha="center", fontsize=12, color=INK2, fontweight="bold")
style(ax, 42, ylabel="선택 비율 (%)")
ax.legend(frameon=False, loc="upper right", fontsize=12)
title(fig, "대조 실험: 스킬이 배운 것은 판단인가, 지름길인가",
      "catch-all을 오답으로 바꾼 문제에서도 자주 고르면 지름길. 정답일 때만 고르면 실제 판단")
save(fig, "G4_control_experiment.png")

# ── G5: 원래 test vs 공정 세트 ─────────────────────────
fig, ax = plt.subplots(figsize=(9, 5.6))
fig.subplots_adjust(top=0.74)
groups = ["원래 test\n(catch-all 항상 정답)", "공정 세트\n(catch-all 정답 66 + 오답 58)"]
ns = [29.0, 30.6]; ws = [41.7, 39.5]
x = np.arange(2); w = 0.32
b1 = ax.bar(x - w / 2, ns, w, color=NEUTRAL, label="No skill", **BAR_EDGE)
b2 = ax.bar(x + w / 2, ws, w, color=BLUE, label="WikiSkill (3회 평균)", **BAR_EDGE)
label_bars(ax, b1, ns); label_bars(ax, b2, ws)
for xi, d in zip(x, ["+12.6%p", "+8.9%p"]):
    ax.text(xi, max(ns[int(xi)], ws[int(xi)]) + 5.5, d, ha="center", fontsize=14, fontweight="bold", color=INK)
ax.set_xticks(x, groups)
style(ax, 56)
ax.legend(frameon=False, loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, fontsize=12)
title(fig, "지름길 효과를 빼도 향상이 남음",
      "공정 세트: catch-all이 반은 정답, 반은 오답인 124문제 (원래 test + 대조 실험 결합)")
save(fig, "G5_fair_set.png")

# ── G6: 반복별 val (gating 노이즈) ──────────────────────
hist = {
    0: [("B", 0.500, "init"), (0, 0.444, "R"), (1, 0.500, "R"), (2, 0.611, "A"), (4, 0.611, "R")],
    1: [("B", 0.500, "init"), (1, 0.444, "R"), (4, 0.667, "A"), (5, 0.556, "R")],
    2: [("B", 0.444, "init"), (1, 0.500, "A"), (2, 0.444, "R"), (4, 0.611, "A"), (5, 0.444, "R"),
        (6, 0.611, "R"), (7, 0.389, "R")],
}
fig, axes = plt.subplots(1, 3, figsize=(12, 5.2), sharey=True)
fig.subplots_adjust(top=0.68, wspace=0.08)
pos = lambda it: -1 if it == "B" else it
for ax, (s, h) in zip(axes, hist.items()):
    best, xs_best, ys_best = None, [], []
    for it, v, d in h:
        if d in ("init", "A"):
            best = v
        xs_best.append(pos(it)); ys_best.append(best)
    xs_best.append(7.4); ys_best.append(best)
    ax.step(xs_best, [y * 100 for y in ys_best], where="post", color=BLUE, linewidth=2, label="채택된 최고 val")
    for it, v, d in h:
        xp, yp = pos(it), v * 100
        if d == "init":
            ax.scatter(xp, yp, s=70, color=NEUTRAL, zorder=3, edgecolor="#fff", linewidth=2)
        elif d == "A":
            ax.scatter(xp, yp, s=80, color=BLUE, zorder=3, edgecolor="#fff", linewidth=2)
        else:
            ax.scatter(xp, yp, s=70, color=ORANGE, marker="X", zorder=3, edgecolor="#fff", linewidth=1)
    ax.set_xticks([-1] + list(range(8)), ["기준"] + [str(i) for i in range(8)])
    ax.set_xlim(-1.6, 7.6)
    ax.set_title(f"seed {s}", fontsize=13, color=INK, loc="left")
    ax.set_xlabel("반복 (iteration)")
    ax.yaxis.grid(True, color=GRID); ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0)
axes[0].set_ylabel("val 정확도 (%)")
axes[0].set_ylim(30, 75)
handles = [Line2D([], [], color=BLUE, linewidth=2, label="채택된 최고 val"),
           Line2D([], [], marker="o", color="w", markerfacecolor=NEUTRAL, markersize=9, label="스킬 없는 기준"),
           Line2D([], [], marker="o", color="w", markerfacecolor=BLUE, markersize=9, label="채택"),
           Line2D([], [], marker="X", color="w", markerfacecolor=ORANGE, markersize=10, label="거절")]
fig.legend(handles=handles, frameon=False, ncol=4, loc="upper left", bbox_to_anchor=(0.03, 0.83), fontsize=12)
title(fig, "작은 val(18문제)로 인한 gating 노이즈",
      "1문제 = 5.6%p · 같은 '스킬 없음' 기준도 seed마다 50.0% / 44.4%로 다름 · 비슷한 수정안이 44.4 → 61.1 → 38.9%로 출렁임 (seed 2)")
save(fig, "G6_val_noise.png")
