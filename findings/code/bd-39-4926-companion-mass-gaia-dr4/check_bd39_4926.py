#!/usr/bin/env python3
"""BD+39 4926, Gaia DR4 1932229409071269248: tilt of the orbit and mass of the companion.

Needs numpy; no network; under a minute. Reads gaia_visits.csv (one mean position per Gaia DR4 visit).
"""
import math, os
import numpy as np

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


def size_and_tilt(A, B, F, G):
    """Thiele-Innes constants -> size of the orbit, tilt in degrees."""
    u, v = 0.5 * (A * A + B * B + F * F + G * G), A * G - B * F
    a = math.sqrt(u + math.sqrt(max(u * u - v * v, 0)))
    return a, math.degrees(math.acos(max(-1, min(1, v / a ** 2))))


def thiele(a, i, w, O):
    i, w, O = (math.radians(x) for x in (i, w, O))
    c, s = math.cos, math.sin
    return (a * (c(w) * c(O) - s(w) * s(O) * c(i)), a * (c(w) * s(O) + s(w) * c(O) * c(i)),
            a * (-s(w) * c(O) - c(w) * s(O) * c(i)), a * (-s(w) * s(O) + c(w) * c(O) * c(i)))


class Orbit:
    """Position, motion, parallax and one orbit fitted to Gaia visits (file columns: t, scan angle, parallax factor, position, error)."""
    def __init__(self, name, extra, P0):
        self.t, psi, plx, self.y, sig = np.loadtxt(os.path.join(HERE, name), delimiter=",", skiprows=1).T
        self.w, self.P0 = 1 / np.hypot(sig, extra), P0
        self.s, self.c = np.sin(psi), np.cos(psi)
        self.five = np.column_stack([self.s, self.c, self.s * self.t / 365.25, self.c * self.t / 365.25, plx])

    def solve(self, D, z):
        q = np.linalg.lstsq(D * self.w[:, None], z * self.w, rcond=None)[0]
        return q, float(np.sum(((z - D @ q) * self.w) ** 2))

    def design(self, p):
        X, Y = ellipse(self.t, *p)
        return np.column_stack([self.five, X * self.c, X * self.s, Y * self.c, Y * self.s])

    def free(self, p):
        if not (0.5 * self.P0 < p[0] < 1.8 * self.P0 and 0 <= p[1] < 0.9):
            return 1e18
        return self.solve(self.design(p), self.y)[1]

    def fit(self):
        P = self.P0
        best = min((simplex(self.free, (P, e, x * P), (0.02 * P, 0.05, 0.05 * P)) for e in (0.05, 0.4) for x in (0, 0.25, 0.5, 0.75)), key=lambda r: r[1])
        self.p, self.chi2 = simplex(self.free, best[0], (0.005 * P, 0.02, 0.02 * P))
        q = self.solve(self.design(self.p), self.y)[0]
        self.parallax = q[4]; self.a, self.tilt = size_and_tilt(*q[5:])
        return self

    def held(self, tilt):
        """chi2 of the best orbit with the tilt held."""
        def f(p):
            if not (0.5 * self.P0 < p[0] < 1.8 * self.P0 and 0 <= p[1] < 0.9 and p[3] > 0):
                return 1e18
            X, Y = ellipse(self.t, *p[:3]); A, B, F, G = thiele(p[3], tilt, p[4], p[5])
            return self.solve(self.five, self.y - (A * X + F * Y) * self.c - (B * X + G * Y) * self.s)[1]
        out = []
        for w in (0, 90, 180, 270):
            for O in (0, 60, 120):
                out.append(simplex(f, (*self.p, self.a, w, O), (0.01 * self.P0, 0.03, 0.03 * self.P0, 0.1 * self.a, 25, 25), maxiter=250, ftol=0.05))
        q, _ = min(out, key=lambda r: r[1])
        return simplex(f, q, (0.005 * self.P0, 0.02, 0.02 * self.P0, 0.05 * self.a, 5, 5))[1]


def companion(f, m1):
    """Mass that solves m2^3 / (m1 + m2)^2 = f, in Suns."""
    g = np.linspace(0.05, 20, 400000)
    return float(np.interp(f, g ** 3 / (m1 + g) ** 2, g))


print("1. ORBIT FROM GAIA'S POSITIONS (our fit, 0.032 mas of extra error)")
o = Orbit("gaia_visits.csv", 0.032, 871.0).fit()
print(f"{len(o.t)} visits; no orbit chi2 {o.solve(o.five, o.y)[1]:.0f}; orbit chi2 {o.chi2:.0f} for {len(o.t) - 12}")
print(f"period {o.p[0]:.1f} d, eccentricity {o.p[1]:.2f}, size {o.a:.3f} mas, tilt {o.tilt:.1f} deg, parallax {o.parallax:.3f} mas")
rng = np.random.default_rng(39); y0, p0 = o.y.copy(), o.p.copy()
model = o.design(p0) @ o.solve(o.design(p0), y0)[0]; tilts = []
for _ in range(60):
    o.y = model + rng.normal(0, 1 / o.w); q, _ = simplex(o.free, p0, (9, 0.03, 26))
    tilts.append(size_and_tilt(*o.solve(o.design(q), o.y)[0][5:])[1])
print(f"scatter of the tilt in 60 copies with new noise: {np.std(tilts):.1f} deg")

print("\n2. MASS FROM THE SPEEDS (Oomen et al. 2018) AND GAIA'S TILT; no distance needed")
F_RV, TILT, TILT_ERR = 0.373, 129.81, 1.15       # mass function in Suns; Gaia DR4 orbit table
f = F_RV / math.sin(math.radians(TILT)) ** 3
print(f"true mass function {f:.3f} Suns")
for m1 in (0.4, 0.5, 0.6, 0.7, 0.8, 4.673):
    lo, hi = sorted(companion(F_RV / math.sin(math.radians(TILT + d)) ** 3, m1) for d in (-TILT_ERR, TILT_ERR))
    print(f"   star {m1:5.3f} Suns: companion {companion(f, m1):.2f} ({lo:.2f} to {hi:.2f})")
print("   to reach 4.02 Suns the star itself would need %.1f" % np.interp(4.0222, [companion(f, m) for m in np.linspace(3, 7, 81)], np.linspace(3, 7, 81)))

print("\n3. MASS FROM THE SIZE ON THE SKY (Gaia DR4: 0.6328 mas), for a dark companion and a star of 0.6 Suns")
a_rv = 1.286 / math.sin(math.radians(TILT))
for name, plx in (("listed parallax", 0.34908), ("parallax corrected for its bias", 0.34908 + 0.05774)):
    a = 0.6328 / plx
    print(f"   {name} {plx:.4f} mas: orbit {a:.3f} au, companion {companion(a ** 3 / (871.37 / 365.25) ** 2, 0.6):.2f} Suns (the speeds give {a_rv:.3f} au)")
print(f"   parallax at which both orbits agree: {0.6328 / a_rv:.3f} mas")
