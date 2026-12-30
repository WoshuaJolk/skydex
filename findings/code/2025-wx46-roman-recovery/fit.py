"""Is the source in seven Roman exposures the known body 2025 WX46?     python3 fit.py [--wrong N]

Reads positions.csv beside this file: the 11 positions at the Minor Planet Center (Rubin, 23 Nov 2025 to 11 Jan 2026) and the seven
Roman ones, each with the observer's barycentric position (au, ICRF).  Needs numpy, scipy and astropy (its built-in ephemeris).
 1. An orbit from the MPC positions alone (Sun and the four giant planets, numerical integration) predicts the Roman places.
 2. An orbit is fitted to both sets; its ranges come from the covariance of the fit (bound orbits only).
 3. Each Roman date is left out in turn and predicted from the rest.
 4. --wrong N: the Roman track is moved by up to 60 arcsec, with its motion off by about 1.5 arcsec a day, N times, and fitted again.
"""
import csv
import math
import os
import sys

import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.time import Time
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares

GMS = 2.9591220828559e-4            # Sun, au^3/day^2
MASS = dict(sun=1, jupiter=1 / 1047.3486, saturn=1 / 3497.898, uranus=1 / 22902.98, neptune=1 / 19412.24)
AS = 206264.806
EPS = math.radians(23.4392911)
GRID = np.arange(60980.0, 61440.0, 4.0)
BODY = {k: CubicSpline(GRID, get_body_barycentric(k, Time(GRID, format="mjd", scale="tdb")).xyz.to("au").value.T) for k in MASS}


def acc(x, t):
    return -GMS * sum(m * (x - BODY[k](t)) / np.linalg.norm(x - BODY[k](t)) ** 3 for k, m in MASS.items())


def move(x, v, t, t1):
    n = max(1, int(math.ceil(abs(t1 - t) / 15)))
    h = (t1 - t) / n
    for _ in range(n):
        k1x, k1v = v, acc(x, t)
        k2x, k2v = v + h / 2 * k1v, acc(x + h / 2 * k1x, t + h / 2)
        k3x, k3v = v + h / 2 * k2v, acc(x + h / 2 * k2x, t + h / 2)
        k4x, k4v = v + h * k3v, acc(x + h * k3x, t + h)
        x, v, t = x + h / 6 * (k1x + 2 * k2x + 2 * k3x + k4x), v + h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v), t + h
    return x, v


class Fit:
    """six numbers: place (arcsec) and motion (1e-3 au/day) across the sky, distance (au) and speed along the line of sight"""

    def __init__(self, a):
        k = abs(a[:, 0] - a[:, 0].mean()).argmin()
        self.t0, self.o = a[k, 0], a[k, 4:7]
        r, d = np.radians(a[k, 1:3])
        self.l = np.array([math.cos(d) * math.cos(r), math.cos(d) * math.sin(r), math.sin(d)])
        self.e = np.array([-math.sin(r), math.cos(r), 0.0])
        self.n = np.cross(self.l, self.e)

    def state(self, z):
        return self.o + z[4] * (self.l + z[0] / AS * self.e + z[1] / AS * self.n), (z[2] * self.e + z[3] * self.n + z[5] * self.l) * 1e-3

    def residuals(self, z, a, scaled=True):
        out = np.zeros((len(a), 2))
        for side in (a[:, 0] >= self.t0, a[:, 0] < self.t0):
            x, v = self.state(z)
            t = self.t0
            for i in sorted(np.nonzero(side)[0], key=lambda i: abs(a[i, 0] - self.t0)):
                x, v = move(x, v, t, a[i, 0])
                t = a[i, 0]
                q = x - a[i, 4:7]
                q = q - v * np.linalg.norm(q) * 0.0057755183      # light time
                r, d = math.degrees(math.atan2(q[1], q[0])), math.degrees(math.asin(q[2] / np.linalg.norm(q)))
                out[i] = ((a[i, 1] - r + 180) % 360 - 180) * math.cos(math.radians(d)) * 3600, (a[i, 2] - d) * 3600
        return (out / a[:, 3:4]).ravel() if scaled else out

    def solve(self, a, starts, nfev=60):
        return min((least_squares(self.residuals, s, args=(a,), x_scale=[1, 1, .1, .1, 1, 1], max_nfev=nfev) for s in starts), key=lambda s: s.cost)

    def elements(self, z, t=None):
        x, v = self.state(z)
        t = self.t0 if t is None else t
        x, v = move(x, v, self.t0, t)
        x, v = x - BODY["sun"](t), v - BODY["sun"].derivative()(t)
        c, s = math.cos(EPS), math.sin(EPS)
        turn = np.array([[1, 0, 0], [0, c, s], [0, -s, c]])
        x, v = turn @ x, turn @ v
        r = np.linalg.norm(x)
        a = 1 / (2 / r - v @ v / GMS)
        if a <= 0:
            return None
        h = np.cross(x, v)
        ev = np.cross(v, h) / GMS - x / r
        e = np.linalg.norm(ev)
        inc = math.acos(h[2] / np.linalg.norm(h))
        node = math.atan2(h[0], -h[1])
        nv = np.array([math.cos(node), math.sin(node), 0])
        peri = math.atan2(np.cross(nv, ev) @ h / np.linalg.norm(h), nv @ ev)
        ea = math.atan2(x @ v / math.sqrt(GMS * a), 1 - r / a)
        return dict(R=r, a=a, e=e, q=a * (1 - e), i=math.degrees(inc), node=math.degrees(node) % 360, peri=math.degrees(peri) % 360, M=math.degrees(ea - e * math.sin(ea)))


def main():
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "positions.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    a = np.array([[float(r[k]) for k in ("mjd_utc", "ra_deg", "dec_deg", "sigma_arcsec", "observer_x_au", "observer_y_au", "observer_z_au")] for r in rows])
    roman = np.array([r["source"].startswith("Roman") for r in rows])
    m, b = a[~roman], a[roman]
    f = Fit(m)
    line = lambda s, d: f"chi-square {2 * s.cost:.1f} for {2 * len(d) - 6}; " + ", ".join(f"{k} {v:.4f}" for k, v in f.elements(s.x).items())
    s0 = f.solve(m, [[0, 0, 1.0, 0.3, R, 0] for R in (42, 47)])
    print("MPC positions alone (49 days):", line(s0, m))
    o = f.residuals(s0.x, b, scaled=False)
    print("Roman minus prediction, arcsec: east", o[:, 0].round(2), "north", o[:, 1].round(2))
    cov = np.linalg.pinv(s0.jac.T @ s0.jac)
    h = np.array([.01, .01, 1e-4, 1e-4, 1e-3, 1e-3])
    J = np.stack([(f.residuals(s0.x + np.eye(6)[k] * h[k], b[:1], scaled=False)[0] - o[0]) / h[k] for k in range(6)], 1)
    w, V = np.linalg.eigh(J @ cov @ J.T)
    print("uncertainty of the prediction (1 sigma): %.1f arcsec along (east %.2f, north %.2f) and %.2f across; the source is %.1f and %.1f sigma off"
          % (w[1] ** .5, *V[:, 1], w[0] ** .5, abs(o[0] @ V[:, 1]) / w[1] ** .5, abs(o[0] @ V[:, 0]) / w[0] ** .5))
    s1 = f.solve(a, [s0.x] + [s0.x + np.array([0, 0, 0, 0, d, v]) for d in (-1, 1) for v in (-.5, .5)])
    r = f.residuals(s1.x, a, scaled=False)
    print("both sets (399 days):", line(s1, a))
    print("rms per axis, arcsec: MPC %.3f, Roman %.3f" % (np.sqrt((r[~roman] ** 2).mean()), np.sqrt((r[roman] ** 2).mean())))
    el = f.elements(s1.x, 61400.0)
    print("elements at MJD 61400.0 TDB (heliocentric, ecliptic J2000):", {k: round(v, 5) for k, v in el.items()})
    for lab, s in (("MPC alone", s0), ("both", s1)):
        E = [f.elements(z) for z in np.random.default_rng(3).multivariate_normal(s.x, np.linalg.pinv(s.jac.T @ s.jac), 1500)]
        E = [x for x in E if x]
        print("95 per cent ranges,", lab, f"({len(E)} of 1500 bound):", {k: tuple(round(float(np.percentile([x[k] for x in E], p)), 2) for p in (2.5, 97.5)) for k in ("R", "a", "e", "q", "i")})
    day = np.floor(a[:, 0])
    for d in sorted(set(day[roman])):
        out = roman & (day == d)
        s = f.solve(a[~out], [s1.x])
        print("date", int(d), "left out: off by at most %.3f arcsec" % np.hypot(*f.residuals(s.x, a[out], scaled=False).T).max())
    if "--wrong" in sys.argv:
        n = int(sys.argv[sys.argv.index("--wrong") + 1])
        rng, C = np.random.default_rng(5), []
        for _ in range(n):
            e, nn = rng.uniform(-60, 60, 2)
            de, dn = rng.normal(0, 1.5, 2)
            c = b.copy()
            t = c[:, 0] - c[:, 0].mean()
            c[:, 1] += (e + de * t) / 3600 / math.cos(math.radians(4.27))
            c[:, 2] += (nn + dn * t) / 3600
            C.append(2 * f.solve(np.r_[m, c], [s0.x], 25).cost)
        print(f"{n} moved tracks: smallest chi-square {min(C):.0f}")


if __name__ == "__main__":
    main()
