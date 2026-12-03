"""HaCaT 3-fold 교차검증 결과 그래프 G14, G15.

수치 출처: results/hacat/cv/*/results.json (test 322개 합산, 사멸 71개)
실행: python figures/make_figures_cv.py   (FIG_OUT=폴더)
"""
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

OUT = Path(os.getenv("FIG_OUT", "figures"))
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({
    "font.family": "Noto Sans CJK KR", "font.size": 13,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#b9b8b2", "axes.linewidth": 1.0,
    "xtick.color": "#52514e", "ytick.color": "#52514e", "axes.labelcolor": "#52514e",
    "figure.facecolor": "#ffffff", "axes.facecolor": "#ffffff", "savefig.dpi": 200,
})
INK, MUTED, GRID = "#0b0b0b", "#8a8984", "#e6e5e0"
NEUTRAL, BLUE, LBLUE, ORANGE = "#9a9993", "#2a78d6", "#7fb0e6", "#eb6834"
EDGE = dict(edgecolor="#ffffff", linewidth=2)


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)
    print("saved", OUT / name)


# ── 데이터 ─────────────────────────────────────────────
COND = ["VLM 단독", "WikiSkill\n(원래 gating)", "WikiSkill\n(거부권 gating)"]
ba = {0: [64.2, 64.2, 64.2], 1: [66.1, 61.5, 64.4], 2: [66.8, 61.1, 64.4]}      # seed별, 322개 합산
dead = [42.3, 48.8, 49.3]
alive = [86.1, 79.2, 78.9]
# (fold, seed, 방식, val 향상 %p, test 향상 %p — 같은 fold·seed의 VLM 단독 대비)
runs = [["fold0", 0, "orig", 15.8, 6.5], ["fold0", 0, "veto", 15.8, 6.5], ["fold0", 1, "orig", 0.9, 2.7],
        ["fold0", 1, "veto", 0.9, 2.7], ["fold0", 2, "orig", 3.8, 2.7], ["fold0", 2, "veto", 3.8, 2.7],
        ["fold1", 0, "orig", 10.1, -0.3], ["fold1", 0, "veto", 11.2, 1.2], ["fold1", 1, "orig", 2.9, -3.6],
        ["fold1", 1, "veto", 7.5, -4.8], ["fold1", 2, "orig", 17.2, -2.1], ["fold1", 2, "veto", 17.2, -2.1],
        ["fold2", 0, "orig", 8.2, -0.7], ["fold2", 0, "veto", 0.0, 0.0], ["fold2", 1, "orig", 12.0, -7.6],
        ["fold2", 1, "veto", 12.0, -7.6], ["fold2", 2, "orig", 0.0, 0.0], ["fold2", 2, "veto", 0.0, 0.0]]

# ── G14: 교차검증 결과 ────────────────────────────────
fig, (a1, a2) = plt.subplots(1, 2, figsize=(14, 5.2), gridspec_kw=dict(width_ratios=[1, 1.15], wspace=0.28))
x = np.arange(3)
m = [np.mean(ba[i]) for i in range(3)]
bars = a1.bar(x, m, 0.55, color=[NEUTRAL, BLUE, LBLUE], **EDGE)
for i in range(3):
    a1.scatter([i] * 3, ba[i], s=30, color="#3a3936", zorder=4, linewidth=0)
    sd = np.std(ba[i], ddof=1)
    a1.text(i, max(ba[i]) + 0.6, f"{m[i]:.1f}%" + (f"\n(± {sd:.1f})" if sd > 0 else "\n(3회 동일)"),
            ha="center", va="bottom", fontsize=12, color=INK)
a1.axhline(50, color=MUTED, linewidth=1)
a1.set_xticks(x, COND)
a1.set_ylim(45, 72); a1.set_ylabel("balanced accuracy (%)")
a1.yaxis.grid(True, color=GRID); a1.set_axisbelow(True); a1.tick_params(axis="x", length=0)
a1.set_title("(a) test 322개 합산 (3-fold 교차검증, seed 3회)", fontsize=13, loc="left", color=INK)
a1.legend(handles=[Line2D([], [], marker="o", color="w", markerfacecolor="#3a3936", markersize=7, label="seed별 값")],
          frameon=False, loc="upper right", fontsize=11)

w = 0.36
b1 = a2.bar(x - w / 2, dead, w, color=ORANGE, label="사멸 재현율", **EDGE)
b2 = a2.bar(x + w / 2, alive, w, color=BLUE, label="생존 재현율", **EDGE)
for bs in (b1, b2):
    for b in bs:
        a2.text(b.get_x() + b.get_width() / 2, b.get_height() + 1, f"{b.get_height():.1f}",
                ha="center", va="bottom", fontsize=11.5, color=INK)
a2.set_xticks(x, COND)
a2.set_ylim(0, 100); a2.set_ylabel("재현율 (%)")
a2.yaxis.grid(True, color=GRID); a2.set_axisbelow(True); a2.tick_params(axis="x", length=0)
a2.legend(frameon=False, loc="upper left", fontsize=11, ncol=2)
a2.set_title("(b) 사멸·생존 재현율 (seed 평균)", fontsize=13, loc="left", color=INK)
save(fig, "G14_hacat_cv_results.png")

# ── G15: val 향상 vs test 향상 ─────────────────────────
fig, ax = plt.subplots(figsize=(8.6, 6))
lim = (-10, 19)
ax.plot(lim, lim, color=MUTED, linewidth=1, linestyle=(0, (4, 3)))
ax.text(14.5, 15.6, "val 향상 = test 향상", color=MUTED, fontsize=10.5, rotation=35)
ax.axhline(0, color=INK, linewidth=0.8)
for mth, col, mk, lab in (("orig", BLUE, "o", "원래 gating"), ("veto", ORANGE, "X", "거부권 gating")):
    pts = np.array([[r[3], r[4]] for r in runs if r[2] == mth])
    jit = 0.25 if mth == "veto" else -0.25
    ax.scatter(pts[:, 0] + jit, pts[:, 1], s=90, color=col, marker=mk, edgecolor="#ffffff", linewidth=1, zorder=3,
               label=f"{lab}: val +{pts[:, 0].mean():.1f}%p, test {pts[:, 1].mean():+.1f}%p (평균)")
ax.set_xlim(-2, 19); ax.set_ylim(-10, 19)
ax.set_xlabel("val 향상 (%p, gating에 사용한 집합)")
ax.set_ylabel("test 향상 (%p, 같은 fold·seed의 VLM 단독 대비)")
ax.grid(True, color=GRID); ax.set_axisbelow(True)
ax.legend(frameon=False, loc="upper left", fontsize=11)
save(fig, "G15_val_vs_test_gain.png")
