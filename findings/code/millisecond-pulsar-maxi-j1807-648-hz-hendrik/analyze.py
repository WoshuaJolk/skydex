"""Pulsation strength from the Fourier sums of each data segment."""
import csv
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "segments.csv"))))
n = np.array([float(r["photons"]) for r in rows])
day = np.array([float(r["start_s"]) for r in rows]) / 86400
def power(name):
    return 2 * np.array([float(r["re_" + name]) ** 2 + float(r["im_" + name]) ** 2 for r in rows]) / n
for name, label in (("647", "647.6872 Hz"), ("324", "323.8436 Hz (half)"), ("control", "700.123 Hz (control)")):
    z = power(name)
    print(f"{label}: summed power {z.sum():.0f}, noise alone gives {2 * len(z)} +- {2 * len(z) ** 0.5:.0f}")
z = power("647")
for a, b in ((0, 8), (8, 14), (14, 30)):
    m = (day >= a) & (day < b)
    print(f"Days {a} to {b} after MJD 60133: {z[m].sum():.0f}, noise alone gives {2 * m.sum()}")
f, x, pb = 647.6872100, 0.0351137, 7645.0879
print(f"Orbital speed of the neutron star along the line of sight: {2 * np.pi * x / pb * 299792.458:.2f} km/s")
print(f"Mass function: {4 * np.pi ** 2 * x ** 3 / (4.925490947e-6 * pb ** 2):.2e} solar masses")
