"""Fit a Saturn-centred orbit to the candidate's positions, then predict the 2023 positions from 2004-07 alone.

Usage: python3 moon_fit.py positions.csv
Needs numpy, scipy, astropy, jplephem and skyfield-data (which carries JPL DE421).
Forces: Saturn system, Sun and Jupiter as point masses.
"""
import csv, math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from astropy.time import Time
from astropy.coordinates import EarthLocation
import astropy.units as u
from jplephem.spk import SPK
from astropy.utils import iers
iers.conf.auto_download = False
import skyfield_data

K = SPK.open(os.path.join(skyfield_data.get_skyfield_data_path(), "de421.bsp"))
AU, C, ARC = 149597870.7, 173.14463, 206264.806
GS = 2.9591220828559e-4
GSAT, GJUP = GS / 3497.898, GS / 1047.3486
MK = EarthLocation.from_geodetic(-155.4722 * u.deg, 19.8261 * u.deg, 4180 * u.m)


def body(n, t):
    return K[0, n].compute(np.asarray(t, float))[:3] / AU


def earth(t):
    return body(3, t) + K[3, 399].compute(np.asarray(t, float))[:3] / AU


def rhs(t, y):
    x, v = y[:3], y[3:]
    s = body(6, t)
    sun, jup = body(10, t) - s, body(5, t) - s
    a = -GSAT * x / np.linalg.norm(x) ** 3
    for g, p in ((GS, sun), (GJUP, jup)):
        a = a + g * ((p - x) / np.linalg.norm(p - x) ** 3 - p / np.linalg.norm(p) ** 3)
    return np.r_[v, a]


class Data:
    def __init__(self, rows):
        t = Time([float(r["jd_utc"]) for r in rows], format="jd", scale="utc", location=MK)
        self.t = t.tdb.jd
        self.obs = earth(self.t) + MK.get_gcrs(t).cartesian.xyz.to(u.au).value
        r, d = (np.radians([float(q[k]) for q in rows]) for k in ("ra_deg", "dec_deg"))
        self.u = np.array([np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)])
        self.e = np.array([-np.sin(r), np.cos(r), 0 * r])
        self.n = np.cross(self.u.T, self.e.T).T
        self.s = np.array([float(q["sigma_arcsec"]) for q in rows])
        self.when = [q["date_utc"] for q in rows]
        self.lt = np.linalg.norm(body(6, self.t) - self.obs, axis=0) / C


def residuals(p, D, t0):
    y0 = np.r_[p[:3] * 1e-3, p[3:] * 1e-5]
    te = D.t - D.lt
    X = np.empty((3, len(te)))
    for q, end in ((te >= t0, te.max()), (te < t0, te.min())):
        if q.any():
            k = np.flatnonzero(q)[np.argsort(abs(te[q] - t0))]
            sol = solve_ivp(rhs, (t0, end + math.copysign(1, end - t0)), y0, "DOP853", t_eval=te[k], rtol=1e-10, atol=1e-13)
            X[:, k] = sol.y[:3]
    z = X + body(6, te) - D.obs
    z = z / np.linalg.norm(z, axis=0)
    return (z * D.e).sum(0) * ARC, (z * D.n).sum(0) * ARC


def fit(D, p, t0):
    f = lambda p: np.concatenate(residuals(p, D, t0)) / np.r_[D.s, D.s]
    return least_squares(f, p, x_scale=[1, 1, 1, 3, 3, 3], diff_step=1e-6)


def elements(p):
    x, v = p[:3] * 1e-3, p[3:] * 1e-5
    a = 1 / (2 / np.linalg.norm(x) - v @ v / GSAT)
    h = np.cross(x, v)
    e = np.linalg.norm(np.cross(v, h) / GSAT - x / np.linalg.norm(x))
    q = math.radians(23.4392911)
    i = math.degrees(math.acos((h[2] * math.cos(q) - h[1] * math.sin(q)) / np.linalg.norm(h)))
    return a * AU / 1e6, e, i, 2 * math.pi * math.sqrt(a ** 3 / GSAT)


if __name__ == "__main__":
    rows = list(csv.DictReader(open(sys.argv[1])))
    T0 = 2453406.5008
    start = np.array([-113.671, 7.439, 17.318, 24.811, 50.927, 64.355])
    D = Data(rows)
    r = fit(D, start, T0)
    dx, dy = residuals(r.x, D, T0)
    print("all positions: chi2 %.1f for %d degrees of freedom, rms %.3f arcsec" % (2 * r.cost, 2 * len(rows) - 6, math.sqrt((dx**2 + dy**2).mean())))
    print("osculating at JD %.4f TDB: a %.2f million km, e %.3f, i %.1f deg (ecliptic), P %.0f d" % ((T0,) + elements(r.x)))
    for w, a, b in zip(D.when, dx, dy):
        print("  %s  %+.2f %+.2f" % (w, a, b))
    early = Data([q for q in rows if float(q["jd_utc"]) < 2455000])
    late = Data([q for q in rows if float(q["jd_utc"]) > 2455000])
    s = fit(early, start, T0)
    dx, dy = residuals(s.x, late, T0)
    cov = np.linalg.inv(s.jac.T @ s.jac)
    g = np.random.default_rng(1)
    sc = [np.array(residuals(g.multivariate_normal(s.x, cov), late, T0)) - (dx, dy) for _ in range(12)]
    print("2004-07 only: chi2 %.1f for %d" % (2 * s.cost, 2 * len(early.t) - 6))
    print("predicted minus measured in 2023: %.1f arcsec mean, expected 1-sigma scatter %.1f arcsec" % (np.hypot(dx, dy).mean(), math.sqrt(np.mean([(q**2).sum(0).mean() for q in sc]))))
