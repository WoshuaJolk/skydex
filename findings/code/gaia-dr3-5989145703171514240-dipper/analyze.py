"""Reproduce the numbers quoted for Gaia DR3 5989145703171514240.

Usage: python3 analyze.py   (needs numpy and pandas; reads the CSV files next to it)

Inputs
  gaia_dr4_epochs.csv  Gaia DR4 EPOCH_PHOTOMETRY, one row per transit
  tess_3h.csv          3-hour medians of the TESS light curve served by
                       ASAS-SN Sky Patrol V3 (source 5061124741202733231)
"""
import pathlib

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).parent
TESS_ZERO_JY = 2416.0      # TESS magnitude zero point
T_MAG = 13.2               # approximate, from Gaia RP = 13.28
# Gaia RP flux of the brighter neighbours within 30 arcsec, relative to the target
NEIGHBOURS = {14.7: .058, 18.0: .122, 20.1: .035, 21.6: .024, 21.9: .066, 27.1: .021,
              27.9: .026, 28.2: .057, 28.6: .178, 28.63: .043, 29.9: .029}

g = pd.read_csv(HERE / "gaia_dr4_epochs.csv")
for b in ("g", "bp", "rp"):
    g["d_" + b] = g[b + "_mag"] - g[b + "_mag"].median()
mad = 1.4826 * g.d_g.abs().median()
dip = g[g.d_g > .3]
dates = (dip.mjd_tcb.diff() > 1).sum() + 1
print(f"Gaia: {len(g)} transits, MJD {g.mjd_tcb.min():.0f}-{g.mjd_tcb.max():.0f}, median G {g.g_mag.median():.2f}, "
      f"robust scatter {mad:.3f}, median error {g.g_mag_err.median():.4f}")
print(f"  transits fainter by > 0.3 mag: {len(dip)} on {dates} dates; brighter by > 0.3 mag: {(g.d_g < -.3).sum()}")
print(dip[["mjd_tcb", "d_g", "d_bp", "d_rp", "g_n_ccd"]].round(3).to_string(index=False))
c = dip.dropna(subset=["d_bp", "d_rp"])
print(f"  BP dimming / RP dimming: median {(c.d_bp / c.d_rp).median():.2f}, range {(c.d_bp / c.d_rp).min():.2f}-{(c.d_bp / c.d_rp).max():.2f} (n={len(c)})")

t = pd.read_csv(HERE / "tess_3h.csv")
target = TESS_ZERO_JY * 10 ** (-.4 * T_MAG) * 1e3
print(f"TESS: target about {target:.1f} mJy; brightest neighbour within 30 arcsec about {max(NEIGHBOURS.values()) * target:.1f} mJy")
f = np.linspace(.3, 1.5, 6000)
for s, x in t.groupby("sector"):
    m = x.flux_mjy.median()
    r = x.flux_mjy / m - 1
    y = r - np.polyval(np.polyfit(x.btjd - x.btjd.mean(), r, 2), x.btjd - x.btjd.mean())
    p = np.abs(np.exp(-2j * np.pi * np.outer(f, x.btjd)) @ y.to_numpy()) ** 2
    lost = m - x.flux_mjy.min()
    print(f"  sector {s}: strongest period {1 / f[p.argmax()]:.3f} d, skewness {x.flux_mjy.skew():+.2f}, deepest 3 h bin loses "
          f"{lost:.2f} mJy = {100 * lost / m:.0f}% of the aperture, {100 * lost / target:.0f}% of the target if it is the source")
