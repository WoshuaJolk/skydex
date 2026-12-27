#!/usr/bin/env python3
"""Iron line strengths from the spectra and size of the infrared flares. Needs numpy."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
S = {}
for r in rd("spectra.csv"): S.setdefault((r["object"], r["epoch"], r["arm"]), []).append([float(r[k]) for k in ("wavelength_A", "flux", "ivar")])
L = [("[O III] 5007", 5008.24), ("[Fe VII] 5721", 5722.3), ("[Fe VII] 6087", 6088.7), ("[Fe X] 6375", 6376.3), ("[Fe XI] 7892", 7894.0)]
def line(o, e, l, z, flux=False):
    for arm in "RZBS":
        v = S.get((o, e, arm))
        if not v: continue
        x, f, iv = np.array(v).T; u = x - l * (1 + z)
        if not ((u < -38).any() and (u > 38).any()): continue
        q = (abs(u) < 7) & (iv > 0); c = (abs(u) > 14) & (abs(u) < 40) & (iv > 0)
        if q.sum() < 5 or c.sum() < 12: continue
        m = np.polyval(np.polyfit(u[c], f[c], 2), u); d = np.gradient(x); s = max(1, np.std(((f - m) * np.sqrt(iv))[c])); n = 1 if flux else m
        return ((f - m) / n * d)[q].sum(), s * np.sqrt((d ** 2 / np.where(iv > 0, iv, 1) / n ** 2)[q].sum())
for r in rd("catalog.csv"):
    o, z = r["object"], float(r["redshift"])
    for n, l in L:
        v = line(o, "DESI", l, z)
        print(f"{o} {n}: " + (f"equivalent width {v[0]:.2f} +- {v[1]:.2f} A ({v[0] / v[1]:.1f} sigma)" if v else "not covered"))
    a = np.array([[float(k[c]) for c in ("year", "w2_relative", "w2_err")] for k in rd("neowise.csv") if k["object"] == o]); b = np.median(np.sort(a[:, 1])[:max(5, len(a) // 2)]); i = a[:, 1].argmax()
    print(f"{o} WISE 4.6 micron: peak {a[i, 1] / b:.1f} times the quiet level in {a[i, 0]:.1f}")
o = "J2242+1243"
for e in ("SDSS 2001", "SDSS 2002", "DESI"):
    print(o, e, ", ".join("%s flux %.0f +- %.0f" % (n, *line(o, e, l, .0911, True)) for n, l in (L[0], L[3])))
