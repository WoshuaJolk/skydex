#!/usr/bin/env python3
# Infrared flares of four galaxy nuclei in NEOWISE and SPHEREx, with control stars. Needs numpy.
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
N, S, O = rd("neowise.csv"), rd("spherex_photometry.csv"), rd("objects.csv"); yr = lambda t: 2000 + (t - 51544.5) / 365.25
for name in [o["field"] for o in O if o["object"] == "target"]:
    n = [x for x in N if x["object"] == name]; t = np.array([float(x["mjd"]) for x in n]); f = 171787 * 10 ** (-0.4 * np.array([float(x["w2_mag"]) for x in n]))
    e = np.cumsum(np.r_[0, np.diff(t) > 40]); q = np.array([(yr(t[e == i].mean()), np.median(f[e == i])) for i in range(e[-1] + 1)]); med = np.median(q[q[:, 0] < 2023, 1])
    def g(o, v, l, h):
        r = [x for x in S if x["field"] == name and x["object"] == o and x["visit"] == str(v) and l < float(x["wavelength_um"]) < h]
        a = np.array([float(x["flux_mjy"]) for x in r]); return (np.median(a), 1.25 * a.std() / len(a) ** 0.5, len(a), yr(np.mean([float(x["mjd"]) for x in r]))) if len(a) > 2 else None
    print(f"{name}: NEOWISE 4.6 micron median before 2023 {med:.2f} mJy, last {q[-1, 1]:.2f} mJy in {q[-1, 0]:.1f}")
    for l, h in ((1.0, 1.6), (4.3, 4.9)):
        for o in [x["object"] for x in O if x["field"] == name]:
            if o != "target" and l < 4: continue
            r = [g(o, v, l, h) for v in (1, 2, 3)]; r = [x for x in r if x]
            if r: print(f"{name}, {o}, SPHEREx {l} to {h} micron: " + ", ".join(f"{x[0]:.2f} +- {x[1]:.2f} mJy in {x[3]:.1f} (n={x[2]})" for x in r) + (f"; peak over earlier median {max(x[0] for x in r) / med:.1f}" if o == "target" and l > 4 else ""))
