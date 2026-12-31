#!/usr/bin/env python3
"""HD 31487 (Gaia DR4 260022272200061824): tilt of the orbit and mass of the unseen partner.

Needs numpy; no network. Reads gaia_transits.csv (one mean position per Gaia DR4 visit).
Under a minute.
"""
import csv, math, os
import numpy as np

EXTRA, LO, HI = 0.0, 400, 2500       # extra error (mas), period limits (days)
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


OLD = 32.1                       # tilt in Escorza & De Rosa 2023
K, eK = 7.1615, 0.054            # half-swing of the star's speed, km/s (Gaia DR4 orbit row)

print("1. ORBIT FROM GAIA POSITIONS")
p, v = fit([(P, 0.05, x * P) for P in (700, 900, 1050, 1200, 1500) for x in (0, 0.25, 0.5, 0.75)])
D = design(p); th = solve(D, y, 1 / sig)[0]; a, tilt, w, O = elements(*th[5:]); dof = len(t) - 12
print(f"{len(t)} visits; no orbit chi2 {solve(FIVE, y, 1 / sig)[1]:.0f}; orbit chi2 {v:.1f} for {dof}")
print(f"period {p[0]:.1f} d, e {p[1]:.3f}, size {a:.3f} mas, tilt {tilt:.2f}, parallax {th[4]:.3f} mas")
scale = max(1.0, v / dof)

print("\n2. TILT HELD FIXED")
for T in (92.5, 93.5, 96, 97, 80, 100):
    print(f"   {T:6.1f} deg: chi2 rises by {(held(T, (*p, a, w, O))[1] - v) / scale:.1f}")
for T in (OLD, 180 - OLD):
    r = min((held(T, (*p, a * 1.2, w0, o)) for w0 in (0, 90, 180, 270) for o in (O, O + 60, O + 120)), key=lambda q: q[1])
    print(f"   {T:6.1f} deg: chi2 rises by {(r[1] - v) / scale:.0f} (size {r[0][3]:.2f} mas)")

print("\n3. SIZE CHECK FROM THE SPEEDS")
asini = 9.192e-5 * K * p[0] * math.sqrt(1 - p[1] ** 2)
for T in (tilt, OLD):
    print(f"   tilt {T:5.1f}: the speeds need {asini / math.sin(math.radians(T)) * th[4]:.2f} mas; Gaia measures {a:.2f}")

ground = (0.038 * (1066 / 365.25) ** 2) ** (1 / 3)      # Jorissen et al. 2019: mass function 0.038 Suns, 1066 d
print("   ground-based speeds (Jorissen et al. 2019) need " + ", ".join(f"{ground / math.sin(math.radians(T)) * th[4]:.2f} mas at {T:.1f} deg" for T in (tilt, OLD)))

print("\n4. PARTNER MASS")
f = 1.0361e-7 * K ** 3 * p[0] * (1 - p[1] ** 2) ** 1.5
g = np.linspace(0.1, 6, 60001)
def partner(m, T):
    return float(np.interp(f, (g * math.sin(math.radians(T))) ** 3 / (g + m) ** 2, g))
print(f"mass function {f:.4f} Suns")
for m in (1.5, 2.0, 2.5, 3.0, 3.4):
    print(f"   star {m} Suns: partner {partner(m, tilt):.2f} (this tilt), {partner(m, OLD):.2f} (tilt {OLD})")
mm = np.linspace(2, 10, 801); print(f"   partner reaches 1.4 Suns only if the star is {np.interp(1.4, [partner(m, tilt) for m in mm], mm):.1f} Suns")

print("\n5. THE MOTION CHANGE USED BY THE EARLIER WORK")
k = t < 2457901.5 - 2457936.875    # visits inside the EDR3 window (to 2017-05-28)
q = solve(FIVE[k], y[k], 1 / sig[k])[0]
m = solve(FIVE[k], (D @ th)[k], 1 / sig[k])[0]
print(f"{k.sum()} visits; motion (RA, Dec) in mas/yr")
print(f"   straight-line fit to these visits : {q[2]:.2f}, {q[3]:.2f}")
print(f"   the same fit to the orbit above   : {m[2]:.2f}, {m[3]:.2f}")
print(f"   published Gaia EDR3               : -4.09, -0.06")
print(f"   long-term motion from this orbit  : {th[2]:.2f}, {th[3]:.2f}")
print(f"   published Hipparcos-Gaia average  : -5.71, -3.80")
