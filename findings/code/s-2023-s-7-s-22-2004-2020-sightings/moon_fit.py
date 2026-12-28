"""Fit Saturn-centred orbits to S/2023 S 7 and S/2023 S 22, and test the early sightings.

Usage: python3 moon_fit.py positions.csv
Needs numpy, scipy, astropy, jplephem and skyfield-data (which carries JPL DE421).
Forces: Saturn with its oblateness and large moons as one J2 term, plus the Sun and Jupiter as point masses.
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
GSAT, GJUP = GS / 3497.898, GS / 1047.3486
MK = EarthLocation.from_geodetic(-155.4722 * u.deg, 19.8261 * u.deg, 4180 * u.m)
# J2 of Saturn plus half the m*a^2 of Titan, Iapetus, Rhea, Dione and Tethys, in au^2
QJ = (0.01629 * 0.06033**2 + 0.5 * (2.366e-4 * 1.2219**2 + 3.18e-6 * 3.5613**2 + 4.06e-6 * 0.5271**2
      + 1.93e-6 * 0.3774**2 + 1.09e-6 * 0.2947**2)) / 149.5979**2
_a, _d = math.radians(40.589), math.radians(83.537)
POLE = np.array([math.cos(_d) * math.cos(_a), math.cos(_d) * math.sin(_a), math.sin(_d)])


def body(n, t):
    return K[0, n].compute(np.asarray(t, float))[:3] / AU


def earth(t):
    return body(3, t) + K[3, 399].compute(np.asarray(t, float))[:3] / AU


_g = np.arange(2453300.0, 2460300.0)
_s = body(6, _g)
SUN = CubicSpline(_g, (body(10, _g) - _s).T)
JUP = CubicSpline(_g, (body(5, _g) - _s).T)


def rhs(t, y):
    x, v = y[:3], y[3:]
    r = np.linalg.norm(x)
    w = x @ POLE
    a = -GSAT * x / r**3 + 1.5 * GSAT * QJ / r**5 * (x * (5 * w * w / r**2 - 1) - 2 * w * POLE)
    for g, p in ((GS, SUN(t)), (GJUP, JUP(t))):
        a = a + g * ((p - x) / np.linalg.norm(p - x) ** 3 - p / np.linalg.norm(p) ** 3)
    return np.r_[v, a]


class Data:
    def __init__(self, rows):
        t = Time([float(r["jd_utc"]) for r in rows], format="jd", scale="utc", location=MK)
        self.rows = rows
        self.t = t.tdb.jd
        self.obs = earth(self.t) + MK.get_gcrs(t).cartesian.xyz.to(u.au).value
        r, d = (np.radians([float(q[k]) for q in rows]) for k in ("ra_deg", "dec_deg"))
        self.e = np.array([-np.sin(r), np.cos(r), 0 * r])
        self.n = np.cross(np.array([np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)]).T, self.e.T).T
        self.s = np.array([float(q["sigma_arcsec"]) for q in rows])
        self.lt = np.linalg.norm(body(6, self.t) - self.obs, axis=0) / C


def residuals(p, D, t0):
    """measured minus fitted, arcsec east and north"""
    y0 = np.r_[p[:3] * 1e-3, p[3:] * 1e-5]
    te = D.t - D.lt
    X = np.empty((3, len(te)))
    for q in (te >= t0, te < t0):
        if q.any():
            k = np.flatnonzero(q)[np.argsort(abs(te[q] - t0))]
            end = te[k[-1]]
            sol = solve_ivp(rhs, (t0, end + math.copysign(1, end - t0)), y0, "DOP853", t_eval=te[k], rtol=1e-9, atol=1e-12)
            X[:, k] = sol.y[:3]
    z = X + body(6, te) - D.obs
    z = z / np.linalg.norm(z, axis=0)
    return -(z * D.e).sum(0) * ARC, -(z * D.n).sum(0) * ARC


def fit(D, p, t0):
    f = lambda p: np.concatenate(residuals(p, D, t0)) / np.r_[D.s, D.s]
    return least_squares(f, p, x_scale=[1, 1, 1, 3, 3, 3], diff_step=1e-6, xtol=1e-9, ftol=1e-6, max_nfev=12)


def elements(p):
    x, v = p[:3] * 1e-3, p[3:] * 1e-5
    a = 1 / (2 / np.linalg.norm(x) - v @ v / GSAT)
    h = np.cross(x, v)
    e = np.linalg.norm(np.cross(v, h) / GSAT - x / np.linalg.norm(x))
    q = math.radians(23.4392911)
    i = math.degrees(math.acos((h[2] * math.cos(q) - h[1] * math.sin(q)) / np.linalg.norm(h)))
    return a * AU / 1e6, e, i


# epoch (JD TDB) and starting state: position in 0.001 au, velocity in 0.00001 au per day
START = {
    "S/2023 S 7": (2460171.898594, [-44.4994, -30.7321, -76.4818, 45.0909, -68.7134, 9.2646]),
    "S/2023 S 22": (2460172.891984, [-30.6259, 106.5128, 42.1455, -58.2352, -12.4981, 59.8542]),
}


def main():
    rows = list(csv.DictReader(open(sys.argv[1])))
    for moon, (t0, p0) in START.items():
        R = [r for r in rows if r["moon"] == moon]
        D = Data([r for r in R if r["used"] == "yes"])
        s = fit(D, np.array(p0), t0)
        dx, dy = residuals(s.x, D, t0)
        print("\n%s: %d positions, chi2 %.1f for %d degrees of freedom, rms %.2f arcsec per axis" % (
            moon, len(D.t), 2 * s.cost, 2 * len(D.t) - 6, math.sqrt((dx**2 + dy**2).mean() / 2)))
        print("osculating at JD %.2f TDB: a %.2f million km, e %.3f, i %.1f deg (ecliptic)" % ((t0,) + elements(s.x)))
        for r, a, b in zip(D.rows, dx, dy):
            print("  %s  %-26s %+.2f %+.2f" % (r["date_utc"], r["source"], a, b))
        # hold back the 2019-20 CFHT stacks and predict them
        keep = Data([r for r in D.rows if not r["date_utc"].startswith(("2019", "2020"))])
        test = Data([r for r in D.rows if r["date_utc"].startswith(("2019", "2020"))])
        h = fit(keep, s.x, t0)
        dx, dy = residuals(h.x, test, t0)
        print("without the 2019-20 stacks, measured minus predicted:")
        for r, a, b in zip(test.rows, dx, dy):
            print("  %s  %+.2f %+.2f" % (r["date_utc"], a, b))


if __name__ == "__main__":
    main()
