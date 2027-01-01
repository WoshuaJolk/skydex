#!/usr/bin/env python3
"""Measure how strongly a star shows the line pattern of Przybylski's Star (HD 101065) in its averaged Gaia DR4 fine spectrum.

spectra-21.csv holds the spectra of HD 101065 (first star) and of our 20 clearest stars (f: light, e: its error), and the
middle spectrum of ordinary early F stars. The script measures strength and likeness again and compares them with
stars-264.csv.
Strength 1 means: the dips differ from an ordinary star's exactly as much as those of HD 101065.
"""
import csv, os
import numpy as np
from scipy.ndimage import gaussian_filter1d, percentile_filter

HERE = os.path.dirname(os.path.abspath(__file__))
Z = np.genfromtxt(os.path.join(HERE, "spectra-21.csv"), delimiter=",", names=True, deletechars="")
WL, ID = Z["wavelength_nm"], [c[2:] for c in Z.dtype.names if c.startswith("f_")]
USE = np.ones(len(WL), bool)
for line in (849.8, 854.2, 866.2):          # the calcium triplet is left out
    USE &= np.abs(WL - line) >= 0.9


def flat(f):
    f = np.asarray(f, float).copy()
    f[~np.isfinite(f)] = 1
    return f / gaussian_filter1d(percentile_filter(f, 75, size=161), 30)


PATTERN, ORDINARY = flat(Z["f_" + ID[0]]), Z["ordinary_star"]


def measure(flux, error):
    f, e = flat(flux), np.asarray(error, float)
    w = np.where(USE & np.isfinite(e) & (e > 0), 1 / np.maximum(e, 1e-4) ** 2, 0)
    w = np.minimum(w, np.median(w[w > 0]) * 3)
    best = None
    for blur in (0, 1, 2, 4, 7):            # wider lines: faster rotation
        p, o = [gaussian_filter1d(a - 1, blur) if blur else a - 1 for a in (PATTERN, ORDINARY)]
        for shift in range(-6, 7):          # speed along the line of sight
            p_, o_ = np.roll(p, shift), np.roll(o, shift)
            h, y = p_ - o_, f - 1 - o_
            h, y = h - np.average(h, weights=w), y - np.average(y, weights=w)
            hh, hy, yy = (w * h * h).sum(), (w * h * y).sum(), (w * y * y).sum()
            gain = np.sign(hy) * hy * hy / hh
            if best is None or gain > best[0]:
                best = (gain, hy / hh, hy / np.sqrt(hh * yy))
    return best[1], best[2], np.sqrt(max(best[0], 0))


if __name__ == "__main__":
    table = {r["gaia_dr4"]: r for r in csv.DictReader(open(os.path.join(HERE, "stars-264.csv")))}
    worst = 0
    print("gaia_dr4              strength likeness significance   in the table")
    for i in ID:
        s, l, z = measure(Z["f_" + i], Z["e_" + i])
        t = table.get(i)
        print(f"{i:20s}  {s:6.2f}   {l:6.2f}   {z:8.1f}       " + (f"{t['line_strength']} {t['line_likeness']}" if t else "HD 101065 itself"))
        if t:
            worst = max(worst, abs(s - float(t["line_strength"])), abs(l - float(t["line_likeness"])))
    print(f"largest difference from the table: {worst:.3f}")
