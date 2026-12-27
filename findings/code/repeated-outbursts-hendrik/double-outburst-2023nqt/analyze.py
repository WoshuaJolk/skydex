#!/usr/bin/env python3
"""Weighted mean flux in time windows, peak ratio and absolute magnitudes. Needs numpy."""
import csv, os
import numpy as np
r = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lightcurve.csv"))))
R = np.array([(float(x["mjd"]), float(x["flux_ujy"]), float(x["err_ujy"])) for x in r if x["band"] == "r"])
def mean(a, b):
    q = R[(R[:, 0] >= a) & (R[:, 0] < b)]; w = 1 / q[:, 2] ** 2
    return (q[:, 1] * w).sum() / w.sum(), w.sum() ** -.5, len(q)
W = [("Before, April to 13 July 2023", 60050, 60143), ("First outburst, 22 July to 5 August", 60147, 60162), ("Fading, 26 August to 8 September", 60182, 60196),
     ("28 September to 17 October", 60215, 60235), ("19 October to 3 November", 60236, 60252), ("Second outburst, 17 December", 60295, 60296), ("28 December 2023", 60306, 60307), ("18 to 30 March 2024", 60386, 60400)]
F = {}
for n, a, b in W:
    f, e, k = mean(a, b); F[n] = f; print(f"{n}: {f:.1f} +- {e:.1f} microjansky ({k} images)")
base = F[W[0][0]]; DM = 36.41  # z = 0.0416, Planck 2018
for n in (W[1][0], W[5][0]): print(f"{n}: absolute magnitude {23.9 - 2.5 * np.log10(F[n] - base) - DM:.1f} (r band, no extinction correction)")
print(f"Second outburst over first: factor {(F[W[5][0]] - base) / (F[W[1][0]] - base):.1f} above the earlier level")
