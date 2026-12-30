"""Distance between star and pulsar, chance of an unrelated star, change of the slowdown, and a one or two star fit to the DECam image."""
import csv
import os

import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
RA = 15 * (8 + 57 / 60 + 55.832 / 3600)
DEC = -(44 + 24 / 60 + 10.65 / 3600)
COS = np.cos(np.radians(DEC))
rows = list(csv.DictReader(open(os.path.join(HERE, "gaia_dr4_field.csv"))))
star = rows[0]
print("star", star["source_id"], "G", star["phot_g_mean_mag"])
for year in (2010.4, 2012.0):
    dt = year - float(star["ref_epoch"])
    dx = (float(star["ra"]) - RA) * COS * 3.6e6 + float(star["pmra"]) * dt
    dy = (float(star["dec"]) - DEC) * 3.6e6 + float(star["pmdec"]) * dt
    print(f"  star moved back to {year}: {np.hypot(dx, dy):.0f} mas from the radio position, {np.hypot(dx / 21, dy / 20):.1f} times the error")
chance = len(rows) / 72.0**2 * 0.053**2
print(f"{len(rows)} stars within 72 arcsec: chance of one within 0.053 arcsec {chance:.1e}, for 911 pulsars {911 * chance:.3f}")
f1 = [(float(r["mjd"]), float(r["f1_hz_per_s"])) for r in csv.DictReader(open(os.path.join(HERE, "pulsar.csv")))]
for (t1, a), (t2, b) in zip(f1, f1[1:]):
    print(f"MJD {t1:.0f} to {t2:.0f}: second derivative {(b - a) / (t2 - t1) / 86400:.2e} Hz/s^2")

image = np.loadtxt(os.path.join(HERE, "decam_z.csv"), delimiter=",")
yy, xx = np.indices(image.shape)
cy, cx = np.unravel_index(np.argmax(image), image.shape)
use = (abs(yy - cy) < 9) & (abs(xx - cx) < 9)


def moffat(x, y, width, beta):
    return (1 + ((xx - x) ** 2 + (yy - y) ** 2) / width**2) ** -beta


def rest(p):
    model = p[0] * moffat(p[1], p[2], p[3], p[4]) + p[5]
    if len(p) > 6:
        model = model + p[6] * moffat(p[7], p[8], p[3], p[4])
    return (model - image)[use]


top = image.max()
one = least_squares(rest, [top, cx, cy, 3, 3, 0], x_scale=[top, 1, 1, 1, 1, top])
best = None
for dx, dy in ((1.5, 0), (-1.5, 0), (0, 1.5), (0, -1.5)):
    fit = least_squares(rest, [top * 0.8, cx, cy, 3, 3, 0, top * 0.2, cx + dx, cy + dy], x_scale=[top, 1, 1, 1, 1, top, top, 1, 1])
    if best is None or fit.cost < best.cost:
        best = fit
p = best.x
print(f"DECam z: squared residuals {one.cost / best.cost:.1f} times smaller with two stars, distance {0.262 * np.hypot(p[1] - p[7], p[2] - p[8]):.2f} arcsec")
