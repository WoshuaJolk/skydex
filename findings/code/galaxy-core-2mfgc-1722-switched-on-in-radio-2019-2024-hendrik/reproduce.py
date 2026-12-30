"""Radio rise of 2MFGC 1722 and yearly medians in visible (ZTF) and infrared light (NEOWISE)."""
import csv
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "radio.csv")) as f:
    rows = list(csv.DictReader(f))
for low, high, label in ((2.9, 3.1, "3 GHz"), (0.88, 0.95, "0.9 GHz")):
    s = [(r["date"], float(r["flux_mjy"]), float(r["error_mjy"])) for r in rows if low < float(r["frequency_ghz"]) < high]
    a, b = s[0], s[-1]
    print(f"{label}: " + ", ".join(f"{d} {v:.2f} +- {e:.2f} mJy" for d, v, e in s))
    print(f"    {b[1] / a[1]:.0f} times brighter, difference {(b[1] - a[1]) / np.hypot(a[2], b[2]):.0f} sigma")
d = 219.9 * 3.0857e24  # for the color redshift 0.048; three times more at 0.081
flux = [float(r["flux_mjy"]) for r in rows if r["survey"].startswith("VLASS")]
print(f"added radio luminosity at 3 GHz for z = 0.048: {4 * np.pi * d ** 2 * (flux[-1] - flux[0]) * 1e-26 / 1.0479:.1e} erg/s/Hz")
w = np.loadtxt(os.path.join(HERE, "neowise.csv"), delimiter=",", skiprows=1)
visit = np.round((w[:, 0] - w[0, 0]) / 182.6)
print("NEOWISE W1 per visit:", [f"{np.median(w[visit == v, 1]):.2f}" for v in np.unique(visit)])
z = np.loadtxt(os.path.join(HERE, "ztf.csv"), delimiter=",", skiprows=1)
for band, name in ((1, "g"), (2, "r")):
    k = z[z[:, 1] == band]
    year = np.floor(2000 + (k[:, 0] - 51544.5) / 365.25)
    print(f"ZTF {name} per year:", {int(y): round(float(np.median(k[year == y, 2])), 2) for y in np.unique(year)})
