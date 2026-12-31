"""Finds the redshift of J2127-6227 from its SPHEREx photometry: smooth continuum plus hydrogen and helium lines."""
import os

import numpy as np
from scipy.optimize import nnls

HERE = os.path.dirname(os.path.abspath(__file__))
wave, band, flux, err, _ = np.loadtxt(os.path.join(HERE, "spherex.csv"), delimiter=",", skiprows=1).T
err = np.hypot(err, 0.03 * flux)
KNOTS = np.log([0.74, 1.0, 1.3, 1.75, 2.2, 2.65, 3.4, 4.0, 4.6, 5.05])
GROUPS = (("H-beta + [O III]", ((0.48627, 1), (0.50082, 0.7))), ("H-alpha", ((0.65646, 1),)),
          ("He I + Pa-gamma", ((1.0833, 1), (1.0941, 1))), ("Pa-beta", ((1.2822, 1),)))
smooth = np.array([np.interp(np.log(wave), KNOTS, row) for row in np.eye(len(KNOTS))]).T


def chi2(z, y=flux):
    cols = []
    for _, lines in GROUPS:
        total = 0
        for rest, weight in lines:
            c = rest * (1 + z)
            s = np.hypot(band, c * 3500 / 299792) / 2.355
            total = total + weight * np.exp(-0.5 * ((wave - c) / s) ** 2)
        cols.append(total)
    lines_in = [i for i, c in enumerate(cols) if c.max() > 0.3]
    a = np.c_[smooth, np.array([cols[i] for i in lines_in]).reshape(-1, len(wave)).T]
    fit = nnls(a / err[:, None], y / err)[0]
    coef = np.zeros(len(KNOTS) + len(cols))
    coef[np.r_[np.arange(len(KNOTS)), len(KNOTS) + np.array(lines_in, int)]] = fit
    return np.sum(np.clip((a @ fit - y) / err, -5, 5) ** 2), coef


grid = np.arange(0, 5, 0.005)
c2 = np.array([chi2(z)[0] for z in grid])
best = grid[c2.argmin()]
base = smooth @ nnls(smooth / err[:, None], flux / err)[0]
none = np.sum(np.clip((base - flux) / err, -5, 5) ** 2)
far = np.abs(grid - best) > 0.1
print(f"best redshift {best:.3f}, chi squared {c2.min():.0f}, without lines {none:.0f}, best other redshift {grid[far][c2[far].argmin()]:.3f} with {c2[far].min():.0f}")
for (name, _), peak in zip(GROUPS, chi2(best)[1][len(KNOTS):]):
    print(f"{name}: peak {peak:.0f} uJy")
rng = np.random.default_rng(0)
gains = []
for _ in range(20):
    y = base + rng.permutation((flux - base) / err) * err
    gains.append(none - min(chi2(z, y)[0] for z in np.arange(0, 5, 0.02)))
print(f"improvement by the lines {none - c2.min():.0f}, at most {max(gains):.0f} in 20 scrambled spectra")
