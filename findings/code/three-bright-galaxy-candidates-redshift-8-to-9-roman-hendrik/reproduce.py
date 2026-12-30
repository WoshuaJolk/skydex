"""Redshift from the hydrogen break for three sources, using only the fluxes in fluxes.csv.

Model: a power law that is dark shortward of Lyman alpha, seen through box-shaped filters.
The published numbers in the entry use galaxy templates and the official filter curves."""
import csv
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BAND = {"F087": (0.760, 0.977), "F106": (0.927, 1.192), "F129": (1.131, 1.454), "F146": (0.927, 2.000), "F213": (1.950, 2.300)}
NAMES = list(BAND)
Z = np.arange(5.0, 12.0, 0.01)
SLOPE = np.arange(-3.0, 1.01, 0.1)


def band_mean(z, slope, lo, hi):
    lam = np.linspace(lo, hi, 400)
    f = np.where(lam > 0.121567 * (1 + z), (lam / 1.5) ** (slope + 2), 0.0)
    return np.sum(f / lam) / np.sum(1 / lam)


GRID = np.array([[[band_mean(z, s, *BAND[b]) for b in NAMES] for s in SLOPE] for z in Z])


def distance_modulus(z, h0=67.7, om=0.31):
    x = np.linspace(0, z, 4000)
    d = 299792.458 / h0 * np.trapezoid(1 / np.sqrt(om * (1 + x) ** 3 + 1 - om), x) * (1 + z)
    return 5 * np.log10(d) + 25


for r in csv.DictReader(open(os.path.join(HERE, "fluxes.csv"))):
    f = np.array([float(r[b]) for b in NAMES])
    e = np.hypot([float(r["e_" + b]) for b in NAMES], 0.06 * np.abs(f))
    amp = (GRID * f / e**2).sum(2) / (GRID**2 / e**2).sum(2)
    chi = (((GRID * amp[..., None] - f) / e) ** 2).sum(2)
    i, j = np.unravel_index(chi.argmin(), chi.shape)
    ok = Z[chi.min(1) < chi.min() + 4]
    at = 0.150 * (1 + Z[i])
    mag = 31.4 - 2.5 * np.log10(amp[i, j] * (at / 1.5) ** (SLOPE[j] + 2))
    lum = mag - distance_modulus(Z[i]) + 2.5 * np.log10(1 + Z[i])
    print(f"{r['name']} {r['method']:16s} z = {Z[i]:.2f} (95%: {ok.min():.2f} to {ok.max():.2f})  chi2 {chi.min():5.1f}  break at {0.121567 * (1 + Z[i]):.2f} um  M(1500 A) = {lum:.1f}")
