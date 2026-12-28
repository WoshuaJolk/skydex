"""Rechecks the main numbers of this follow-up from the small tables beside it. Needs numpy only.

1. every star is dark in the ATLAS images at the predicted times, and not at 11 other phases nearby
2. the season-by-season eclipse times follow a straight clock
3. the weight of the 5.85-hour pair from three red dwarf speeds
4. the signal of the 45.56-minute pair for the LISA mission
"""
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
stars = json.load(open(HERE / "numbers.json"))
light = [(int(r["star"]), float(r["bmjd_utc"]), float(r["light"]), float(r["err"])) for r in csv.DictReader(open(HERE / "atlas_light.csv"))]
light = np.array(light)
times = list(csv.DictReader(open(HERE / "season_times.csv")))

print("1. Light at the predicted eclipse (1 = normal), and the range just outside it")
for s in stars:
    q = light[light[:, 0] == s["star"]]
    period, half = s["period_h"] * 3600, s["half_length_s"][0]
    x = ((q[:, 1] - s["mid_eclipse_bmjd_utc"]) * 86400 / period + 0.5) % 1 * period - period / 2

    def mean(keep):
        w = q[keep, 3] ** -2.0
        return (w * q[keep, 2]).sum() / w.sum(), w.sum() ** -0.5

    inside, error = mean(abs(x) < 0.8 * half)
    out = [mean((a * half < abs(x) - 60) & (abs(x) - 60 < (a + 0.6) * half))[0] for a in (1.2, 1.8, 2.4)]
    print(f"  {s['gaia_dr4']:>20} {s['period_h']:12.7f} h  in eclipse {inside:5.2f} +- {error:.2f}   outside {min(out):.2f} to {max(out):.2f}")

print("\n2. Chi-square of the season times against a steady clock, and what a drift would gain (25 needed for a claim)")
for s in stars:
    q = [(float(r["cycle"]), float(r["seconds_late"]), float(r["err_s"])) for r in times if int(r["star"]) == s["star"]]
    n, late, err = np.array(q).T
    n = n / abs(n).max()

    def chi2(order, keep=slice(None)):
        a = (np.stack([n**k for k in range(order + 1)]).T / err[:, None])[keep]
        b = (late / err)[keep]
        return ((b - a @ np.linalg.lstsq(a, b, rcond=None)[0]) ** 2).sum()

    note = ""
    if chi2(1) - chi2(2) > 25:
        rest = [np.arange(len(n)) != i for i in range(len(n))]
        note = f"  falls to {min(chi2(1, r) - chi2(2, r) for r in rest):.1f} when one season is left out"
    print(f"  {s['gaia_dr4']:>20}  {len(n):2d} seasons  steady {chi2(1):5.1f}   gain of a drift {chi2(1) - chi2(2):5.1f}{note}")

print("\n3. The 5.85-hour pair")
G, SUN = 6.674e-11, 1.989e30
period = 5.85485642 * 3600
phase, speed, err = np.array([0.3846, 0.4420, 0.5002]), np.array([200.6, 119.3, 32.8]), np.array([13.3, 14.2, 13.8])
a = np.stack([np.ones(3), np.sin(2 * np.pi * phase) * np.sinc(900 / period)]) / err
cov = np.linalg.inv(a @ a.T)
gamma, k = cov @ a @ (speed / err)
rng = np.random.default_rng(1)
n = 200000
ks = rng.normal(k, cov[1, 1] ** 0.5, n) * 1e3
m2, r2 = rng.normal(0.113, 0.005, n), rng.normal(0.139, 0.008, n)  # red dwarf, from its infrared brightness and Gaia distance
angle = np.sin(2 * np.pi * 291.1 / period)  # the red dwarf must be big enough for the measured eclipse length
m1 = np.full(n, 0.6)
for _ in range(60):
    sep = (G * (m1 + m2) * SUN * period**2 / 4 / np.pi**2) ** (1 / 3) / 6.957e8
    cos_i = np.sqrt(np.clip((r2 / sep) ** 2 - angle**2, 0, 0.8))
    m1 = (period * ks**3 / (2 * np.pi * G) / SUN * (m1 + m2) ** 2 / (1 - cos_i**2) ** 1.5) ** (1 / 3)
m1 = m1[r2 / sep > angle]
lo, mid, hi = np.percentile(m1, [16, 50, 84])
print(f"  red dwarf speed amplitude {k:.0f} +- {cov[1, 1] ** 0.5:.0f} km/s, white dwarf {mid:.2f} Suns ({lo:.2f} to {hi:.2f})")

print("\n4. The 45.56-minute pair and LISA (4 years, averaged over the sky; Robson, Cornish and Liu 2019)")
c, parsec, year = 2.998e8, 3.0857e16, 3.156e7


def noise(f):
    arm, f0 = 2.5e9, 19.09e-3
    optics = 1.5e-11**2 * (1 + (2e-3 / f) ** 4)
    force = 3e-15**2 * (1 + (0.4e-3 / f) ** 2) * (1 + (f / 8e-3) ** 4)
    inst = 10 / 3 / arm**2 * (optics + 2 * (1 + np.cos(f / f0) ** 2) * force / (2 * np.pi * f) ** 4) * (1 + 0.6 * (f / f0) ** 2)
    galaxy = 9e-45 * f ** (-7 / 3) * np.exp(-(f**0.138) - 221 * f * np.sin(521 * f)) * (1 + np.tanh(1680 * (0.00113 - f)))
    return inst + galaxy


period = stars[0]["period_h"] * 3600
for m1, m2 in ((0.7, 0.0075), (0.7, 0.02), (1.0, 0.05), (1.2, 0.1)):
    chirp = (m1 * m2) ** 0.6 / (m1 + m2) ** 0.2 * SUN
    f = 2 / period
    h = 4 * (G * chirp) ** (5 / 3) * (np.pi * f) ** (2 / 3) / c**4 / (370 * parsec)
    print(f"  {m1} + {m2} Suns: strain {h:.1e}, signal to noise {np.sqrt(h * h * 4 * year / 4 / noise(f)):.2f}")
