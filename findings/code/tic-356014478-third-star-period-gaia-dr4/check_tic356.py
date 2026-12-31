#!/usr/bin/env python3
"""TIC 356014478, Gaia DR4 1636535307469148544: is there a third star on a 328.6-day orbit?

Needs numpy and orbit.py; no network; about a minute. Reads gaia_visits.csv (one mean position per Gaia DR4 visit).
"""
import math, os
import numpy as np
from orbit import Orbit, companion, ellipse, size_and_tilt

HERE = os.path.dirname(os.path.abspath(__file__))
PLX, BIAS = 2.160921, -0.060207                     # Gaia DR4 parallax and tentative bias, mas
A2_RSUN, A2_ERR, MC_SHARE, P2, E2 = 458, 38, 0.80, 328.6, 0.19   # Borkovits et al. 2026, arXiv:2604.04004

print("1. FREE FIT OF ONE ORBIT, all periods from 10 to 4000 days")
o = Orbit(os.path.join(HERE, "gaia_visits.csv")).fit()
raw = o.best
o.set_jitter(); o.p, o.best = o.refine(o.p); o.describe(); o.copies(60)
print(f"{o.n} visits; chi2 with no orbit {o.null():.0f}; best orbit {raw:.0f} without extra error, {o.best:.0f} with {o.jitter:.3f} mas added")
print(f"period {o.p[0]:.1f} +/- {o.err['P']:.1f} d, eccentricity {o.p[1]:.2f} +/- {o.err['e']:.2f}, size {o.a:.3f} +/- {o.err['a']:.3f} mas, tilt {o.tilt:.1f} +/- {o.err['tilt']:.1f} deg")
per = o.periods(); g = o.scan(per)
far = np.abs(per / o.p[0] - 1) > 0.1
print(f"best trial period more than 10% away: {per[far][np.argmin(g[far, 0])]:.0f} d, chi2 {g[far, 0].min():.0f}")

print("\n2. THE PUBLISHED PERIOD HELD AS THE ONLY ORBIT")
for e, name in ((E2, f"period {P2} d, e {E2}"), (None, f"period {P2} d, e free")):
    c, a = o.held(P2, e)
    print(f"{name}: chi2 {c:.0f} (higher by {c - o.best:.0f}), size {a:.3f} mas")

print("\n3. TWO ORBITS AT ONCE: our 248-day orbit plus a second one held at the published period and eccentricity")
D, w = o.design(o.p), o.w
best, widest = None, 0.0
for phase in np.arange(200) / 200:
    X, Y = ellipse(o.t, P2, E2, phase)
    DD = np.column_stack([D, X * o.c, X * o.s, Y * o.c, Y * o.s])
    q = np.linalg.lstsq(DD * w[:, None], o.y * w, rcond=None)[0]
    chi = float(np.sum(((o.y - DD @ q) * w) ** 2))
    widest = max(widest, size_and_tilt(*q[9:])[0])
    if best is None or chi < best[0]:
        cov = np.linalg.inv((DD * w[:, None]).T @ (DD * w[:, None]))[9:, 9:]
        best = (chi, q[9:], cov)
chi, ti, cov = best
rng = np.random.default_rng(356)
sizes = [size_and_tilt(*s)[0] for s in rng.multivariate_normal(ti, cov, 20000)]
print(f"second orbit: chi2 {chi:.0f} (lower by {o.best - chi:.1f} for 5 more numbers), size {size_and_tilt(*ti)[0]:.3f} mas, 99.7% of draws below {np.percentile(sizes, 99.7):.3f} mas")
print(f"   largest fitted second orbit at any of 200 starting points in its cycle: {widest:.3f} mas")
a_ab = MC_SHARE * A2_RSUN / 215.032
for name, plx in (("listed parallax", PLX), ("corrected parallax", PLX - BIAS)):
    print(f"   the published star would move the inner pair by {a_ab * plx:.2f} +/- {a_ab * plx * A2_ERR / A2_RSUN:.2f} mas ({name})")

print("\n4. WHAT THE 248-DAY ORBIT NEEDS, if the third body gives no light")
for name, plx in (("listed parallax", PLX), ("corrected parallax", PLX - BIAS)):
    f = (o.a / plx) ** 3 / (o.p[0] / 365.25) ** 2
    print(f"{name}: orbit of the inner pair {o.a / plx:.3f} au; third body " +
          ", ".join(f"{companion(f, m):.2f} Suns for a pair of {m}" for m in (1.6, 2.0, 2.4)))

print("\n5. COULD A BRIGHT 9.58-SUN STAR HIDE THE MOTION?")
a_rel = A2_RSUN / 215.032
for plx in (PLX, PLX - BIAS):
    share = MC_SHARE - 0.1 / (a_rel * plx)
    print(f"parallax {plx:.3f}: to move the light by under 0.1 mas it must give {100 * share:.0f}% or more of all the light; "
          f"the whole system has absolute G magnitude {13.936 + 5 * math.log10(plx / 100):.1f}")

print("\n6. THE NEIGHBOUR 6.2 arcsec away (Gaia DR4 1636535307469149056, same parallax and motion)")
n = Orbit(os.path.join(HERE, "neighbour_visits.csv"))
c0 = n.null()
c1, a1 = n.held(P2, E2)
print(f"{n.n} visits; chi2 {c0:.0f} with no orbit, {c1:.0f} with a {P2} d, e {E2} orbit (size {a1:.3f} mas); no extra error")
