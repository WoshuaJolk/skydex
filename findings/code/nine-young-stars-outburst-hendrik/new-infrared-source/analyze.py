#!/usr/bin/env python3
# Median flux of the source and of comparison stars at three epochs. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
S = R("spherex.csv"); T = (("autumn 2025", 60900, 61050), ("March 2026", 61050, 61200), ("autumn 2026", 61250, 61400))
def m(o, a, b, lo, hi):
    v = [float(r["flux_mjy"]) for r in S if r["object"] == o and a <= float(r["mjd"]) < b and lo <= float(r["wavelength_um"]) < hi]
    return (median(v), len(v)) if v else (float("nan"), 0)
for o in sorted({r["object"] for r in S}, key=lambda x: (x != "target", x)):
    for lo, hi in ((1.9, 2.4), (3.3, 3.9), (4.3, 4.9)):
        print(f"{o}, {lo}-{hi} um: " + ", ".join(f"{n} {m(o, a, b, lo, hi)[0]:.2f} mJy ({m(o, a, b, lo, hi)[1]})" for n, a, b in T))
# Spitzer GLIMPSE magnitudes of the faint red source at this position, zero points 280.9 and 179.7 Jy
for lo, hi, mag, z, n in ((3.3, 3.9, 16.36, 280.9, "3.6"), (4.3, 4.9, 14.90, 179.7, "4.5")):
    old = z * 1e3 * 10 ** (-.4 * mag); rise = m("target", *T[2][1:], lo, hi)[0] - m("target", *T[0][1:], lo, hi)[0]
    print(f"rise at {n} um: {rise:.1f} mJy, earlier source {old:.3f} mJy, so about {(rise + old) / old:.0f} times brighter")
Y = {}
for r in R("neowise.csv"): Y.setdefault(round(2000 + (float(r["mjd"]) - 51544.5) / 365.25), []).append(171787 * 10 ** (-.4 * float(r["w2_mag"])))
v = [median(x) for x in Y.values() if len(x) > 3]; print(f"NEOWISE W2 at this position, blended with neighbors: yearly medians {min(v):.2f} to {max(v):.2f} mJy, {min(Y)} to {max(Y)}")
