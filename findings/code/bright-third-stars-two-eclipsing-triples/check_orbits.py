#!/usr/bin/env python3
"""Two eclipsing triples: tilt of the wide orbit from Gaia DR4 visits, and masses when the third star gives most of the light.

Needs numpy; no network; about a minute. Reads tic_*_visits.csv (one mean position per Gaia DR4 visit).
"""
import math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RSUN = 1 / 215.032                                # au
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


# name, extra error (mas), period; Gaia DR4 orbit: size, tilt, tilt error, parallax, parallax bias; eclipse clock: a_AB sin i (Rsun); held tilts
STARS = [("TIC 199632809", 0.153, 1283.43, 4.3693, 38.18, 0.57, 3.91514, -0.06056, 152.0, (31, 33.5, 36, 41, 43.5)),
         ("TIC 259168350", 0.243, 1293.52, 2.1349, 34.24, 3.64, 1.32160, -0.05460, 243.0, (15.6, 20.6, 25.6, 38.1, 43.1, 45.6))]
for name, extra, P, size, tilt, dt, plx, bias, asini, held in STARS:
    o = Orbit(name.lower().replace(" ", "_") + "_visits.csv", extra, P).fit()
    print(f"{name}: {len(o.t)} visits; no orbit chi2 {o.solve(o.five, o.y)[1]:.0f}; orbit chi2 {o.chi2:.1f} for {len(o.t) - 12}")
    print(f"  our fit: period {o.p[0]:.0f} d, eccentricity {o.p[1]:.2f}, size {o.a:.2f} mas, tilt {o.tilt:.1f} deg, parallax {o.parallax:.3f} mas")
    print("  chi2 rise with the tilt held:", ", ".join(f"{i} deg {o.held(i) - o.chi2:.1f}" for i in held))
    a_pair = asini * RSUN / math.sin(math.radians(tilt)); yr2 = (P / 365.25) ** 2
    print(f"  orbit of the pair from its eclipse clock: {a_pair:.3f} au; orbit of the light: {size / (plx - bias):.3f} au ({size / plx:.3f} with the listed parallax)")
    for share in (0.0, 0.05, 0.1, 0.15, 0.2, 0.25):
        row = []
        for i in (tilt - dt, tilt, tilt + dt):
            ap = asini * RSUN / math.sin(math.radians(i)); a = (ap + size / (plx - bias)) / (1 - share)
            row.append((ap * a * a / yr2, (a - ap) * a * a / yr2))
        print(f"  pair gives {share:4.0%} of the light: third star {row[1][0]:.2f} ({row[2][0]:.2f} to {row[0][0]:.2f}), pair {row[1][1]:.2f} Suns")
    k = 2 * math.pi * 4.74047 * size / (plx - bias) * math.sin(math.radians(tilt)) / (P / 365.25)
    print(f"  speed swing of the light expected from the sky orbit: {k:.1f} km/s divided by sqrt(1 - e^2)\n")
