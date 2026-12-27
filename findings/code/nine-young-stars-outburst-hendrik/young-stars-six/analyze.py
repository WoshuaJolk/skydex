#!/usr/bin/env python3
# Infrared outbursts of six young stars in NEOWISE and SPHEREx, with control stars. Needs numpy.
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
N, S, O = rd("neowise.csv"), rd("spherex_photometry.csv"), rd("objects.csv"); yr = lambda t: 2000 + (t - 51544.5) / 365.25
for name in [o["field"] for o in O if o["object"] == "target"]:
    n = [x for x in N if x["object"] == name]; t = np.array([float(x["mjd"]) for x in n]); f = 171787 * 10 ** (-0.4 * np.array([float(x["w2_mag"]) for x in n]))
    e = np.cumsum(np.r_[0, np.diff(t) > 40]); q = np.array([(yr(t[e == i].mean()), np.median(f[e == i])) for i in range(e[-1] + 1)]); med = np.median(q[:, 1])
    def g(o, v):
        r = [x for x in S if x["field"] == name and x["object"] == o and x["visit"] == v and 4.3 < float(x["wavelength_um"]) < 4.9]
        a = np.array([float(x["flux_mjy"]) for x in r]); return (np.median(a), 1.25 * a.std() / len(a) ** 0.5, len(a), yr(np.mean([float(x["mjd"]) for x in r]))) if len(a) > 4 else None
    a, b = g("target", "1"), g("target", "2")
    print(f"{name}: NEOWISE 4.6 micron median {med:.1f} mJy, last {q[-1, 1]:.1f} mJy in {q[-1, 0]:.1f}; SPHEREx {a[0]:.1f} +- {a[1]:.1f} mJy in {a[3]:.1f} (n={a[2]}) and {b[0]:.1f} +- {b[1]:.1f} mJy in {b[3]:.1f} (n={b[2]}); peak over median {max(a[0], b[0]) / med:.0f}")
    r = []
    for o in [x["object"] for x in O if x["field"] == name and x["object"] != "target"]:
        c, d = g(o, "1"), g(o, "2")
        if c and d and c[0] > 0 and d[0] > 0: r.append(d[0] / c[0])
    print(f"{name}: control stars, second over first SPHEREx visit: " + ", ".join(f"{x:.2f}" for x in r))
