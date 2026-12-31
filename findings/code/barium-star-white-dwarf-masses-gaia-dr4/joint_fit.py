#!/usr/bin/env python3
"""Barium stars HD 91208, HD 49641 and HD 200063: Gaia DR4 visits fitted together with the published speed orbit.

The period, eccentricity, time and angle of periastron and the orbit size from the speeds enter
with their published errors. The tilt, the direction of the orbit, the position, the motion and the
parallax are free. The size on the sky then follows from the tilt, so a wrong tilt cannot be
hidden by a wrong size. Light from the companion is ignored.
Needs numpy; no network; under a minute per star.
"""
import math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
JD0 = 2455197.5
AU = lambda f, P: (f * (P / 365.25) ** 2) ** (1 / 3)          # mass function (Suns), period (d) -> a1 sin i (au)
KAU = lambda K, P, e: 9.192e-5 * K * P * math.sqrt(1 - e * e)  # half-swing (km/s) -> a1 sin i (au)

# periods, shapes and angles: arXiv:2301.04232, Table 2; mass functions: Jorissen et al. 2019 (A&A 626, A127)
# file, period, eccentricity, periastron (JD), angle (deg), a1 sin i (au) and its error, parallax and Gaia's
# suggested correction (mas), mass of the bright star (Suns), other tilts to test (deg)
STARS = {
    "HD 91208": ("hd_91208_visits.csv", (1770, 3), (0.178, 0.018), (2456240, 55), (83, 10), (AU(0.022, 1770), 0.0064), 3.85108, -0.05755, 2.3, (133.6, 46.4)),
    "HD 49641": ("hd_49641_visits.csv", (1793, 21), (0.06, 0.06), (2456298, 352), (207, 63), (AU(0.003, 1793), 0.025), 2.04218, -0.06442, 2.7, (159.5, 20.5)),
    "HD 200063": ("hd_200063_visits.csv", (1743, 8), (0.07, 0.04), (2456510, 120), (228, 27), (AU(0.058, 1743), 0.0033), 2.19128, -0.04648, 2.0, (115.0, 65.0)),
}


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
    M = np.mod(2 * np.pi * (t - Tp) / P, 2 * np.pi); E = M + e * np.sin(M)
    for _ in range(30):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return np.cos(E) - e, math.sqrt(1 - e * e) * np.sin(E)


def size_tilt(A, B, F, G):
    """Thiele-Innes constants -> size of the orbit, tilt in degrees."""
    u, v = 0.5 * (A * A + B * B + F * F + G * G), A * G - B * F
    a = math.sqrt(u + math.sqrt(max(u * u - v * v, 0)))
    return a, math.degrees(math.acos(max(-1, min(1, v / a ** 2))))


def thiele(a, i, w, O):
    i, w, O = (math.radians(x) for x in (i, w, O)); c, s = math.cos, math.sin
    return (a * (c(w) * c(O) - s(w) * s(O) * c(i)), a * (c(w) * s(O) + s(w) * c(O) * c(i)),
            a * (-s(w) * c(O) - c(w) * s(O) * c(i)), a * (-s(w) * s(O) + c(w) * c(O) * c(i)))


class Orbit:
    """Position, motion, parallax and one orbit fitted to the Gaia visits."""
    def __init__(self, name, P, e):
        self.t, psi, plx, self.y, self.err = np.loadtxt(os.path.join(HERE, name), delimiter=",", skiprows=1).T
        self.P0, self.e0, self.sig = P, e, self.err.copy()
        self.s, self.c = np.sin(psi), np.cos(psi); yr = (self.t - self.t.mean()) / 365.25
        self.five = np.column_stack([self.s, self.c, yr * self.s, yr * self.c, plx])

    def solve(self, D, z):
        q = np.linalg.lstsq(D / self.sig[:, None], z / self.sig, rcond=None)[0]
        return q, float(np.sum(((z - D @ q) / self.sig) ** 2))

    def design(self, p):
        X, Y = ellipse(self.t, *p)
        return np.column_stack([self.five, X * self.c, X * self.s, Y * self.c, Y * self.s])

    def free(self, p):
        if not (0.4 * self.P0 < p[0] < 2 * self.P0 and 0 <= p[1] < 0.95):
            return 1e18
        return self.solve(self.design(p), self.y)[1]

    def fit(self):
        P = self.P0
        b = min((simplex(self.free, (P, e, x * P), (0.02 * P, 0.05, 0.05 * P)) for e in (0.1, self.e0) for x in (0, 0.25, 0.5, 0.75)), key=lambda r: r[1])
        self.p, self.chi2 = simplex(self.free, b[0], (0.005 * P, 0.02, 0.02 * P))
        D = self.design(self.p); q = self.solve(D, self.y)[0]
        self.model, self.plx = D @ q, q[4]; self.a, self.tilt = size_tilt(*q[5:])
        return self

    def add_error(self):
        """Extra error (mas) that brings chi2 down to the number of degrees of freedom; then fit again."""
        r2, n, lo, hi = (self.y - self.model) ** 2, len(self.t) - 12, 0.0, 5.0
        if np.sum(r2 / self.err ** 2) > n:
            for _ in range(60):
                m = 0.5 * (lo + hi)
                lo, hi = (m, hi) if np.sum(r2 / (self.err ** 2 + m * m)) > n else (lo, m)
        self.extra = lo; self.sig = np.hypot(self.err, lo)
        return self.fit()


def joint(name, file, P, e, Tp, w, asn, plx, bias, m1, tilts):
    o = Orbit(file, P[0], e[0]).fit(); o.add_error(); par = plx - bias
    prior = [P, e, None if Tp is None else (Tp[0] - JD0, Tp[1]), w, asn]

    def chi(x, tilt=None):
        Pp, ee, T, ww, a1, ci, O = x
        inc = tilt if tilt is not None else math.degrees(math.acos(ci)) if -1 < ci < 1 else None
        if inc is None or not (0.4 * P[0] < Pp < 2 * P[0] and 0 <= ee < 0.95 and a1 > 0):
            return 1e18
        X, Y = ellipse(o.t, Pp, ee, T); A, B, F, G = thiele(a1 * par / math.sin(math.radians(inc)), inc, ww, O)
        c2 = o.solve(o.five, o.y - (A * X + F * Y) * o.c - (B * X + G * Y) * o.s)[1]
        return c2 + sum(((v - p[0]) / p[1]) ** 2 for v, p in zip(x, prior) if p)

    T0 = o.p[2] if Tp is None else Tp[0] - JD0
    def best(tilt=None):
        r = []
        for i in ((30, 60, 100, 150) if tilt is None else (tilt,)):
            for O in range(0, 360, 45):
                r.append(simplex(lambda x: chi(x, tilt), (P[0], e[0], T0, w[0], asn[0], math.cos(math.radians(i)), O),
                                 (0.005 * P[0], 0.01, 0.005 * P[0], 3, 0.02 * asn[0], 0.08, 20), 500, 0.01))
        b = min(r, key=lambda z: z[1])
        for _ in range(3):
            b = simplex(lambda x: chi(x, tilt), b[0], (0.001 * P[0], 0.003, 0.001 * P[0], 0.5, 0.003 * asn[0], 0.01, 2), 2500, 1e-5)
        return b

    x, c2 = best(); inc = math.degrees(math.acos(x[5])); s = math.sin(math.radians(inc))
    m = np.linspace(0.002, 5, 200001); mass = np.interp(x[4] ** 3 / (x[0] / 365.25) ** 2, (m * s) ** 3 / (m + m1) ** 2, m)
    er = 0.5 / math.sqrt(max((best(inc + 0.5)[1] + best(inc - 0.5)[1]) / 2 - c2, 1e-9))
    print(f"{name}: tilt {inc:.1f} +/- {er:.1f} deg, period {x[0]:.1f} d, size {x[4] * par / s:.2f} mas, companion {mass:.3f} Suns for a star of {m1}")
    print(f"   chi2 {c2:.1f}; Gaia alone {o.chi2:.1f} ({o.tilt:.1f} deg, {o.p[0]:.1f} d); {sum(p is not None for p in prior)} published values added")
    for t in (*tilts, 180 - inc):
        print(f"   tilt held at {t:.1f} deg: chi2 rises by {best(t)[1] - c2:,.0f}")


if __name__ == "__main__":
    for k, v in STARS.items():
        joint(k, *v)
