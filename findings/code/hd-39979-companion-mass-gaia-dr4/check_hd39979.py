#!/usr/bin/env python3
"""HD 39979: Gaia DR4 positions against the orbit from TESS pulse timing, and the companion's mass.

Needs numpy and scipy. Reads gaia_visits.csv next to it, writes tilt_scan.csv. No network. A few seconds.
Timing orbit: Dholakia et al. 2025, MNRAS 536, 2313 (arXiv:2410.19729), Table 2.
"""
import math, os
import numpy as np
from scipy.optimize import minimize, brentq

H = os.path.dirname(os.path.abspath(__file__))
t, q, pf, y, s0 = np.loadtxt(os.path.join(H, "gaia_visits.csv"), delimiter=",", skiprows=1).T
sn, cs = np.sin(q), np.cos(q); BASE = np.c_[sn, cs, t / 365.25 * sn, t / 365.25 * cs, pf]
P0, E0, SE, A1, SA1, FM = 399.6, 0.42, 0.02, 98.0, 1.0, 0.0064


def kep(P, e, f):
    M = 2 * np.pi * (t / P - f); M = (M + np.pi) % (2 * np.pi) - np.pi; E = M + e * np.sin(M)
    for _ in range(20): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return np.cos(E) - e, math.sqrt(1 - e * e) * np.sin(E)


def lsq(D, s):
    th = np.linalg.lstsq(D / s[:, None], y / s, rcond=None)[0]; r = (y - D @ th) / s
    return float(r @ r), th


def orb(P, e, f):
    X, Y = kep(P, e, f); return np.c_[X * cs, X * sn, Y * cs, Y * sn]


def fit(s, P=None, e=None, B=BASE):
    """best orbit; P and e held if given, everything else free"""
    def c(v):
        p = P or v[0] * 400; ee = e if e is not None else v[1]
        return lsq(np.c_[B, orb(p, ee, v[2])], s)[0] if 0 <= ee < .95 and 300 < p < 1500 else 1e9
    st = sorted(([1, ee, f] for ee in (.2, .4, .55) for f in np.arange(0, 1, .05)), key=c)[:3]
    r = min((minimize(c, x, method="Nelder-Mead", options=dict(maxiter=900, xatol=1e-6, fatol=1e-5)) for x in st), key=lambda r: r.fun)
    p, ee, f = P or r.x[0] * 400, e if e is not None else r.x[1], r.x[2]
    return r.fun, p, ee, f, lsq(np.c_[B, orb(p, ee, f)], s)[1]


def size_tilt(th):
    A, B, F, G = th[-4:]; u = (A * A + B * B + F * F + G * G) / 2; v = A * G - B * F
    a = math.sqrt(u + math.sqrt(max(u * u - v * v, 0))); return a, math.degrees(math.acos(v / a ** 2))


c0 = fit(s0); dof = len(t) - 12
null0 = lsq(BASE, s0)[0]
r = c0[4]; res = y - np.c_[BASE, orb(*c0[1:4])] @ r
add = math.sqrt(brentq(lambda j2: float((res ** 2 / (s0 ** 2 + j2)).sum()) - dof, 0, 4)) if c0[0] > dof else 0.
s = np.hypot(s0, add); b = fit(s); a0, i0 = size_tilt(b[4]); plx = b[4][4]
print(f"1. {len(t)} visits over {t[-1]-t[0]:.0f} d. Listed errors: no orbit {null0:.0f}, orbit {c0[0]:.1f} ({dof} dof). Added {add:.3f} mas: no orbit {lsq(BASE,s)[0]:.0f}, orbit {b[0]:.1f}")
print(f"   free orbit: P {b[1]:.1f} d, e {b[2]:.3f}, light-centre orbit {a0:.3f} mas, tilt {i0:.1f} deg, parallax {plx:.3f} mas")


def rng3(f, x0, step, lim):
    lo = hi = x0
    while abs(lo - x0) < lim and f(lo) - b[0] < 9: lo -= step
    while abs(hi - x0) < lim and f(hi) - b[0] < 9: hi += step
    return lo, hi


print("   3-sigma period %.1f to %.1f d" % rng3(lambda p: fit(s, P=p)[0], b[1], .5, 20))
print("   3-sigma eccentricity %.3f to %.3f" % rng3(lambda e: fit(s, e=e)[0], b[2], .01, .3))
h = fit(s, P=P0, e=E0); g = fit(s, e=E0 + 3 * SE)
print(f"2. PUBLISHED P and e held: chi-square rises by {h[0]-b[0]:.1f}, tilt {size_tilt(h[4])[1]:.1f}, size {size_tilt(h[4])[0]:.3f}; e = 0.48 (published + 3 sigma) with free period: rises by {g[0]-b[0]:.1f}")

# tilt profile
def held(v, ci, sg, full=False):
    P, e, f, O, w = v[0] * 400, v[1], v[2], v[3], v[4]
    if not 0 <= e < .95: return 1e9
    X, Y = kep(P, e, f); cO, sO, cw, sw = math.cos(O), math.sin(O), math.cos(w), math.sin(w)
    A, B, F, G = cw * cO - sw * sO * ci, cw * sO + sw * cO * ci, -sw * cO - cw * sO * ci, -sw * sO + cw * cO * ci
    k = lsq(np.c_[BASE, (A * X + F * Y) * cs + (B * X + G * Y) * sn], sg); return k if full else k[0]


A, B, F, G = b[4][-4:]; w1, w2 = math.atan2(B - F, A + G), math.atan2(-(B + F), A - G)
x0 = [b[1] / 400, b[2], b[3], (w1 - w2) / 2, (w1 + w2) / 2]; rows = []
for d in (1, -1):
    x = x0
    for k in range(0 if d > 0 else 1, 12):
        i = i0 + d * k * .75; m = minimize(held, x, args=(math.cos(math.radians(i)), s), method="Nelder-Mead", options=dict(maxiter=700, xatol=1e-5, fatol=1e-4)); x = m.x
        rows.append((i, m.fun - b[0], abs(held(x, math.cos(math.radians(i)), s, True)[1][5]), x[1]))
rows.sort(); R = np.array(rows)
np.savetxt(os.path.join(H, "tilt_scan.csv"), R, delimiter=",", header="tilt_deg,chi_square_rise,light_centre_orbit_mas,eccentricity", comments="", fmt="%.4f")
lo = np.interp(-9, -R[R[:, 0] <= i0 + .01][:, 1], R[R[:, 0] <= i0 + .01][:, 0]); up = np.interp(9, R[R[:, 0] >= i0 - .01][:, 1], R[R[:, 0] >= i0 - .01][:, 0])
print(f"3. TILT {i0:.1f} deg, 3-sigma {lo:.1f} to {up:.1f}")

# masses: timing size, tilt
def m2(m1, i, f=FM): si = math.sin(math.radians(i)); return brentq(lambda m: (m * si) ** 3 / (m1 + m) ** 2 - f, .001, 5)


f1 = (A1 / 499.00478) ** 3 / (P0 / 365.25) ** 2
print(f"4. COMPANION (mass function from 98 s and 399.6 d: {f1:.5f}):", "; ".join(f"star {m} Msun: {m2(m,i0,f1):.3f} ({m2(m,max(lo,90),f1):.3f} to {m2(m,up,f1):.3f}), edge-on minimum {m2(m,90,f1):.3f}" for m in (1.58, 1.79, 2.19)))
for lab, p in (("parallax from this fit", plx), ("parallax + 0.05", plx + .05)):
    a1 = A1 / 499.00478 / math.sin(math.radians(i0)) * p; m = m2(1.79, i0, f1); B_ = m / (1.79 + m)
    print(f"5. LIGHT CENTRE, {lab} {p:.3f}: measured {a0:.3f} mas, star's own orbit {a1:.3f} mas, ratio {a0/a1:.3f}; companion light share {B_*(1-a0/a1):+.3f}")
for n, C in (("terms that follow the scan angle", np.c_[BASE, np.sin(2 * q), np.cos(2 * q), np.sin(4 * q), np.cos(4 * q)]), ("steady change of the motion", np.c_[BASE, t ** 2 / 1e6 * sn, t ** 2 / 1e6 * cs])):
    z = fit(s, B=C); a, i = size_tilt(z[4]); print(f"6. NEIGHBOUR TEST, {n} added: chi-square {z[0]:.1f}, P {z[1]:.1f}, e {z[2]:.3f}, size {a:.3f}, tilt {i:.1f}")
g = np.random.default_rng(1); T = []
D = np.c_[BASE, orb(*b[1:4])]; keep = y.copy(); mod = D @ b[4]
for _ in range(60):
    y = mod + g.normal(0, s); z = minimize(lambda v: lsq(np.c_[BASE, orb(v[0] * 400, v[1], v[2])], s)[0] if 0 <= v[1] < .95 else 1e9, [b[1] / 400, b[2], b[3]], method="Nelder-Mead"); a, i = size_tilt(lsq(np.c_[BASE, orb(z.x[0] * 400, z.x[1], z.x[2])], s)[1]); T.append((z.x[0] * 400, z.x[1], a, i))
y = keep; T = np.array(T); print("7. 60 NOISY COPIES, scatter: P %.2f d, e %.3f, size %.3f mas, tilt %.2f deg" % tuple(T.std(0)))
