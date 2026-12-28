#!/usr/bin/env python3
"""Decline rate, color and power-law slope of the transient. Needs numpy."""
import csv, os
import numpy as np
r = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lightcurve.csv"))))
D = {(x["band"], x["date"]): (float(x["mjd"]), float(x["flux_ujy"]), float(x["err_ujy"])) for x in r}
t0, f0, _ = D["VIS", "2024-08-26"]; tb, fb, eb = D["VIS", "2024-08-15"]
print(f"Before: {fb:.2f} +- {eb:.2f} microjansky, {t0 - tb:.1f} days earlier; rise of at least {2.5 * np.log10(f0 / (3 * eb)):.1f} mag")
for d in ("2024-09-07", "2024-09-14", "2024-09-27"):
    t, f, e = D["VIS", d]; print(f"{d}: {t - t0:.1f} days after the first detection, {2.5 * np.log10(f0 / f):.2f} +- {1.086 * e / f:.2f} mag fainter")
W = dict(VIS=.715, Y=1.081, J=1.367, H=1.772)
for d in ("2024-08-26", "2024-09-07"):
    x = np.log([1 / W[b] for b in W]); k = [k for k in D if k[1] == d]; y = np.array([D[b, d][1] for b in W]); s = np.array([D[b, d][2] for b in W]) / y
    p, c = np.polyfit(x, np.log(y), 1, w=1 / s, cov="unscaled"); print(f"{d}: flux density rises with frequency to the power {p[0]:.2f} +- {c[0, 0] ** .5:.2f}")
