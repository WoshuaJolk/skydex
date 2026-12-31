"""Eclipse depth of both star pairs over 30 years. Templates come from years with full eclipses; each block scales them."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PERIOD_A, PERIOD_B = 1.039677, 5.659269
REFERENCE = (7000, 11000)
data = np.genfromtxt(os.path.join(HERE, "lightcurve.csv"), delimiter=",", skip_header=1, dtype=None, encoding=None)
band = np.array([r[0] for r in data])
t, y = np.array([[r[1], r[2]] for r in data]).T
ref = np.char.startswith(band, "ogle") & (t > REFERENCE[0]) & (t < REFERENCE[1])
grid = (np.arange(50) + 0.5) / 50
fa, fb = t / PERIOD_A % 1, t / PERIOD_B % 1


def profile(phase, value, floor):
    out = np.zeros(50)
    for i, g in enumerate(grid):
        near = np.abs((phase - g + 0.5) % 1 - 0.5) < 0.012
        if near.sum() > 2:
            out[i] = np.median(value[near])
    out = np.clip(out - np.percentile(out, 25), 0, None)
    return np.where(out < floor, 0, out)


ya, yb = np.zeros(t.size), np.zeros(t.size)
for _ in range(12):
    a = profile(fa[ref], (y - yb)[ref], 0.008)
    ya = np.interp(fa, grid, a, period=1)
    b = profile(fb[ref], (y - ya)[ref], 0.012)
    yb = np.interp(fb, grid, b, period=1)
print(f"template depth: pair A {a.max():.3f} mag, pair B {b.max():.3f} mag")

for start, end in ((-1500, -600), (-600, 100), (100, 700), (700, 1700), (1900, 3900), (3900, 5100), (5200, 6100),
                   (6100, 7000), (7000, 7700), (7700, 9000), (9600, 10900)):
    for names in (("macho_red",), ("macho_blue",), ("ogle3_i", "ogle4_i")):
        k = (t > start) & (t < end) & np.isin(band, names)
        if k.sum() < 30:
            continue
        m, w = np.c_[np.ones(k.sum()), ya[k], yb[k]], np.ones(k.sum())
        for _ in range(8):
            c = np.linalg.lstsq(m * w[:, None], y[k] * w, rcond=None)[0]
            r = y[k] - m @ c
            s = 1.4826 * np.median(np.abs(r))
            w = 1 / np.sqrt(1 + (r / 2 / s) ** 2)
        e = np.sqrt(np.diag(np.linalg.inv((m * w[:, None]).T @ (m * w[:, None])))) * s * 1.2
        print(f"{1995.8 + np.median(t[k]) / 365.25:.1f} {names[0].replace('ogle3_i', 'ogle_i'):10s} {k.sum():4d} values: "
              f"pair A {100 * c[1]:4.0f} +- {100 * e[1]:.0f} %, pair B {100 * c[2]:4.0f} +- {100 * e[2]:.0f} %")
