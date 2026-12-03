"""조각의 질감 수치 (밝기 자체는 제외 — 밝기 지름길을 피하기 위해). baselines.py의 C 기준선과 같은 계산."""
import numpy as np
from PIL import Image

NAMES = [
    ("relative_contrast", "relative contrast (std / mean intensity)"),
    ("edge_mean", "mean edge strength (normalized gradient)"),
    ("edge_var", "edge strength variability"),
    ("strong_edge_frac", "fraction of strong edges"),
    ("fine_texture", "fine texture (Laplacian / std)"),
    ("very_dark_frac", "fraction of very dark pixels (< mean - 2 std)"),
    ("very_bright_frac", "fraction of very bright pixels (> mean + 2 std)"),
    ("dark_frac", "fraction of dark pixels (< mean - 1 std)"),
    ("bright_frac", "fraction of bright pixels (> mean + 1 std)"),
    ("local_texture", "mean local texture (8x8 block std)"),
    ("local_texture_var", "variability of local texture across the patch"),
    ("skewness", "intensity skewness"),
    ("kurtosis", "intensity kurtosis"),
]


def compute(path) -> np.ndarray:
    a = np.asarray(Image.open(path).convert("L"), dtype=np.float64)
    m, sd = a.mean(), a.std() + 1e-9
    gy, gx = np.gradient(a)
    zg = np.hypot(gx, gy) / sd
    lap = a[1:-1, 1:-1] * 4 - a[:-2, 1:-1] - a[2:, 1:-1] - a[1:-1, :-2] - a[1:-1, 2:]
    z = (a - m) / sd
    h, w = z.shape[0] // 8 * 8, z.shape[1] // 8 * 8
    blk = z[:h, :w].reshape(h // 8, 8, w // 8, 8).std(axis=(1, 3))
    return np.array([sd / (m + 1e-9), zg.mean(), zg.std(), (zg > 2).mean(), lap.std() / sd,
                     (z < -2).mean(), (z > 2).mean(), (z < -1).mean(), (z > 1).mean(),
                     blk.mean(), blk.std(), (z ** 3).mean(), (z ** 4).mean()])


class Reference:
    """train 조각들의 분포 → 새 조각의 각 수치가 몇 번째 백분위인지."""
    def __init__(self, paths):
        self.X = np.array([compute(p) for p in paths])

    def text(self, path) -> str:
        v = compute(path)
        lines = []
        for j, (_, desc) in enumerate(NAMES):
            pct = int(round(100 * (self.X[:, j] < v[j]).mean()))
            lines.append(f"- {desc}: {v[j]:.4g} (percentile {pct} among reference patches)")
        return "Quantitative texture features measured from this image patch:\n" + "\n".join(lines)
