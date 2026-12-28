#!/usr/bin/env python3
# Cyclotron humps in five DESI spectra and ZTF periods of three of the pairs. Needs numpy.
import csv, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
S = list(csv.DictReader(open(H + "/spectra.csv")))
for n, lo, hi, a, b in (("J1732+1612", 6270, 6950, 6100, 7120), ("J1732+1612", 4750, 5250, 4600, 5400), ("J1558+0410", 8650, 9750, 8500, 9800),
                        ("J0814+0518", 4850, 5700, 4650, 5950), ("J0207+1745", 3950, 4750, 3850, 5000), ("J2221+0018", 4350, 4900, 4150, 5050)):
    r = [(float(x["wavelength_a"]), float(x["flux_1e-17"])) for x in S if x["star"] == n]
    f = lambda c: np.median([y for w, y in r if abs(w - c) < 90])
    m = [(w, y) for w, y in r if lo <= w <= hi]; base = lambda w: f(a) + (f(b) - f(a)) * (w - a) / (b - a)
    e = np.array([y - base(w) for w, y in m]); w = np.array([x[0] for x in m]); k = e > .5 * e.max()
    print(f"{n}: hump near {np.average(w[k], weights=e[k]):.0f} A, peak {e.max():.2f} above a baseline of {base(w[e.argmax()]):.2f} (1e-17 erg/s/cm2/A)")
print("field of 54 MG: harmonics 3 and 4 at", [round(1.071e8 / 54 / k / 100) for k in (3, 4)], "A")
Z = list(csv.DictReader(open(H + "/ztf.csv")))
def gain(n, P):
    g = 0
    for q in "gri":
        r = [x for x in Z if x["star"] == n and x["band"] == q]
        if len(r) < 25: continue
        t, y, s = (np.array([float(x[k]) for x in r]) for k in ("bjd_minus_2400000p5", "rel_flux", "err"))
        w = 1 / np.hypot(s, .02); y = np.clip(y, *np.percentile(y, [.5, 99.5])); X = 2 * np.pi * t * 24 / P
        A = np.stack([np.ones_like(X)] + [f(h * X) for h in (1, 2) for f in (np.cos, np.sin)], 1) * w[:, None]
        c = np.sum((w * (y - np.average(y, weights=w * w))) ** 2); p = np.linalg.lstsq(A, y * w, rcond=None)[0]
        g += (c - np.sum((y * w - A @ p) ** 2)) / (c / len(y))
    return g
for n, P0 in (("J1732+1612", 3.2858), ("J1558+0410", 3.0856), ("J0814+0518", 4.3121)):
    G = np.arange(P0 - .002, P0 + .002, 5e-6); g = [gain(n, P) for P in G]; o = [gain(n, P) for P in np.linspace(2.1, 4.7, 400)]
    print(f"{n}: best period {G[int(np.argmax(g))]:.5f} h, gain {max(g):.0f}, median elsewhere {np.median(o):.0f}")
