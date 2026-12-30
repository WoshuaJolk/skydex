"""Spin signals of two white dwarfs. Needs numpy, takes one to two minutes."""
import csv
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))

def table(name):
    r = csv.reader(open(os.path.join(here, name)))
    next(r)
    return np.array([[float(x) for x in l] for l in r])

def power(t, y, f):
    """Classical power (mean 1 for white noise)."""
    y = y - y.mean()
    return np.array([abs((y * np.exp(-2j * np.pi * x * t)).sum()) ** 2 for x in f]) / (y * y).sum()

d = table("j2059_sums.csv")     # sums per half day, relative to 537.7147 (268.85735) cycles per day
df = np.arange(-0.3, 0.3001, 0.0005)
print("J2059+4301, TESS sectors 75, 76, 82 and 83")
for lo, hi in ((0, 3500), (3500, 9999)):
    m = (d[:, 0] > lo) & (d[:, 0] < hi)
    for name, i, n, f0 in (("160 s signal", 3, 1, 537.7147), ("321 s signal", 5, 1, 268.85735)):
        c = d[m, i] + 1j * d[m, i + 1]
        p = np.array([abs((c * np.exp(-2j * np.pi * x * d[m, 0])).sum()) ** 2 for x in df]) / d[m, 2].sum()
        j = p.argmax()
        print(f"  days {d[m, 0].min():.0f} to {d[m, 0].max():.0f}, {name}: power {p[j]:.0f} at {86400 / (f0 + df[j]):.4f} s")
d = table("mgab_v253.csv")
print("MGAB-V253, orbit of 16.7003 cycles per day and 12 harmonics removed")
for s in np.unique(d[:, 0]):
    t, y = d[d[:, 0] == s, 1], d[d[:, 0] == s, 2]
    w = 2 * np.pi * 16.7003 * t
    a = np.column_stack([np.ones(len(t))] + [g(h * w) for h in range(1, 13) for g in (np.cos, np.sin)])
    y = y - a @ np.linalg.lstsq(a, y, rcond=None)[0]
    line = []
    for f0, name in ((51.217, "2 spin"), (25.609, "spin"), (8.909, "spin - orbit"), (17.82, "2 (spin - orbit)"), (26.72, "3 (spin - orbit)")):
        f = np.arange(f0 - 0.06, f0 + 0.06, 0.002)
        p = power(t, y, f)
        line.append(f"{name} {f[p.argmax()]:.3f} (power {p.max():.0f})")
    print(f"  sector {s:.0f}: " + ", ".join(line))
