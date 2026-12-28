#!/usr/bin/env python3
# Nebula brightness per band and the kinematics of the star. Needs numpy.
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = np.loadtxt(os.path.join(H, "decam_griz.csv"), delimiter=",").reshape(4, 145, 145) / 1000; im = dict(zip("griz", D))
n = im["r"].shape[0]; yy, xx = np.indices((n, n)); cx, cy = 72, 82; d = np.hypot(xx - cx, yy - cy)   # 0.8 arcsec pixels, star at (77, 60)
def grow(m, k):
    for _ in range(k): m = m | np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)
    return m
stars = grow(im["z"] - np.median(im["z"]) > 0.15, 2) | (np.hypot(xx - 77, yy - 60) < 12)   # the nebula is faint in z, so z marks the stars
neb = (d < 31) & ~stars; ring = (d > 38) & (d < 60) & ~stars
for b in "griz":
    s = np.median(im[b][ring]); e = 1.48 * np.median(abs(im[b][ring] - s)); f = (im[b][neb] - s).mean() * np.pi * 31 ** 2; o = [(im[b][ring & (xx > a) & (xx < a + 22)] - s).mean() for a in range(10, 135, 22) if (ring & (xx > a) & (xx < a + 22)).sum() > 75]
    print(f"{b}: nebula {f:.1f} +- {np.std(o) * np.pi * 31 ** 2:.1f} nMgy, mag {22.5 - 2.5 * np.log10(max(f, 1e-3)):.2f}")
plx, eplx, pm, b = 0.2164, 0.0111, 14.195, -24.348
k = 1 / plx; print(f"Distance {k:.2f} kpc ({1 / (plx + eplx):.2f} to {1 / (plx - eplx):.2f}), speed across the sky {4.74 * pm * k:.0f} km/s, {-k * np.sin(np.radians(b)):.2f} kpc below the Galactic plane, 60 arcsec = {60 / 206.265 * k:.2f} pc")
R = list(csv.DictReader(open(os.path.join(H, "spherex_star.csv")))); w, f = np.array([(float(r["wavelength_um"]), float(r["flux_mjy"])) for r in R]).T
print("SPHEREx, star: " + ", ".join(f"{c} um {np.median(f[(w > c * .96) & (w < c * 1.04)]):.0f} mJy" for c in (1.0, 1.65, 2.3, 3.0, 4.0, 4.9)))
