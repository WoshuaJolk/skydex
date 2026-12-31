#!/usr/bin/env python3
"""Three barium stars, HD 91208, HD 49641 and HD 200063: tilts of the orbits and masses of the white dwarfs.

Needs numpy; no network; about a minute. Reads one mean position per Gaia DR4 visit.
"""
import math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
# name, file, period (d), eccentricity, mass function (Suns; all three from arXiv:1904.03975), star's mass and old tilt
# (arXiv:2301.04232), Gaia DR4 parallax and its listed bias, star's masses to try
STARS = [("HD 91208", "hd_91208_visits.csv", 1754, 0.17, 0.022, 2.3, 133.6, 3.85108, -0.05755, (2.1, 2.3, 2.5)),
         ("HD 49641", "hd_49641_visits.csv", 1785, 0.07, 0.003, 2.7, 159.5, 2.04218, -0.06442, (1.5, 2.7, 3.9)),
         ("HD 200063", "hd_200063_visits.csv", 1735, 0.07, 0.058, 2.0, 115.0, 2.19128, -0.04648, (1.0, 2.0, 3.0))]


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

    def held(self, tilt):
        """chi2 of the best orbit with the tilt held; period, shape and size stay free."""
        def f(p):
            if not (0.4 * self.P0 < p[0] < 2 * self.P0 and 0 <= p[1] < 0.95 and p[3] > 0):
                return 1e18
            X, Y = ellipse(self.t, *p[:3]); A, B, F, G = thiele(p[3], tilt, p[4], p[5])
            return self.solve(self.five, self.y - (A * X + F * Y) * self.c - (B * X + G * Y) * self.s)[1]
        P = self.p[0]; st = (0.01 * P, 0.03, 0.03 * P, 0.1 * self.a, 25, 25)
        r = sorted((simplex(f, (*self.p, self.a * k, w, O), st, 250, 0.05) for k in (1, 1.3) for w in (0, 90, 180, 270) for O in (0, 60, 120)), key=lambda r: r[1])[:3]
        return min(simplex(f, x[0], st)[1] for x in r)

    def scatter(self, n=100):
        """Tilt and size from copies of the fitted orbit with fresh noise."""
        rng, y, out = np.random.default_rng(1), self.y, []
        for _ in range(n):
            self.y = self.model + rng.normal(size=len(y)) * self.sig
            p = simplex(self.free, self.p, (0.01 * self.p[0], 0.02, 0.02 * self.p[0]))[0]
            out.append(size_tilt(*self.solve(self.design(p), self.y)[0][5:]))
        self.y = y; o = np.array(out)
        return o[:, 0].std(), o[:, 1].std()

    def same_shape(self):
        """Orbit with period and eccentricity held at the published values."""
        g = lambda x: self.free((self.P0, self.e0, x[0]))
        r = min((simplex(g, (x * self.P0,), (0.05 * self.P0,)) for x in np.arange(0, 1, 0.125)), key=lambda r: r[1])
        q, v = self.solve(self.design((self.P0, self.e0, r[0][0])), self.y)
        return (v - self.chi2,) + size_tilt(*q[5:])


SIN = lambda i: math.sin(math.radians(i))
GRID = np.linspace(0.002, 6, 300001)
partner = lambda f, m, i: float(np.interp(f, (GRID * SIN(i)) ** 3 / (GRID + m) ** 2, GRID))      # mass from speeds and tilt


def report(name, file, P, e, asini, m1, old, plx, bias, masses):
    """asini: size of the visible star's orbit times sin(tilt), au, from published speeds."""
    f = asini ** 3 / (P / 365.25) ** 2
    o = Orbit(file, P, e).fit(); raw = o.chi2; o.add_error(); da, di = o.scatter()
    n = len(o.t)
    print(f"{name}: {n} visits over {np.ptp(o.t):.0f} days; chi2 {o.solve(o.five, o.y)[1]:.0f} without an orbit; with one {raw:.0f} for {n - 12}, extra error {o.extra:.3f} mas")
    print(f"  our orbit: period {o.p[0]:.1f} d, eccentricity {o.p[1]:.3f}, size {o.a:.3f} +/- {da:.3f} mas, tilt {o.tilt:.1f} +/- {di:.1f} deg, parallax {o.plx:.3f} mas")
    d, a2, i2 = o.same_shape(); print(f"  period and eccentricity held at the published values: chi2 +{d:.1f}, size {a2:.3f} mas, tilt {i2:.1f} deg")
    for T in (old, 180 - old):
        print(f"  tilt held at {T:.1f} deg: chi2 rises by {o.held(T) - o.chi2:.0f}")
    print(f"  size the speeds require (mas): {asini * (plx - bias) / SIN(o.tilt):.2f} at our tilt, {asini * (plx - bias) / SIN(old):.2f} at {old} deg ({asini * plx / SIN(o.tilt):.2f} and {asini * plx / SIN(old):.2f} with the listed parallax)")
    print(f"  mass function {f:.5f} Suns; partner's mass:")
    for m in masses:
        lo, hi = sorted(partner(f, m, o.tilt + x) for x in (-di, di))
        size = [partner((o.a / (plx - b)) ** 3 / (o.p[0] / 365.25) ** 2, m, 90) for b in (bias, 0)]
        print(f"    visible star {m:.2f} Suns: {partner(f, m, o.tilt):.3f} ({lo:.3f} to {hi:.3f}) from speeds and tilt; {size[0]:.3f} from the orbit's size ({size[1]:.3f} listed parallax); {partner(f, m, old):.3f} at the old tilt")
    print()


for name, file, P, e, f, m1, old, plx, bias, masses in STARS:
    report(name, file, P, e, (f * (P / 365.25) ** 2) ** (1 / 3), m1, old, plx, bias, masses)
