#!/usr/bin/env python3
"""Orbit of V393 Carinae from Gaia DR4 positions, tested against its TESS pulse times.

Needs numpy; reads two small tables next to it. No network. A few seconds.
"""
import csv, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
# Gaia DR4 orbit table: period (d), eccentricity, closest approach (days from J2017.5), omega and tilt (deg), size and parallax (mas)
P_G, E_G, TP_G, OM_G, I_G, A_G, PLX = 1288.686, 0.53548, -359.194, 261.454, 147.026, 3.0733, 5.46655
AU_S, J2017 = 499.00478, 936.875          # light time for 1 au (s); J2017.5 as BJD - 2457000
JITTER = 0.017                            # mas, added to the errors

t, psi, plx, y, sig = np.loadtxt(os.path.join(HERE, "v393_car_transits.csv"), delimiter=",", skiprows=1).T
sig = np.hypot(sig, JITTER)
s, c = np.sin(psi), np.cos(psi)
base = np.column_stack([s, c, t / 365.25 * s, t / 365.25 * c, plx])


def ellipse(x, P, e, Tp):
    M = np.mod(2 * np.pi * (x - Tp) / P + np.pi, 2 * np.pi) - np.pi
    E = M + e * np.sin(M)
    for _ in range(30):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return np.cos(E) - e, math.sqrt(1 - e * e) * np.sin(E)


def fit(p):
    P, e, Tp = p
    if not (300 < P < 3500 and 0 <= e < 0.95):
        return 1e18, None
    X, Y = ellipse(t, P, e, Tp)
    D = np.column_stack([base, X * c, X * s, Y * c, Y * s]) / sig[:, None]
    th = np.linalg.lstsq(D, y / sig, rcond=None)[0]
    return float(((y / sig - D @ th) ** 2).sum()), th


def simplex(f, x0, step, it=600):
    S = [np.array(x0, float)] + [np.array(x0, float) + np.eye(len(x0))[k] * step[k] for k in range(len(x0))]
    V = [f(x) for x in S]
    for _ in range(it):
        o = np.argsort(V); S = [S[k] for k in o]; V = [V[k] for k in o]
        if V[-1] - V[0] < 1e-6:
            break
        m = np.mean(S[:-1], axis=0); r = 2 * m - S[-1]; fr = f(r)
        if fr < V[0]:
            x = 3 * m - 2 * S[-1]; fx = f(x)
            S[-1], V[-1] = (x, fx) if fx < fr else (r, fr)
        elif fr < V[-2]:
            S[-1], V[-1] = r, fr
        else:
            x = (m + S[-1]) / 2; fx = f(x)
            if fx < V[-1]:
                S[-1], V[-1] = x, fx
            else:
                S = [S[0]] + [(a + S[0]) / 2 for a in S[1:]]; V = [V[0]] + [f(a) for a in S[1:]]
    k = int(np.argmin(V)); return S[k], V[k]


def held(P, circular):
    """best fit with the period held at P"""
    if circular:
        return min(fit((P, 0, 0))[0], 1e18)
    return min(simplex(lambda q: fit((P, q[0], q[1]))[0], (e, k * P), (0.05, 40), 200)[1]
               for e in (0.2, 0.6) for k in (0, 0.25, 0.5, 0.75))


start = min((fit((P, e, k * P))[0], P, e, k * P) for P in np.geomspace(400, 3000, 40) for e in (0.1, 0.5) for k in np.arange(-0.5, 0.5, 0.125))[1:]
best, x2 = simplex(lambda p: fit(p)[0], start, (30, 0.05, 30))
A, B, F, G = fit(best)[1][5:]
u, v = (A * A + B * B + F * F + G * G) / 2, A * G - B * F
size = math.sqrt(u + math.sqrt(u * u - v * v))
print(f"1. POSITIONS, {len(t)} passes: period {best[0]:.1f} d, eccentricity {best[1]:.3f}, size {size:.3f} mas, "
      f"tilt {math.degrees(math.acos(v / size ** 2)):.1f} deg, chi2 {x2:.1f} for {len(t) - 12}")
for P in (1071.5, 724.7):
    print(f"   period held at {P} d: chi2 {held(P, True):.0f} (circle), {held(P, False):.0f} (any shape)")

rows = list(csv.DictReader(open(os.path.join(HERE, "v393_car_pulse_times.csv"), encoding="utf-8")))
T = np.array([float(r["bjd_minus_2457000"]) for r in rows]); O = np.array([float(r["delay_s"]) for r in rows])
old = np.array([r["source"].startswith("arXiv") for r in rows])


def delay(x):
    X, Y = ellipse(x - J2017, P_G, E_G, TP_G)
    return X * math.sin(math.radians(OM_G)) + Y * math.cos(math.radians(OM_G))


pred = A_G / PLX * AU_S * math.sin(math.radians(I_G))
D = np.column_stack([np.ones_like(T), T - 1900, delay(T)])
k_old = np.linalg.lstsq(D[old], O[old], rcond=None)[0]
k_all = np.linalg.lstsq(D, O, rcond=None)[0]
rms = lambda r: math.sqrt(np.mean(r ** 2))
print(f"2. PULSE TIMES: Gaia's orbit predicts a swing of {pred:.1f} s for a dark partner")
print(f"   {old.sum()} published times (2018-2021): swing {k_old[2]:.1f} s, scatter {rms(O[old] - D[old] @ k_old):.1f} s")
print(f"   the same fit carried forward to the {(~old).sum()} new times (2023-2025): off by {rms(O[~old] - D[~old] @ k_old):.1f} s")
print(f"   all {len(T)} times: swing {k_all[2]:.1f} s, scatter {rms(O - D @ k_all):.1f} s")
def size_error(rows, curved):
    """swing and its error, with the errors scaled to the scatter"""
    H = np.column_stack([D[rows]] + ([((T[rows] - 1900) / 1000) ** 2] if curved else [])); h = np.linalg.lstsq(H, O[rows], rcond=None)[0]
    r = O[rows] - H @ h; return h[2], math.sqrt(r @ r / (len(r) - H.shape[1]) * np.linalg.inv(H.T @ H)[2, 2]), rms(r)


for lab, rows in (("published times", old), ("all times", old | ~old)):
    for curved in (False, True):
        print("   %s, %s trend: swing %.1f +/- %.1f s, scatter %.1f s" % ((lab, "curved" if curved else "straight") + size_error(rows, curved)))


def timing_only(p, curved):
    P, e, Tp = p
    if not (400 < P < 2500 and 0 <= e < 0.9):
        return 1e18
    X, Y = ellipse(T - J2017, P, e, Tp); z = (T - 1900) / 1000
    H = np.column_stack([np.ones_like(T), z, X, Y] + ([z * z] if curved else [])); h = np.linalg.lstsq(H, O, rcond=None)[0]
    return float(np.sum((O - H @ h) ** 2))


for curved in (False, True):                # no Gaia input here
    f = lambda p: timing_only(p, curved)
    g = sorted((f((P, e, k * P)), P, e, k * P) for P in np.arange(600, 2000, 20.0) for e in (0.1, 0.3, 0.5, 0.65) for k in np.arange(0, 1, 0.1))[:8]
    q, v = min((simplex(f, x[1:], (15, 0.05, 25), 400) for x in g), key=lambda r: r[1])
    s2 = v / (len(T) - (8 if curved else 7)); near = lambda P: min(simplex(lambda u: f((P, u[0], u[1])), (q[1], q[2] * P / q[0]), (0.03, 15), 150)[1] for _ in (0,))
    ok = [P for P in np.arange(q[0] - 60, q[0] + 61, 2.0) if near(P) < v + 4 * s2]
    print(f"   pulse times alone ({'curved' if curved else 'straight'} trend): period {q[0]:.0f} d (2 sigma {min(ok):.0f} to {max(ok):.0f}), eccentricity {q[1]:.2f}, scatter {math.sqrt(v / len(T)):.1f} s; "
          + ", ".join(f"held at {P}: {math.sqrt(min(simplex(lambda u: f((P, u[0], u[1])), (e, k * P), (0.05, 40), 200)[1] for e in (0.1, 0.5) for k in (0, .25, .5, .75)) / len(T)):.0f} s" for P in (1071.5, 724.7)))
for P in (1071.5, 724.7):
    w = 2 * np.pi * T / P
    H = np.column_stack([np.ones_like(T), T - 1900, np.cos(w), np.sin(w)] + ([(T - 1900) ** 2] if P < 900 else []))
    h = np.linalg.lstsq(H[old], O[old], rcond=None)[0]; g = np.linalg.lstsq(H, O, rcond=None)[0]
    print(f"   circle of {P} d: scatter {rms(O[old] - H[old] @ h):.1f} s on the published times, off by {rms(O[~old] - H[~old] @ h):.0f} s on the new ones; "
          f"refitted to all {rms(O - H @ g):.1f} s")


def partner(f, m1):
    m = 1.0
    for _ in range(200):
        m = (f * (m1 + m) ** 2) ** (1 / 3)
    return m


yr = P_G / 365.25
print("3. PARTNER, dark:")
for m1 in (1.6, 1.91, 1.97, 2.0, 2.03, 2.2):
    print(f"   star {m1} Suns: {partner((A_G / PLX) ** 3 / yr ** 2, m1):.3f} (positions), "
          f"{partner((k_all[2] / AU_S / math.sin(math.radians(I_G))) ** 3 / yr ** 2, m1):.3f} (pulse times, Gaia tilt)")

print("4. TESTS")
rng = np.random.default_rng(1842)
n_old, x_old, y_old = old.sum(), T[old], O[old]
good = rms(y_old - D[old] @ k_old)


def light_time(P, e, Tp, om):
    X, Y = ellipse(x_old - J2017, P, e, Tp)
    return X * math.sin(om) + Y * math.cos(om)


for name, free_period in (("Gaia's period, any shape", False), ("any period from 300 to 3000 d", True)):
    hit = 0
    for _ in range(1000):
        P = math.exp(rng.uniform(math.log(300), math.log(3000))) if free_period else P_G
        H = np.column_stack([np.ones(n_old), x_old - 1900, light_time(P, rng.uniform(0, 0.8), rng.uniform(0, P), rng.uniform(0, 2 * math.pi))])
        h = np.linalg.lstsq(H, y_old, rcond=None)[0]
        hit += rms(y_old - H @ h) <= good and abs(h[2] / pred - 1) < 0.1
    print(f"   1,000 random orbits ({name}): {hit} fit the published times as well with a swing within 10% of the predicted one")

grid = np.arange(400, 1801, 4.0)


def solver(P, curved):
    w = 2 * np.pi * x_old / P; z = (x_old - 1900) / 1000
    H = np.column_stack([np.ones(n_old), z, np.cos(w), np.sin(w)] + ([z * z] if curved else []))
    return np.linalg.qr(H)[0]


for curved in (False, True):
    Qs = [solver(P, curved) for P in grid]; got = []
    for _ in range(300):
        v = D[old] @ k_old + (pred - k_old[2]) * D[old][:, 2] + rng.normal(0, 3.3, n_old)
        got.append(grid[int(np.argmax([np.sum((q.T @ v) ** 2) for q in Qs]))])
    print(f"   300 false sets of pulse times from Gaia's orbit, circular fit{' with a curved trend' if curved else ''}: period {np.median(got):.0f} d (middle two thirds {np.percentile(got, 16):.0f} to {np.percentile(got, 84):.0f})")

m = 20000                                  # light of the partner from the two orbit sizes
for lab, k, dk in (("straight trend", *size_error(old | ~old, False)[:2]), ("curved trend", *size_error(old | ~old, True)[:2])):
    inc = np.radians(rng.normal(I_G, 0.85, m)); swing = rng.normal(k, dk, m)
    size, par, m1 = rng.normal(A_G, 0.0303, m), rng.normal(PLX, 0.0104, m), rng.normal(1.97, 0.15, m)
    fm = (swing / AU_S / np.sin(inc)) ** 3 / yr ** 2; m2 = np.ones(m)
    for _ in range(60):
        m2 = (fm * (m1 + m2) ** 2) ** (1 / 3)
    r, q = size / par * AU_S * np.sin(inc) / swing, m2 / m1
    light = q * (1 - r) / (1 + q * r); light = light[light >= 0]; light = light / (1 + light)
    print(f"   light of the partner ({lab}): below {100 * np.percentile(light, 95):.1f}% (95 percent limit), if the light centre is on the pulsating star's side")
    b = q * (1 + r) / (1 - q * r); b = b / (1 + b)      # the light centre on the partner's side gives an orbit of the same size
    print(f"   or {100 * np.median(b):.0f}% ({100 * np.percentile(b, 2.5):.0f} to {100 * np.percentile(b, 97.5):.0f}), if it is on the partner's side")
