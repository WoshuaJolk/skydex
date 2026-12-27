#!/usr/bin/env python3
"""Period of WD J0825+7411 from ZTF, orbital phase of both DESI spectra, strength of the Ca II lines. Needs numpy, about ten seconds."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = {}
for r in csv.DictReader(open(os.path.join(H, "ztf_J0825.csv"))):
    D.setdefault((r["band"], r["oid"]), []).append((float(r["hjd"]) - 2400000.5, float(r["mag"]), float(r["magerr"])))
X = {"zg": [], "zr": []}
for (b, o), v in D.items():
    a = np.array(v)
    if len(a) < 30: continue
    a[:, 1] -= np.median(a[:, 1]); a = a[abs(a[:, 1]) < 4 * 1.48 * np.median(abs(a[:, 1]))]; a[:, 2] = np.hypot(a[:, 2], .005); X[b].append(a)
X = {b: np.vstack(v) for b, v in X.items()}
def power(f):
    d = np.zeros(len(f))
    for a in X.values():
        t, m, w = a[:, 0], a[:, 1], 1 / a[:, 2] ** 2; m = m - (m * w).sum() / w.sum()
        for i in range(0, len(f), 4000):
            p = 2 * np.pi * np.outer(f[i:i + 4000], t); c, s = np.cos(p), np.sin(p)
            cc, ss, cs, yc, ys = (c * c) @ w, (s * s) @ w, (c * s) @ w, c @ (m * w), s @ (m * w)
            d[i:i + 4000] += (yc ** 2 * ss - 2 * yc * ys * cs + ys ** 2 * cc) / (cc * ss - cs ** 2)
    return d
f = np.arange(4, 24, 1 / 19200); d = power(f); best = f[d.argmax()]
print("Strongest periods between 1 and 6 hours:")
top = []
for i in np.argsort(-d):
    if all(abs(f[i] - q) > .02 for q in top):
        top.append(f[i]); print(f"  {24 / f[i]:.4f} h, chi-square gain {d[i]:.1f}")
    if len(top) == 3: break
g = np.linspace(best - 2e-3, best + 2e-3, 4001); dd = power(g); fb = g[dd.argmax()]; ok = g[dd > dd.max() - 1]; print(f"Best period {24 / fb:.6f} +- {24 / fb ** 2 * (ok.max() - ok.min()) / 2:.6f} h")
ph = 0
for b, a in X.items():
    w = 1 / a[:, 2] ** 2; x = 2 * np.pi * fb * (a[:, 0] - 59500); M = np.c_[np.cos(x), np.sin(x), np.ones(len(a))]
    c = np.linalg.solve(M.T @ (M * w[:, None]), M.T @ (a[:, 1] * w)); print(f"Half range {b}: {1000 * np.hypot(c[0], c[1]):.1f} mmag")
    if b == "zr": ph = np.arctan2(-c[1], -c[0]) / 2 / np.pi
for n, t in (("2021-10-23", 59511.4310), ("2021-10-28", 59516.4854)):
    print(f"DESI spectrum {n}: phase {((t - 59500) * fb - ph) % 1:.2f} (0 and 1 = brightest)")
S = {}
for r in csv.DictReader(open(os.path.join(H, "spectra.csv"))): S.setdefault(r["spectrum"], []).append((float(r["wavelength_A"]), float(r["flux"]), float(r["ivar"])))
for n, v in S.items():
    x, y, iv = np.array(v).T; z = 1 + (60 if "J0825" in n else -130) / 299792.458; out = []
    for l, b in ((8498.02, 20), (8542.09, 30), (8662.14, 30)):
        u = x - l * z; q = (abs(u) < 3) & (iv > 0); c = (abs(u) > 8) & (abs(u) < b) & (iv > 0); m = np.polyval(np.polyfit(u[c], y[c], 2), u); e = max(1, np.std(((y - m) * np.sqrt(iv))[c]))
        out.append(f"{((y - m) / m)[q].sum() * .8:+.2f} +- {.8 * e * np.sqrt((1 / iv[q] / m[q] ** 2).sum()):.2f}")
    print(f"{n}: Ca II 8498, 8542, 8662 equivalent width in emission (A): " + ", ".join(out))
