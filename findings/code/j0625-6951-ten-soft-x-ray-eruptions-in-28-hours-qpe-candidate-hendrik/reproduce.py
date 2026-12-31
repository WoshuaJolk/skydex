"""Folds the X-ray photons of J0625-6951 and lists the single eruptions."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
cam, t, e, r = np.loadtxt(os.path.join(HERE, "photons.csv"), delimiter=",", skiprows=1).T
src, ring, area = r < 15, r >= 45, 15**2 / (110**2 - 45**2)
for lo, hi in ((200, 400), (400, 700), (700, 1200), (1200, 2000), (2000, 8000)):
    k = (e >= lo) & (e < hi)
    print(f"{lo}-{hi} eV: {np.sum(k & src)} photons, {np.sum(k & ring) * area:.1f} expected from background")

soft = e < 1500
end = t.max()


def strength(x, bins=12):
    grid = np.linspace(0, end, 2001)[:-1]
    out = []
    for f in FREQ:
        n = np.bincount((x * f % 1 * bins).astype(int), minlength=bins)
        m = np.bincount((grid * f % 1 * bins).astype(int), minlength=bins) / grid.size * x.size
        out.append(np.sum((n - m) ** 2 / m) / (bins - 1))
    return np.array(out)


FREQ = np.linspace(1 / 20000, 1 / 2000, 1500)
s = strength(t[src & soft])
print(f"best spacing {1 / FREQ[s.argmax()]:.0f} s, reduced chi squared {s.max():.1f}")
rng = np.random.default_rng(1)
b = strength(rng.choice(t[ring & soft], np.sum(src & soft), replace=False))
print(f"same number of background photons: at most {b.max():.1f}")

x = np.sort(t[src & (e >= 400) & (e < 1500)])
grid = np.arange(0, end, 120)
n = np.array([np.sum(np.abs(x - g) <= 900) for g in grid])
typical, peaks = np.median(n), []
while n.max() >= 3 * typical:
    i = n.argmax()
    near = x[np.abs(x - grid[i]) < 1200]
    peaks.append((near.mean() / 3600, n[i]))
    n[np.abs(grid - grid[i]) < 4500] = 0
peaks.sort()
print("eruptions (hours since start, photons in 30 minutes):", "; ".join(f"{h:.2f}, {k}" for h, k in peaks))
print("spacings in hours:", np.round(np.diff([h for h, _ in peaks]), 2), "| typical 30 minutes:", typical, "photons")
