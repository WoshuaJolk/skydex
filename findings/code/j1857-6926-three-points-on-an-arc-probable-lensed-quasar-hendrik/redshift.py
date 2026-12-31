"""Redshift of J1857+6926 from emission lines in SPHEREx data."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
wave, flux, err = np.loadtxt(os.path.join(HERE, "spherex_j1857.csv"), delimiter=",", skiprows=1).T
k = np.isfinite(flux) & (err > 5)
wave, flux, err = wave[k], flux[k], np.hypot(err[k], 0.05 * np.abs(flux[k]))
lines = np.array([0.2799, 0.4863, 0.6565, 1.0833, 1.2822, 1.8756])  # micron, at rest
knots = np.log([0.74, 1.0, 1.3, 1.75, 2.2, 2.65, 3.4, 4.0, 4.6, 5.05])
base = np.array([np.interp(np.log(wave), knots, e) for e in np.eye(knots.size)]).T
grid, chi = np.arange(0.2, 5, 0.005), []
for z in grid:
    g = np.exp(-0.5 * ((wave[:, None] / (lines * (1 + z)) - 1) / 0.013) ** 2)
    a = np.c_[base, g[:, g.max(0) > 0.3]] / err[:, None]
    chi.append((np.clip(a @ np.linalg.lstsq(a, flux / err, rcond=None)[0] - flux / err, -5, 5) ** 2).sum())
chi = np.array(chi)
best = grid[chi.argmin()]
print(f"redshift {best:.3f}, next best worse by {chi[np.abs(grid - best) > 0.1].min() - chi.min():.0f} in chi squared")
