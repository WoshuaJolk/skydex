"""Fit one Jupiter-centred orbit to the 2003 to 2018 positions, then leave each year out in turn.

Usage: python3 moon_fit.py positions.csv
Needs numpy, scipy, astropy, jplephem and skyfield-data (which carries JPL DE421).
Forces: Jupiter with its oblateness and four large moons as one J2 term, plus the Sun and Saturn as point masses.
"""
import csv, math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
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
GJUP, GSAT = GS / 1047.3486, GS / 3497.898
CT = EarthLocation.from_geodetic(-70.8065 * u.deg, -30.1691 * u.deg, 2215 * u.m)
MK = EarthLocation.from_geodetic(-155.4722 * u.deg, 19.8261 * u.deg, 4180 * u.m)
# J2 of Jupiter plus half the m*a^2 of Io, Europa, Ganymede and Callisto, in au^2
QJ = (0.014696 * 0.071492**2 + 0.5 * (4.704e-5 * 0.4218**2 + 2.528e-5 * 0.6711**2 + 7.805e-5 * 1.0704**2
      + 5.667e-5 * 1.8827**2)) / 149.5979**2
_a, _d = math.radians(268.057), math.radians(64.496)
POLE = np.array([math.cos(_d) * math.cos(_a), math.cos(_d) * math.sin(_a), math.sin(_d)])


def body(n, t):
    return K[0, n].compute(np.asarray(t, float))[:3] / AU


def earth(t):
    return body(3, t) + K[3, 399].compute(np.asarray(t, float))[:3] / AU


_g = np.arange(2451500.0, 2461500.0)
_s = body(5, _g)
SUN = CubicSpline(_g, (body(10, _g) - _s).T)
SAT = CubicSpline(_g, (body(6, _g) - _s).T)


def rhs(t, y):
    x, v = y[:3], y[3:]
    r = np.linalg.norm(x)
    w = x @ POLE
    a = -GJUP * x / r**3 + 1.5 * GJUP * QJ / r**5 * (x * (5 * w * w / r**2 - 1) - 2 * w * POLE)
    for g, p in ((GS, SUN(t)), (GSAT, SAT(t))):
        a = a + g * ((p - x) / np.linalg.norm(p - x) ** 3 - p / np.linalg.norm(p) ** 3)
    return np.r_[v, a]


class Data:
    def __init__(self, rows):
        t = Time([float(r["jd_utc"]) for r in rows], format="jd", scale="utc")
        self.rows = rows
        self.t = t.tdb.jd
        self.obs = earth(self.t) + np.array([(CT if r["station"] in ("W84", "304", "807") else MK).get_gcrs(q).cartesian.xyz.to(u.au).value for q, r in zip(t, rows)]).T
        r, d = (np.radians([float(q[k]) for q in rows]) for k in ("ra_deg", "dec_deg"))
        self.e = np.array([-np.sin(r), np.cos(r), 0 * r])
        self.n = np.cross(np.array([np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)]).T, self.e.T).T
        self.s = np.array([float(q["sigma_arcsec"]) for q in rows])
        self.lt = np.linalg.norm(body(5, self.t) - self.obs, axis=0) / C


def residuals(p, D, t0):
    """measured minus fitted, arcsec east and north"""
    y0 = np.r_[p[:3] * 1e-3, p[3:] * 1e-5]
    lt = D.lt  # start from Jupiter's light time, then use the moon's own
    for _ in range(3):
        te = D.t - lt
        X = np.empty((3, len(te)))
        for q in (te >= t0, te < t0):
            if q.any():
                k = np.flatnonzero(q)[np.argsort(abs(te[q] - t0))]
                end = te[k[-1]]
                sol = solve_ivp(rhs, (t0, end + math.copysign(1, end - t0)), y0, "DOP853", t_eval=te[k], rtol=1e-9, atol=1e-12)
                X[:, k] = sol.y[:3]
        lt = np.linalg.norm(X + body(5, te) - D.obs, axis=0) / C
    z = X + body(5, te) - D.obs
    z = z / np.linalg.norm(z, axis=0)
    return -(z * D.e).sum(0) * ARC, -(z * D.n).sum(0) * ARC


def fit(D, p, t0):
    f = lambda p: np.concatenate(residuals(p, D, t0)) / np.r_[D.s, D.s]
    return least_squares(f, p, x_scale=[1, 1, 1, 3, 3, 3], diff_step=1e-6, xtol=1e-9, ftol=1e-6, max_nfev=40)


def elements(p):
    x, v = p[:3] * 1e-3, p[3:] * 1e-5
    a = 1 / (2 / np.linalg.norm(x) - v @ v / GJUP)
    h = np.cross(x, v)
    e = np.linalg.norm(np.cross(v, h) / GJUP - x / np.linalg.norm(x))
    q = math.radians(23.4392911)
    i = math.degrees(math.acos((h[2] * math.cos(q) - h[1] * math.sin(q)) / np.linalg.norm(h)))
    return a * AU / 1e6, e, i


# epoch (JD TDB) and starting state: position in 0.001 au, velocity in 0.00001 au per day
T0, P0 = 2457836.7727287905, [125.25444, -33.6483, 7.97821, -12.3291, -155.40487, -28.61727]


def show(rows, dx, dy):
    for r, a, b in zip(rows, dx, dy):
        print("  %s  %+.2f %+.2f  (sigma %s)" % (r["date_utc"], a, b, r["sigma_arcsec"]))


def main():
    R = [r for r in csv.DictReader(open(sys.argv[1])) if r["used"] == "yes"]
    D = Data(R)
    s = fit(D, np.array(P0), T0)
    dx, dy = residuals(s.x, D, T0)
    print("%d positions, chi2 %.1f for %d degrees of freedom" % (len(R), 2 * s.cost, 2 * len(R) - 6))
    print("osculating at JD %.2f TDB: a %.3f million km, e %.4f, i %.2f deg (ecliptic)" % ((T0,) + elements(s.x)))
    show(R, dx, dy)
    for y, Y in (("2003", ("2003",)),("2009", ("2009",)),("2017", ("2017",)),("2018", ("2018",))):
        keep, test = Data([r for r in R if r["date_utc"][:4] not in Y]), Data([r for r in R if r["date_utc"][:4] in Y])
        h = fit(keep, s.x, T0)
        dx, dy = residuals(h.x, test, T0)
        print("fit without %s: chi2 %.1f; measured minus predicted for %s:" % (y, 2 * h.cost, y))
        show(test.rows, dx, dy)


if __name__ == "__main__":
    main()
