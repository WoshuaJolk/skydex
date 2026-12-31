#!/usr/bin/env python3
"""Companion masses of Gaia 1386979565629462912 and 5648541293198448512 from Gaia DR4 visit positions.

Needs numpy and orbit.py; no network; about a minute.
"""
import math, os
import numpy as np
from orbit import Orbit, companion

HERE = os.path.dirname(os.path.abspath(__file__))
# parallax, tentative bias (Gaia DR4 gaia_source); star masses: Yamaguchi et al. (arXiv:2512.07972) and Gaia DR4 nss_masses
# published DR3-based period, eccentricity and companion mass: arXiv:2512.07972
STARS = [
    ("1386979565629462912", 0.757274, -0.057976, (1.03, 0.05), 0.838, (873.1, 0.76), "1.61 +/- 0.22"),
    ("5648541293198448512", 1.003595, -0.062602, (0.96, 0.06), 0.896, (960.0, 0.71), "1.50 +/- 0.23"),
]

for sid, plx, bias, (m1, m1err), m1gaia, (P3, e3), published in STARS:
    print(f"=== Gaia DR4 {sid} (published companion {published} Suns)")
    o = Orbit(os.path.join(HERE, f"visits_{sid}.csv")).fit()
    raw = o.best
    o.set_jitter(); o.p, o.best = o.refine(o.p); o.describe(); o.copies(100)
    print(f"{o.n} visits; chi2 no orbit {o.null():.0f}; best orbit {raw:.0f} without extra error, {o.best:.0f} with {o.jitter:.3f} mas added")
    E = o.err
    print(f"period {o.p[0]:.0f} +/- {E['P']:.0f} d, eccentricity {o.p[1]:.2f} +/- {E['e']:.2f}, size {o.a:.3f} +/- {E['a']:.3f} mas, "
          f"tilt {o.tilt:.1f} +/- {E['tilt']:.1f} deg, parallax {o.parallax:.3f} +/- {E['parallax']:.3f} mas")
    per = o.periods(); g = o.scan(per); far = np.abs(per / o.p[0] - 1) > 0.15
    print(f"best trial period more than 15% away: {per[far][np.argmin(g[far, 0])]:.0f} d, chi2 {g[far, 0].min():.0f}")
    c, _ = o.held(P3, e3)
    c2, _ = o.held(P3, None)
    print(f"published period {P3:.0f} d and eccentricity {e3} held: chi2 higher by {c - o.best:.0f}; period only held: by {c2 - o.best:.0f}")
    rng = np.random.default_rng(int(sid[:6]))
    P, a = o.samples[:, 0], o.samples[:, 2]
    for name, x in (("listed parallax", plx), ("corrected parallax", plx - bias)):
        err = 0.0277 if sid.startswith("1386") else 0.0194
        draws = []
        for _ in range(4000):
            k = rng.integers(len(a))
            f = (a[k] / rng.normal(x, err)) ** 3 / (P[k] / 365.25) ** 2
            draws.append(companion(f, rng.normal(m1, m1err)))
        f = (o.a / x) ** 3 / (o.p[0] / 365.25) ** 2
        lo, hi = np.percentile(draws, [16, 84])
        print(f"   {name} {x:.3f}: star {m1} -> companion {companion(f, m1):.2f} Suns ({lo:.2f} to {hi:.2f}); "
              f"{100 * np.mean(np.array(draws) > 1.4):.0f}% of draws above 1.4; star {m1gaia} -> {companion(f, m1gaia):.2f}")
