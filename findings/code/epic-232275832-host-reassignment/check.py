"""Rebuilds the quoted numbers from light_curves.csv and writes folded.csv. Needs numpy."""
import csv, pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
D = pathlib.Path(__file__).parent
P, T, HW = 2.30821, 2457697.4751, 0.017      # days, BJD_TDB, half width of the box (days)
L = {}
for r in csv.DictReader(open(D / "light_curves.csv")):
    L.setdefault(r["source"], []).append((float(r["bjd_tdb"]), float(r["flux_ppm"])))
mad = lambda a: 1.4826 * np.median(np.abs(a - np.median(a)))
fold = lambda t, t0=T: (t - t0 + P / 2) % P - P / 2


def search(t, y, s):
    """Box search from 0.7 to 25 days; returns the best period and its signal-to-noise ratio."""
    y = np.maximum(y, -6 * s); best = (0, 0)
    for p in 1 / np.arange(1 / 25, 1 / 0.7, 1.2e-4):
        n = int(p / 0.0204); b = ((t % p) / p * n).astype(int)
        f = np.bincount(b, -y, n); c = np.bincount(b, minlength=n)
        for w in (2, 3, 5):
            a = np.convolve(np.r_[f, f[:w - 1]], np.ones(w), "valid")
            k = np.convolve(np.r_[c, c[:w - 1]], np.ones(w), "valid")
            v = np.where(k >= 5, a / np.sqrt(np.maximum(k, 1)), 0).max() / s
            if v > best[1]: best = (p, v)
    return best


edges = np.arange(-6, 6.01, 0.5)


def analyse(name):
    v = L[name]; out = []
    t, y = np.array(v).T; s = mad(y); x = fold(t); i = np.abs(x) < HW; n = np.round((t - T) / P)
    dep = lambda k: f"{-y[k].mean():.0f} +- {1.05 * s / np.sqrt(k.sum()):.0f}"
    each = [-y[i & (n == m)].mean() for m in np.unique(n[i])]
    first = t < 2457681; p, sn = search(t, y, s)
    rng = np.random.default_rng(1); day = np.floor(t).astype(int); u = np.unique(day)
    scr = max(search(t, np.concatenate([y[day == d] for d in rng.permutation(u)]), s)[1] for _ in range(20))
    out.append(f"{name}: noise {s:.0f} ppm; blind search {p:.4f} d at S/N {sn:.1f} (20 scrambled copies: up to {scr:.1f})")
    out.append(f"  depth {dep(i)}; first/second part {dep(i & first)} / {dep(i & ~first)}; odd/even {dep(i & (n % 2 == 1))} / {dep(i & (n % 2 == 0))}")
    out.append(f"  half an orbit later {dep(np.abs(fold(t, T + P / 2)) < HW)}; transits deeper than 500 ppm: {sum(e > 500 for e in each)} of {len(each)}")
    h = x * 24
    return out, [(y[k].mean() / 1e4, 1.05 * s / np.sqrt(k.sum()) / 1e4) for a in edges[:-1] for k in [(h >= a - .25) & (h < a + .25)]]


if __name__ == "__main__":
    folded = {}
    with ProcessPoolExecutor() as pool:
        for name, (lines, bins) in zip(L, pool.map(analyse, L)):
            print("\n".join(lines)); folded[name] = bins
    with open(D / "folded.csv", "w") as f:
        f.write("hours,own,own_err,k2sff,everest\n")
        for j, a in enumerate(edges[:-1]):
            f.write(f"{a:.2f},{folded['own'][j][0]:.4f},{folded['own'][j][1]:.4f},{folded['K2SFF'][j][0]:.4f},{folded['EVEREST'][j][0]:.4f}\n")
