"""Reproduce the numbers quoted for Gaia DR4 4498941035267186304.

Usage: python3 analyze.py   (needs numpy and pandas; reads the CSV files next to it)

Inputs
  gaia_dr4_epochs.csv  Gaia DR4 EPOCH_PHOTOMETRY, one row per transit
  asassn_nightly.csv   nightly weighted means, ASAS-SN Sky Patrol V3 star 88255858,
                       quality 0, each camera scaled to its median, error < 12%
  neowise_visits.csv   medians per NEOWISE visit for the star and 7 field stars
  tess_3h.csv          3-hour medians, TESS source 5840904551501140234 (Sky Patrol V3)
"""
import pathlib

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).parent
g = pd.read_csv(HERE / "gaia_dr4_epochs.csv")
i = g.g_mag.idxmax()
for b in ("g", "bp", "rp"):
    d = g[b + "_mag"][i] - g[b + "_mag"].median()
    print(f"Gaia MJD {g.mjd_tcb[i]:.3f}: {b.upper()} fainter by {d:.2f} mag, {100 * 10 ** (-.4 * d):.0f}% of normal")

a = pd.read_csv(HERE / "asassn_nightly.csv")
n = a[(a.mjd - g.mjd_tcb[i]).abs() < .5].iloc[0]
print(f"ASAS-SN {n.band}, MJD {n.mjd:.3f}, {int(n.n_exposures)} exposures: {100 * n.relative_flux:.0f} +- {100 * n.relative_flux_err:.0f}% of normal")
for b, x in a.groupby("band"):
    d = x[(x.relative_flux < .75) & (x.relative_flux < 1 - 4 * x.relative_flux_err)]
    deep = d[d.relative_flux < .3]
    print(f"ASAS-SN {b}: {len(d)} dimmed nights of {len(x)} (MJD {x.mjd.min():.0f}-{x.mjd.max():.0f}); below 30%: {deep.mjd.round().astype(int).tolist()}")

v = pd.read_csv(HERE / "neowise_visits.csv")
for b in ("w1", "w2"):
    p = v.pivot(index="visit", columns="star", values=b)
    c = p.drop(columns="dipper")
    c = c - c.median()
    zero = c.median(axis=1)
    y = p.dipper - zero.reindex(p.index)
    y = (y - y.median()).dropna()
    s = c.sub(zero, axis=0).std()
    when = v[v.star == "dipper"].set_index("visit").mjd
    print(f"NEOWISE {b.upper()}: visit scatter {y.std():.3f} mag, controls {s.min():.3f}-{s.max():.3f}; faintest {y.max():+.3f} at MJD "
          f"{when[y.idxmax()]:.0f}, brightest {y.min():+.3f} at MJD {when[y.idxmin()]:.0f}")

t = pd.read_csv(HERE / "tess_3h.csv")
f = np.linspace(1 / 13, 1.2, 8000)
for s, x in t.groupby("sector"):
    r = (x.flux_mjy / x.flux_mjy.median() - 1).to_numpy()
    y = r - np.polyval(np.polyfit(x.btjd - x.btjd.mean(), r, 1), x.btjd - x.btjd.mean())
    y = np.clip(y, -3 * np.std(y), None)
    p = np.abs(np.exp(-2j * np.pi * np.outer(f, x.btjd)) @ y) ** 2
    k = np.abs(1 / f - 2.133) < .1
    print(f"TESS sector {s}: strongest period {1 / f[p.argmax()]:.2f} d; power near 2.13 d is {p[k].max() / p.max():.2f} of that; deepest 3 h bin {100 * r.min():.0f}%")
