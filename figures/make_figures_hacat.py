"""HaCaT 세포 생존 판별 그래프 G11~G13.

G11: 데이터 구축 과정 (10x 명시야 원본 → Cellpose 분할 → 세포별 수동 라벨 예시)
G12: test balanced accuracy (Qwen 단독 vs Qwen+WikiSkill 3 seeds, 수치 기준선)
G13: paired bootstrap 차이 + val/test 향상 비교

수치 출처: cellskill/runs_qwen/*/results.json (test 113, val 81), bootstrap 5000회 (seed 0).
실행: python make_figures_hacat.py  (FIG_OUT=폴더, IMG_DIR=manual 폴더)
"""
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from PIL import Image

OUT = Path(os.getenv("FIG_OUT", "figures"))
IMG = Path(os.getenv("IMG_DIR", "manual"))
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


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)
    print("saved", OUT / name)


def style(ax, ylabel, ymin, ymax):
    ax.yaxis.grid(True, color=GRID, linewidth=1)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0)
    ax.set_ylabel(ylabel)
    ax.set_ylim(ymin, ymax)


# ── G11: 데이터 구축 과정 ────────────────────────────────
def stretch(a):
    lo, hi = np.percentile(a, 0.5), np.percentile(a, 99.5)
    return np.clip((a - lo) / (hi - lo + 1e-9), 0, 1)


tif = IMG / "images/B2-10x_MMStack_Pos0.ome.tif"
chk = IMG / "cells/check_B2-10x_MMStack_Pos0.png"
if tif.exists() and chk.exists():
    import tifffile
    raw = stretch(tifffile.imread(tif).astype(np.float64))
    # 같은 영역: 원본 2048 기준 (y0, x0, 크기 700) / check 이미지는 1024 → 절반 좌표
    y0, x0, s = 380, 300, 700
    raw_crop = raw[y0:y0 + s, x0:x0 + s]
    chk_img = np.asarray(Image.open(chk).convert("RGB"))
    chk_crop = chk_img[y0 // 2:(y0 + s) // 2, x0 // 2:(x0 + s) // 2]

    examples = {
        "생존 (1)": ["B2-10x_MMStack_Pos0_0023", "B2-10x_MMStack_Pos0_0044", "B2-10x_MMStack_Pos0_0251"],
        "사멸 (0)": ["B2-10x_MMStack_Pos0_0113", "B2-10x_MMStack_Pos0_0117", "B2-10x_MMStack_Pos0_0070"],
    }
    fig = plt.figure(figsize=(14, 5.0))
    gs = fig.add_gridspec(2, 6, width_ratios=[2.05, 2.05, 0.12, 1, 1, 1], wspace=0.06, hspace=0.06)
    ax = fig.add_subplot(gs[:, 0]); ax.imshow(raw_crop, cmap="gray"); ax.axis("off")
    ax.set_title("① 10× 명시야 원본 (B2)", fontsize=13, color=INK, loc="left")
    ax = fig.add_subplot(gs[:, 1]); ax.imshow(chk_crop); ax.axis("off")
    ax.set_title("② Cellpose 분할", fontsize=13, color=INK, loc="left")
    for r, (lab, ids) in enumerate(examples.items()):
        for c, cid in enumerate(ids):
            ax = fig.add_subplot(gs[r, 3 + c])
            a = np.asarray(Image.open(IMG / f"cells/crops/{cid}.png").convert("L"), dtype=float)
            ax.imshow(stretch(a), cmap="gray"); ax.set_xticks([]); ax.set_yticks([])
            col = BLUE if r == 0 else ORANGE
            for sp in ax.spines.values():
                sp.set_visible(True); sp.set_color(col); sp.set_linewidth(3)
            if c == 0:
                ax.set_ylabel(lab, fontsize=13, color=col, fontweight="bold")
            if r == 0 and c == 0:
                ax.set_title("③ 세포별 수동 라벨 (128px)", fontsize=13, color=INK, loc="left")
    save(fig, "G11_hacat_dataset.png")
else:
    print("G11 건너뜀: 이미지 없음", tif, chk)

# ── G12: test balanced accuracy ─────────────────────────
noskill_plain, noskill = 54.07, 55.84
ws = [59.55, 57.80, 62.93]
dead = {"사진만": 32, "대비+예시": 56, "ws": [60, 44, 52]}
fig, ax = plt.subplots(figsize=(10.5, 5.6))
labels = ["Qwen 단독\n(사진만)", "Qwen 단독\n(대비 강조 + 예시)", "Qwen + WikiSkill\n(대비 강조 + 예시, 3 seeds)"]
vals = [noskill_plain, noskill, np.mean(ws)]
bars = ax.bar(range(3), vals, width=0.55, color=[NEUTRAL, "#c4dbf3", BLUE], **EDGE)
ax.scatter([2] * 3, ws, s=34, color="#3a3936", zorder=4, linewidth=0)
for i, (b, v) in enumerate(zip(bars, vals)):
    if i < 2:
        ax.text(b.get_x() + b.get_width() / 2, v + 0.5, f"{v:.1f}%", ha="center", va="bottom", fontsize=13, color=INK)
    else:
        ax.text(b.get_x() + b.get_width() + 0.06, v, f"{v:.1f}%\n(± {np.std(ws, ddof=1):.1f})", ha="left",
                va="center", fontsize=13, color=INK, fontweight="bold")
for y, name, col, dy in [(61.9, "밝기 하나 61.9%", MUTED, -0.25), (63.2, "밝기·질감 수치 + 회귀 63.2%", AQUA, 0.25)]:
    ax.axhline(y, color=col, linewidth=1.5, linestyle=(0, (5, 3)), zorder=1)
    ax.text(-0.4, y + dy, name, ha="left", va="bottom" if dy > 0 else "top", fontsize=11.5, color=col)
ax.axhline(50, color=MUTED, linewidth=1, zorder=1)
ax.text(0.5, 50.25, "무작위 50%", fontsize=10.5, color=MUTED, va="bottom", ha="center")
ax.set_xlim(-0.5, 2.75)
ax.set_xticks(range(3), labels)
style(ax, "test balanced accuracy (%)", 45, 68)
ax.legend(handles=[Line2D([], [], marker="o", color="w", markerfacecolor="#3a3936", markersize=7, label="seed별 값")],
          frameon=False, loc="upper right", fontsize=11)
save(fig, "G12_hacat_results.png")

# ── G13: bootstrap 차이 + val/test 향상 ─────────────────
# 점 = 관측된 차이(test), 막대 = paired bootstrap 95% 신뢰구간 (5000회)
boot = [("seed 0", 3.7, -4.7, 12.3), ("seed 1", 2.0, -9.9, 13.1), ("seed 2", 7.1, -3.2, 16.6),
        ("3 seeds 평균", 4.3, -4.9, 12.8)]
val_gain = [72.6 - 58.7, 65.9 - 57.5, 74.6 - 57.5]
test_gain = [59.55 - 55.84, 57.80 - 55.84, 62.93 - 55.84]

fig, (a1, a2) = plt.subplots(1, 2, figsize=(14, 5.2), gridspec_kw=dict(width_ratios=[1.15, 1], wspace=0.35))
for i, (n, m, lo, hi) in enumerate(boot[::-1]):
    col = BLUE if "평균" in n else "#7fb0e6"
    a1.plot([lo, hi], [i, i], color=col, linewidth=3, solid_capstyle="round")
    a1.scatter(m, i, s=110 if "평균" in n else 70, color=col, zorder=3, edgecolor="#ffffff", linewidth=1.5)
    a1.text(hi + 0.8, i, f"{m:+.1f}%p  [{lo:+.1f}, {hi:+.1f}]", va="center", fontsize=11.5, color=INK2)
a1.axvline(0, color=ORANGE, linewidth=1.5, linestyle=(0, (4, 3)))
a1.set_yticks(range(4), [b[0] for b in boot[::-1]])
a1.set_xlim(-13, 31); a1.xaxis.grid(True, color=GRID); a1.set_axisbelow(True)
a1.tick_params(axis="y", length=0)
a1.set_xlabel("Qwen 단독 대비 차이 (%p, 95% 신뢰구간)")
a1.set_title("paired bootstrap (test 113, 5000회)", fontsize=13, color=INK, loc="left")

x = np.arange(3); w = 0.36
b1 = a2.bar(x - w / 2, val_gain, w, color="#c4dbf3", label="val 향상 (gating에 사용, 81개)", **EDGE)
b2 = a2.bar(x + w / 2, test_gain, w, color=BLUE, label="test 향상 (113개)", **EDGE)
for bs in (b1, b2):
    for b in bs:
        a2.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.4, f"+{b.get_height():.1f}",
                ha="center", va="bottom", fontsize=11.5, color=INK)
a2.set_xticks(x, ["seed 0", "seed 1", "seed 2"])
style(a2, "향상 폭 (%p)", 0, 21)
a2.legend(frameon=False, loc="upper left", fontsize=11)
a2.set_title("val 향상 vs test 향상", fontsize=13, color=INK, loc="left")
save(fig, "G13_hacat_significance.png")
