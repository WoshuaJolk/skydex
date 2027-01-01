#!/usr/bin/env python3
"""How far does the poor fit of the wide orbit matter? M37 triple, Gaia DR4 3451181560082149376.

Needs numpy; reads wide_orbit_transits.csv next to it. Repeats the 3-sigma upper limit on the wide tilt
with different treatments of the errors, then fits false orbits of known tilt and gives rough masses. About a minute.
"""
import csv, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CLOSE = 85.19                      # 3-sigma lower limit on the close tilt, from check_close_tilt.py
T, PSI, PLX, Y, SIG = np.array([[float(x) for x in r] for r in list(csv.reader(
    open(os.path.join(HERE, "wide_orbit_transits.csv"), encoding="utf-8")))[1:]]).T
T = T - T.mean()


def simplex(f, x0, step, maxiter=1200, ftol=1e-4):
    n = len(x0); S = np.array([x0] + [[x0[j] + step[j] * (i == j) for j in range(n)] for i in range(n)], float)
    v = np.array([f(x) for x in S])
    for _ in range(maxiter):
        o = np.argsort(v); S, v = S[o], v[o]
        if v[-1] - v[0] < ftol:
            break
        c = S[:-1].mean(0); r = 2 * c - S[-1]; fr = f(r)
        if fr < v[0]:
            e = 3 * c - 2 * S[-1]; fe = f(e); S[-1], v[-1] = (e, fe) if fe < fr else (r, fr)
        elif fr < v[-2]:
            S[-1], v[-1] = r, fr
        else:
            k = (c + S[-1]) / 2; fk = f(k)
            if fk < v[-1]:
                S[-1], v[-1] = k, fk
            else:
                S[1:] = (S[1:] + S[0]) / 2; v[1:] = [f(x) for x in S[1:]]
    i = int(np.argmin(v)); return S[i], float(v[i])


def ellipse(t, P, e, Tp):
    M = np.mod(2 * np.pi * (t - Tp) / P, 2 * np.pi); E = M + e * np.sin(M)
    for _ in range(12):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return np.cos(E) - e, math.sqrt(1 - e * e) * np.sin(E)


def thiele(a, i, w, O):
    i, w, O = np.radians((i, w, O)); c, s = math.cos, math.sin
    return (a * (c(w) * c(O) - s(w) * s(O) * c(i)), a * (c(w) * s(O) + s(w) * c(O) * c(i)),
            a * (-s(w) * c(O) - c(w) * s(O) * c(i)), a * (-s(w) * s(O) + c(w) * c(O) * c(i)))


def elements(A, B, F, G):
    u, v = (A * A + B * B + F * F + G * G) / 2, A * G - B * F
    a = math.sqrt(u + math.sqrt(max(u * u - v * v, 0)))
    p, m = math.atan2(B - F, A + G), math.atan2(-B - F, A - G)
    return a, math.degrees(math.acos(max(-1, min(1, v / a ** 2)))), math.degrees((p + m) / 2), math.degrees((p - m) / 2)


class Orbit:
    def __init__(self, k, y, sig):
        self.t, self.s, self.c, self.y, self.w = T[k], np.sin(PSI[k]), np.cos(PSI[k]), y[k], 1 / sig[k]
        yr = self.t / 365.25
        self.five = np.column_stack([self.s, self.c, yr * self.s, yr * self.c, PLX[k]])

    def solve(self, D, z):
        q = np.linalg.lstsq(D * self.w[:, None], z * self.w, rcond=None)[0]
        return q, (z - D @ q) * self.w

    def full(self, p):
        X, Y_ = ellipse(self.t, *p)
        return self.solve(np.column_stack([self.five, X * self.c, X * self.s, Y_ * self.c, Y_ * self.s]), self.y)

    def chi2(self, p):
        return float((self.full(p)[1] ** 2).sum()) if 300 < p[0] < 3000 and 0 <= p[1] < 0.9 else 1e18

    def fit(self, starts):
        p, v = min((simplex(self.chi2, s, (40, 0.05, 40)) for s in starts), key=lambda r: r[1])
        q, r = self.full(p); return p, v, elements(*q[5:]), r

    def held(self, tilt, x):
        def f(p):
            if not (300 < p[0] < 3000 and 0 <= p[1] < 0.9 and p[3] > 0):
                return 1e18
            X, Y_ = ellipse(self.t, *p[:3]); A, B, F, G = thiele(p[3], tilt, p[4], p[5])
            return float((self.solve(self.five, self.y - (A * X + F * Y_) * self.c - (B * X + G * Y_) * self.s)[1] ** 2).sum())
        st = (10, 0.02, 10, 0.02, 5, 5)
        return simplex(f, simplex(f, x, st)[0], st)


START = [(1139, 0.33, x * 1139) for x in (-0.25, 0, 0.25, 0.5)]


def limit(name, k, sig, scaled):
    o = Orbit(k, Y, sig); p, v, el, r = o.fit(START); dof = k.sum() - 12
    scale = max(1, v / dof) if scaled else 1.0
    x, last, lim = (*p, el[0], el[2], el[3]), (el[1], 0.0), None
    for tilt in np.arange(math.ceil(el[1]) + 1, 75, 1.0):
        x, c = o.held(tilt, x); rise = (c - v) / scale
        if rise > 9:
            lim = last[0] + (9 - last[1]) * (tilt - last[0]) / (rise - last[1]); break
        last = (tilt, rise)
    print(f"{name}: {k.sum()} passes, chi2 {v:.0f} for {dof}, period {p[0]:.0f} d, tilt {el[1]:.0f}, at most {lim:.1f} deg; orbits differ by at least {CLOSE - lim:.1f} deg")
    return p, el, r, v / dof


print("1. UPPER LIMIT ON THE WIDE TILT")
every = np.ones(len(T), bool)
p, el, r, red = limit("all passes, errors scaled", every, SIG, True)
print("   largest misfits: " + ", ".join(f"{x:.1f}" for x in np.sort(abs(r))[::-1][:4]) + " times the error")
for n in (3, 10):                       # take out the worst pass, fit again, repeat
    k = every.copy()
    for _ in range(n):
        res = Orbit(k, Y, SIG).fit([p])[3]; k[np.flatnonzero(k)[int(np.argmax(abs(res)))]] = False
    limit(f"without the {n} worst, errors scaled", k, SIG, True)
lo, hi = 0.0, 0.3
for _ in range(25):                     # extra error that brings chi2 to its expected value
    mid = (lo + hi) / 2; lo, hi = (mid, hi) if Orbit(every, Y, np.hypot(SIG, mid)).fit([p])[1] > len(T) - 12 else (lo, mid)
limit(f"all passes, {mid:.3f} mas added to each error", every, np.hypot(SIG, mid), False)

print("\n2. FALSE ORBITS OF KNOWN TILT")
rng = np.random.default_rng(37)
big = SIG * math.sqrt(red)
for true in (20, 50, 80):
    got = []
    for _ in range(200):
        P, e, Tp, w, O = p[0], p[1], rng.uniform(-p[0] / 2, p[0] / 2), rng.uniform(0, 360), rng.uniform(0, 360)
        X, Y_ = ellipse(T, P, e, Tp); A, B, F, G = thiele(el[0], true, w, O)
        y = (A * X + F * Y_) * np.cos(PSI) + (B * X + G * Y_) * np.sin(PSI) + rng.normal(0, big)
        got.append(Orbit(every, y, big).fit([(P, e, Tp), (P, 0.1, Tp + 100), (P, 0.5, Tp - 100)])[2][1])
    print(f"true tilt {true}: 200 orbits, recovered tilt {np.median(got):.0f} (middle two thirds {np.percentile(got, 16):.0f} to {np.percentile(got, 84):.0f}), "
          f"{sum(g < 40 for g in got)} below 40 deg, {sum(g <= el[1] for g in got)} at or below the real {el[1]:.1f}")

print("\n3. ROUGH MASSES (Suns)")


def other(f, m1):                       # m2 with m2^3 / (m1 + m2)^2 = f
    m = 1.0
    for _ in range(200):
        m = (f * (m1 + m) ** 2) ** (1 / 3)
    return m


for m1, K in ((1.65, 57), (1.8, 65), (1.95, 75)):       # assumed bright star; speed swing, km/s
    m2 = other(1.0361e-7 * K ** 3 * 2.3980048, m1)
    print(f"bright star {m1}, swing {K} km/s: close companion {m2:.2f}; third star, if dark, "
          f"{other((el[0] / 0.647) ** 3 / (p[0] / 365.25) ** 2, m1 + m2):.2f} (Gaia DR4 parallax 0.647 mas)")
