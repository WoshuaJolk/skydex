"""Fit a circular orbit to the measured pulse frequencies and print the pulse profile strength."""
import csv
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "frequencies.csv"))))
t, f, z = (np.array([float(r[k]) for r in rows]) for k in ("seconds_since_start", "frequency_hz", "power"))
best = None
for period in np.arange(8000, 12000, 5.0):
    m = np.c_[np.ones(len(t)), np.cos(2 * np.pi * t / period), np.sin(2 * np.pi * t / period)]
    w = np.sqrt(z)
    for _ in range(8):  # robust weights, so that single noise peaks do not count
        c = np.linalg.lstsq(m * w[:, None], f * w, rcond=None)[0]
        res = f - m @ c
        w = np.sqrt(z) / (1 + (res / 0.003) ** 2)
    good = abs(res) < 0.005
    score = (good.sum(), -res[good].std())
    if best is None or score > best[0]:
        best = (score, period, c, good, res)
_, period, c, good, res = best
v = np.hypot(c[1], c[2])
print(f"spin frequency {c[0]:.4f} Hz, orbit {period:.0f} s, a sin i {v / c[0] * period / 2 / np.pi:.3f} light seconds")
print(f"{good.sum()} of {len(t)} segments lie within 0.005 Hz of the curve, scatter {res[good].std() * 1000:.1f} mHz")
n = np.array([int(r["photons"]) for r in csv.DictReader(open(os.path.join(here, "profile.csv")))])
s = (n * np.exp(-2j * np.pi * np.arange(len(n)) / len(n))).sum()
print(f"folded with the orbit: {n.sum()} photons, power {2 * abs(s) ** 2 / n.sum():.0f} (noise: 2), amplitude {200 * abs(s) / n.sum():.2f} percent")
