#!/usr/bin/env python3
# Blind period search from 3.6 to 144 minutes in the Gaia DR4 G band measurements. Needs numpy. Takes a few minutes.
import csv, os, numpy as np
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gaia.csv"))))
def power(t, y, w, f0, df, n):
    out = np.empty(n); yy = (w * y * y).sum()
    for a in range(0, n, 20000):
        x = 2 * np.pi * np.outer(f0 + df * np.arange(a, min(a + 20000, n)), t); c, s = np.cos(x), np.sin(x)
        C, S, YC, YS = c @ w, s @ w, c @ (w * y), s @ (w * y); CC, SS, CS = (c * c) @ w - C * C, (s * s) @ w - S * S, (c * s) @ w - C * S
        out[a:a + 20000] = (SS * YC ** 2 + CC * YS ** 2 - 2 * CS * YC * YS) / (CC * SS - CS ** 2) / yy
    return out
def search(t, f, e):
    t = t - t.min(); w = 1 / np.hypot(e, .005) ** 2; w /= w.sum(); y = f - (w * f).sum(); df = .2 / t.max(); n = int(390 / df)
    z = power(t, y, w, 10., df, n); i = z.argmax(); p = 10 + i * df; o = z.copy(); o[abs(10 + np.arange(n) * df - p) < .05] = 0
    return 1440 / p, z[i], o.max()
rng = np.random.default_rng(1)
for s in ("J0211-3459", "J0846-4547", "J1442+3519", "J2359-3516"):
    t, f, e = (np.array([float(r[k]) for r in R if r["star"] == s]) for k in ("g_obs_time", "rel_flux", "err"))
    P, a, b = search(t, f, e); j = rng.permutation(len(t)); c = search(t, f[j], e[j])[1]; x = 2 * np.pi * (t - t.min()) * 1440 / P
    k = np.linalg.lstsq(np.stack([np.ones(len(t)), np.cos(x), np.sin(x)], 1) / e[:, None], f / e, rcond=None)[0]
    print(f"{s}: {len(t)} measurements, period {P:.5f} min, share of scatter explained {a:.2f}, next best {b:.2f}, shuffled {c:.2f}, half amplitude {100 * np.hypot(k[1], k[2]):.1f}%")
    m = np.median(t); print("  halves alone:", ", ".join(f"{search(t[g], f[g], e[g])[0]:.4f} min" for g in (t < m, t >= m)))
