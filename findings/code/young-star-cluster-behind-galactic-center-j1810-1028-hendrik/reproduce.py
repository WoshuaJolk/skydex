"""Counts stars that share color and motion with the brightest cluster star, in the cluster and in the ring around it."""
import csv
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "gaia_field.csv"))))
col = {k: np.array([float(r[k]) for r in rows]) for k in rows[0]}
RA, DEC, PMRA, PMDEC = 272.67700, -10.48100, -1.875, -3.535
i = np.where((col["gmag"] < 14.7) & (abs(col["pmra"] - PMRA) < 0.01))[0][0]
RA, DEC = col["ra_icrs"][i], col["de_icrs"][i]
dist = np.hypot((col["ra_icrs"] - RA) * np.cos(np.radians(DEC)), col["de_icrs"] - DEC) * 3600
err = np.hypot(col["e_pmra"], 0.05)
motion = np.hypot((col["pmra"] - PMRA) / err, (col["pmde"] - PMDEC) / err) < 3
pick = motion & (col["bp_rp"] < 1.95) & (col["gmag"] < 19.6)
ring = pick & (dist > 60) & (dist < 300)
for radius in (12, 25):
    found = pick & (dist < radius)
    print(f"within {radius} arcsec: {found.sum()} stars, expected by chance {ring.sum() * radius ** 2 / (300 ** 2 - 60 ** 2):.3f}")
m = pick & (dist < 25)
w = col["e_plx"][m] ** -2
print(f"mean parallax {(col['plx'][m] * w).sum() / w.sum():.3f} +- {w.sum() ** -0.5:.3f} mas (Gaia DR3, zero point about -0.03)")
w = err[m] ** -2
print(f"mean motion {(col['pmra'][m] * w).sum() / w.sum():.2f} east, {(col['pmde'][m] * w).sum() / w.sum():.2f} north, mas per year")
field = (dist > 60) & (dist < 300) & (col["gmag"] < 19.6)
print(f"color BP-RP: cluster {np.median(col['bp_rp'][m]):.2f}, field {np.nanmedian(col['bp_rp'][field]):.2f}")
