"""Fit a circular orbit to the measured pulse frequencies of five days."""
import csv
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "frequencies.csv"))))
mjd, f = (np.array([float(r[k]) for r in rows]) for k in ("mjd", "frequency_hz"))
t = (mjd - mjd[0]) * 86400
fits = []
for period in np.arange(5400.0, 5900.0, 0.5):
    m = np.c_[np.ones(len(t)), np.cos(2 * np.pi * t / period), np.sin(2 * np.pi * t / period)]
    keep = np.ones(len(t), bool)
    for _ in range(6):  # drop single noise peaks
        c = np.linalg.lstsq(m[keep], f[keep], rcond=None)[0]
        res = f - m @ c
        keep = abs(res) < max(0.002, 2.5 * np.median(abs(res)))
    fits.append((-(abs(res) < 0.002).sum(), res[abs(res) < 0.002].std() if (abs(res) < 0.002).any() else 9, period, c))
n, scatter, period, c = min(fits, key=lambda v: v[:2])
speed = np.hypot(c[1], c[2])
print(f"spin frequency {c[0]:.4f} Hz, orbit {period:.1f} s, a sin i {speed / c[0] * period / 2 / np.pi:.4f} light seconds")
print(f"{-n} of {len(t)} segments lie within 0.002 Hz of the curve, scatter {scatter * 1000:.2f} mHz")
