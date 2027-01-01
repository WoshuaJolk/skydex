#!/usr/bin/env python3
"""Theia 1040 triple, Gaia DR4 278293986493660672: the eclipses and the tilt of the wide orbit.

Needs numpy; no network. Reads gaia_transits.csv (one mean position per Gaia DR4 visit) and
ztf_points.csv (ZTF brightness, median of each filter removed). Under a minute.
"""
import csv, math, os
import numpy as np

EXTRA, LO, HI = 0.0, 100, 1500       # extra error (mas), period limits (days)
HERE = os.path.dirname(os.path.abspath(__file__))


def simplex(f, x0, step, maxiter=1500, ftol=1e-4):
    n = len(x0)
    S = np.array([x0] + [[x0[j] + (step[j] if j == i else 0) for j in range(n)] for i in range(n)], float)
    v = np.array([f(x) for x in S])
    for _ in range(maxiter):
        o = np.argsort(v); S, v = S[o], v[o]
        if v[-1] - v[0] < ftol:
            break
        c = S[:-1].mean(0); r = 2 * c - S[-1]; fr = f(r)
        if fr < v[0]:
            e = 3 * c - 2 * S[-1]; fe = f(e)
            S[-1], v[-1] = (e, fe) if fe < fr else (r, fr)
        elif fr < v[-2]:
            S[-1], v[-1] = r, fr
        else:
            k = 0.5 * (c + S[-1]); fk = f(k)
            if fk < v[-1]:
                S[-1], v[-1] = k, fk
            else:
                S[1:] = 0.5 * (S[1:] + S[0]); v[1:] = [f(x) for x in S[1:]]
    i = int(np.argmin(v))
    return S[i], float(v[i])


def ellipse(t, P, e, Tp):
    M = np.mod(2 * np.pi * (t - Tp) / P, 2 * np.pi)
    E = M + e * np.sin(M)
    for _ in range(30):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return np.cos(E) - e, math.sqrt(1 - e * e) * np.sin(E)


def elements(A, B, F, G):
    """Thiele-Innes constants -> size, tilt, w, node (degrees)."""
    u, v = 0.5 * (A * A + B * B + F * F + G * G), A * G - B * F
    a = math.sqrt(u + math.sqrt(max(u * u - v * v, 0)))
    p, m = math.atan2(B - F, A + G), math.atan2(-B - F, A - G)
    return a, math.degrees(math.acos(max(-1, min(1, v / a ** 2)))), math.degrees(0.5 * (p + m)), math.degrees(0.5 * (p - m))


def thiele(a, i, w, O):
    i, w, O = (math.radians(x) for x in (i, w, O))
    c, s = math.cos, math.sin
    return (a * (c(w) * c(O) - s(w) * s(O) * c(i)), a * (c(w) * s(O) + s(w) * c(O) * c(i)),
            a * (-s(w) * c(O) - c(w) * s(O) * c(i)), a * (-s(w) * s(O) + c(w) * c(O) * c(i)))


# t: days from J2017.5; psi: scan angle; plx: parallax factor; y, sig: along-scan position and error, mas
t, psi, plx, y, sig = np.loadtxt(os.path.join(HERE, "gaia_transits.csv"), delimiter=",", skiprows=1).T
sig = np.hypot(sig, EXTRA)
s, c = np.sin(psi), np.cos(psi)
FIVE = np.column_stack([s, c, s * t / 365.25, c * t / 365.25, plx])   # position, motion, parallax


def solve(D, z, w):
    q = np.linalg.lstsq(D * w[:, None], z * w, rcond=None)[0]
    return q, float(np.sum(((z - D @ q) * w) ** 2))


def design(p):
    X, Y = ellipse(t, *p)
    return np.column_stack([FIVE, X * c, X * s, Y * c, Y * s])


def free(p):
    if not (LO < p[0] < HI and 0 <= p[1] < 0.9):
        return 1e18
    return solve(design(p), y, 1 / sig)[1]


def fit(starts):
    best = min((simplex(free, p, (0.02 * p[0], 0.05, 0.05 * p[0])) for p in starts), key=lambda r: r[1])
    return simplex(free, best[0], (0.005 * best[0][0], 0.02, 0.02 * best[0][0]))


def held(tilt, start):
    """Best orbit with the tilt held; start = P, e, Tp, a, w, node."""
    def f(p):
        if not (LO < p[0] < HI and 0 <= p[1] < 0.9 and p[3] > 0):
            return 1e18
        X, Y = ellipse(t, *p[:3]); A, B, F, G = thiele(p[3], tilt, p[4], p[5])
        return solve(FIVE, y - (A * X + F * Y) * c - (B * X + G * Y) * s, 1 / sig)[1]
    st = (0.01 * start[0], 0.03, 0.03 * start[0], 0.1 * start[3], 10, 10)
    q, v = simplex(f, start, st)
    return simplex(f, q, st)


print("1. ECLIPSES (ZTF)")
hjd, dm = np.loadtxt(os.path.join(HERE, "ztf_points.csv"), delimiter=",", skiprows=1).T
def box(P, nb=36):
    b = (np.mod(hjd / P, 1) * nb).astype(int) % nb
    n = np.bincount(b, minlength=nb); m = np.bincount(b, dm, nb) / np.maximum(n, 1)
    m2 = 0.5 * (m + np.roll(m, -1))
    return m2.max() - np.median(m)
fr = np.arange(0.40, 0.80, 1.2e-5)
P1 = 1 / fr[int(np.argmax([box(1 / f) for f in fr]))]
loc = np.linspace(P1 - 3e-4, P1 + 3e-4, 121)
def dip(p):                       # flat-bottomed box 0.05 cycle wide, epoch p[1]
    d = np.abs(np.mod((hjd - p[1]) / p[0] + 0.5, 1) - 0.5)
    k = d < 0.028; h = np.clip(1 - d[k] / 0.028, 0, 1)
    return -float(np.sum(h * dm[k]) / max(np.sum(h ** 2), 1) ** 0.5) if k.sum() > 9 else 0.0
T0 = hjd[0]
best = min(((dip((P, T0 + x * P)), P, T0 + x * P) for P in loc for x in np.arange(0, 1, 0.01)))
q, _ = simplex(dip, best[1:], (2e-5, 0.01), ftol=1e-7)
P1, T1 = q
d = np.abs(np.mod((hjd - T1) / P1 + 0.5, 1) - 0.5)
out = (d > 0.05) & (d < 0.45)
base, sd = np.median(dm[out]), 1.4826 * np.median(np.abs(dm[out] - np.median(dm[out])))
cyc = np.round((hjd - T1) / P1).astype(int)
k = d < 0.008
print(f"{len(hjd)} points; period {P1:.5f} d; dip at centre {np.median(dm[k]) - base:.3f} mag ({k.sum()} points, scatter {sd:.3f})")
print("alternate dips (2 x period): %.3f and %.3f mag" % tuple(np.median(dm[k & (cyc % 2 == j)]) - base for j in (0, 1)))
k = d > 0.485
print(f"half a cycle later: {dm[k].mean() - base:.4f} +- {dm[k].std() / k.sum() ** 0.5:.4f} mag")

print("\n2. WIDE ORBIT (Gaia)")
none = solve(FIVE, y, 1 / sig)[1]
p, v = fit([(P, e, x * P) for P in np.geomspace(150, 1100, 28) for e in (0.2,) for x in (0, 0.33, 0.67)])
th = solve(design(p), y, 1 / sig)[0]; a, tilt, w, O = elements(*th[5:])
dof = len(t) - 12
print(f"{len(t)} visits; no orbit chi2 {none:.0f}; orbit chi2 {v:.1f} for {dof}")
print(f"period {p[0]:.1f} d, e {p[1]:.2f}, size {a:.3f} mas, tilt {tilt:.1f}, parallax {th[4]:.3f} mas")

print("\n3. HOW CLOSE TO EDGE-ON CAN THE WIDE ORBIT BE?")
cur, lim, last = (*p, a, w, O), None, (tilt, 0.0)
scale = max(1.0, v / dof)
for T in (150, 145, 140, 138, 136, 134, 132, 130, 125, 120):
    cur, x = held(T, cur); dx = (x - v) / scale
    print(f"   tilt {T}: chi2 rises by {dx:.1f}")
    if lim is None and dx > 9:
        lim = last[0] + (9 - last[1]) * (T - last[0]) / (dx - last[1])
    last = (T, dx)
off = lim - 90
print(f"3-sigma limit: tilt {lim:.1f}, so at least {off:.1f} deg from edge-on")

print("\n3b. THE SAME LIMIT WITH ONE VISIT LEFT OUT")
ALL = (t, psi, plx, y, sig, s, c, FIVE); limits = []
for j in range(len(ALL[0])):
    t, psi, plx, y, sig, s, c, FIVE = (np.delete(v_, j, 0) for v_ in ALL)
    pj, vj = simplex(free, p, (4, 0.03, 10)); e5 = elements(*solve(design(pj), y, 1 / sig)[0][5:])
    cur, last, got = (*pj, e5[0], e5[2], e5[3]), (e5[1], 0.0), None
    for T in (145, 140, 138, 136, 134, 132, 130, 127, 124):
        cur, x = held(T, cur); dx = (x - vj) / max(1.0, vj / (len(t) - 12))
        if dx > 9:
            got = last[0] + (9 - last[1]) * (T - last[0]) / (dx - last[1]); break
        last = (T, dx)
    limits.append(got)
t, psi, plx, y, sig, s, c, FIVE = ALL
j = int(np.argmin(limits)); off1 = limits[j] - 90
print(f"{len(limits)} fits: limit from {min(limits):.1f} to {max(limits):.1f} deg; the lowest is without visit {j + 1}, "
      f"and the orbits then differ by at least {off1 - math.degrees(math.asin(3.4 / ((3.0 * (P1 / 365.25) ** 2) ** (1 / 3) * 215.03))):.1f} deg (stars of 3.0 Suns and 3.4 radii together)")

print("\n4. HOW FAR FROM EDGE-ON CAN AN ECLIPSING PAIR BE?")
for m, r in ((2.0, 2.4), (2.6, 3.0), (3.0, 3.4)):
    sep = (m * (P1 / 365.25) ** 2) ** (1 / 3) * 215.03
    x = math.degrees(math.asin(r / sep))
    print(f"   masses {m} Suns, radii {r} Suns together: separation {sep:.2f} radii, eclipses out to {x:.1f} deg; orbits differ by at least {off - x:.1f}")

print("\n5. THIRD STAR, IF IT GIVES NO LIGHT")
for m in (1.5, 2.0, 2.5):
    g = np.linspace(0.05, 2, 4000)
    k = ((m + g) * (p[0] / 365.25) ** 2) ** (1 / 3) * g / (m + g)
    print(f"   pair {m} Suns: {np.interp(a / th[4], k, g):.2f} Suns")

print("\n6. CAN NOISE LOOK LIKE THIS ORBIT?")
rng = np.random.default_rng(1040)
W = 1 / sig; q5 = np.linalg.lstsq(FIVE * W[:, None], y * W, rcond=None)[0]; still = FIVE @ q5
Q5 = np.linalg.qr(FIVE * W[:, None])[0]
cells = []
for P in np.geomspace(150, 1100, 60):
    for e in (0, 0.3, 0.6):
        for x in np.arange(0, 1, 0.125):
            X, Y = ellipse(t, P, e, x * P)
            Z = np.column_stack([X * c, X * s, Y * c, Y * s]) * W[:, None]; Z = Z - Q5 @ (Q5.T @ Z)
            cells.append((P, e, x * P, np.linalg.qr(Z)[0]))
gain = []
for _ in range(100):
    y = still + rng.normal(0, sig); r = y * W; r = r - Q5 @ (Q5.T @ r)
    k = int(np.argmax([np.sum((q[3].T @ r) ** 2) for q in cells]))
    gain.append(float(r @ r) - simplex(free, cells[k][:3], (0.02 * cells[k][0], 0.05, 0.05 * cells[k][0]))[1])
print(f"100 sets of false positions without an orbit: largest gain in chi2 {max(gain):.0f}; the real gain is {none - v:.0f}")
