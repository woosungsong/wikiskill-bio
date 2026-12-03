"""API 없이 만드는 기준선 (numpy + pillow만 사용).

  python cellskill/baselines.py --data cellskill/data/jimt1_full --full-train "<live_dead_patches_all\\brightfield\\train>"

기준선
  A. 밝기 하나 (조각 평균 밝기, train에서 경계 학습)          → 지름길 기준
  B. 형태·질감 수치 전부 + 로지스틱 회귀                         → 사진에 정보가 얼마나 있나
  C. 밝기를 뺀 질감 수치만 + 로지스틱 회귀 (조각마다 밝기 정규화) → 밝기 지름길 없이 얼마나 되나
각각 train 100개 (WikiSkill과 같은 양) / train 전체로 학습, test에서 평가.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image


def load_jsonl(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def from_folder(folder):
    out = []
    for lab in ("0", "1"):
        out += [{"image": str(p), "answer": lab} for p in sorted(Path(folder, lab).glob("*.png"))]
    return out


def feats(path):
    a = np.asarray(Image.open(path).convert("L"), dtype=np.float64)
    m, sd = a.mean(), a.std() + 1e-9
    gy, gx = np.gradient(a)
    g = np.hypot(gx, gy)
    lap = a[1:-1, 1:-1] * 4 - a[:-2, 1:-1] - a[2:, 1:-1] - a[1:-1, :-2] - a[1:-1, 2:]
    z = (a - m) / sd                                   # 조각 자기 밝기로 정규화
    zg = g / sd
    blk = z[: z.shape[0] // 8 * 8, : z.shape[1] // 8 * 8].reshape(z.shape[0] // 8, 8, -1, 8).std(axis=(1, 3))
    bright = [m, sd, *np.percentile(a, [5, 50, 95])]
    texture = [sd / (m + 1e-9), zg.mean(), zg.std(), (zg > 2).mean(), lap.std() / sd,
               (z < -2).mean(), (z > 2).mean(), (z < -1).mean(), (z > 1).mean(),
               blk.mean(), blk.std(), np.abs(z).mean(), ((z ** 3).mean()), ((z ** 4).mean())]
    return np.array(bright + texture), len(bright)


def matrix(items):
    X, nb = [], None
    for it in items:
        f, nb = feats(it["image"])
        X.append(f)
    y = np.array([1 if it["answer"] == "0" else 0 for it in items])   # 1 = 사멸
    return np.array(X), y, nb


def logreg(X, y, l2=1.0, iters=3000, lr=0.1):
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Z = (X - mu) / sd
    w, b = np.zeros(Z.shape[1]), 0.0
    wpos = len(y) / (2 * max(1, y.sum())); wneg = len(y) / (2 * max(1, len(y) - y.sum()))
    sw = np.where(y == 1, wpos, wneg)                  # 생존·사멸 수가 달라도 균형 있게
    for _ in range(iters):
        p = 1 / (1 + np.exp(-(Z @ w + b)))
        gw = Z.T @ (sw * (p - y)) / len(y) + l2 * w / len(y)
        gb = (sw * (p - y)).mean()
        w -= lr * gw; b -= lr * gb
    return lambda Xn: 1 / (1 + np.exp(-(((Xn - mu) / sd) @ w + b)))


def evaluate(score, y, thr=0.5):
    pred = score >= thr
    rd = (pred[y == 1]).mean(); ra = (~pred[y == 0]).mean()
    pos, neg = score[y == 1], score[y == 0]
    order = np.argsort(np.concatenate([pos, neg]))
    ranks = np.empty(len(order)); ranks[order] = np.arange(1, len(order) + 1)
    auc = (ranks[: len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))
    return {"balanced_accuracy": (rd + ra) / 2, "recall_dead": rd, "recall_alive": ra, "auc": auc}


def best_threshold(s, y):
    best = (0, 0)
    for t in np.unique(np.percentile(s, np.linspace(1, 99, 199))):
        p = s >= t
        ba = (p[y == 1].mean() + (~p[y == 0]).mean()) / 2
        best = max(best, (ba, t))
    return best[1]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="make_cell_splits.py 결과 폴더 (train/test jsonl)")
    ap.add_argument("--full-train", help="원본 train 폴더 (0/1 하위). 주면 train 전체로도 학습")
    ap.add_argument("--max-full", type=int, default=6000, help="train 전체에서 최대 몇 개까지 (속도)")
    a = ap.parse_args()
    test = load_jsonl(Path(a.data) / "test.jsonl")
    trains = {"train 100": load_jsonl(Path(a.data) / "train.jsonl")}
    if a.full_train:
        full = from_folder(a.full_train)
        rng = np.random.default_rng(0)
        if len(full) > a.max_full:
            full = [full[i] for i in rng.choice(len(full), a.max_full, replace=False)]
        trains[f"train {len(full)}"] = full
    print(f"test {len(test)}개 특징 계산 중..."); Xt, yt, nb = matrix(test)
    rows = []
    for tname, tr in trains.items():
        print(f"{tname} 특징 계산 중..."); X, y, _ = matrix(tr)
        t = best_threshold(-X[:, 0], y)                                  # 어두울수록 사멸
        rows.append(("A. 밝기 하나", tname, evaluate(-Xt[:, 0], yt, t)))
        rows.append(("B. 전체 수치 + 회귀", tname, evaluate(logreg(X, y)(Xt), yt)))
        rows.append(("C. 질감 수치만 + 회귀", tname, evaluate(logreg(X[:, nb:], y)(Xt[:, nb:]), yt)))
    print(f"\n{'기준선':<20}{'학습':>12}{'균형정확도':>10}{'AUC':>7}{'사멸재현율':>10}{'생존재현율':>10}")
    for n, t, m in rows:
        print(f"{n:<20}{t:>12}{m['balanced_accuracy']:>10.3f}{m['auc']:>7.3f}{m['recall_dead']:>10.3f}{m['recall_alive']:>10.3f}")
    out = Path(a.data) / "baselines.json"
    out.write_text(json.dumps([{"baseline": n, "train": t, **m} for n, t, m in rows], ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"→ {out}")
