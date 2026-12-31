"""One orbit around Jupiter through the places of places.csv: only the page's eleven, only 2017 and 2018, without 2003, without 2009, and all.
Usage: python3 orbit_fit.py places.csv        Needs numpy, scipy, jplephem and naif-de440 (JPL's planets, DE440).
Forces: Jupiter with its flattening and its four large moons as one term; the Sun, Saturn and Uranus as points. A program of our own; the term for Jupiter's flattening and large moons follows the page's moon_fit.py."""
import csv, datetime, math, sys
import numpy as np
from jplephem.spk import SPK
from naif_de440 import de440
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares

K = SPK.open(de440); AU, C, ARC = 149597870.7, 173.1446327, 206264.806; F = 86400.0 ** 2 / AU ** 3
GSUN, GJ, GSAT, GURA = 132712440041.279419 * F, 126712764.1 * F, 37940584.8418 * F, 5794556.4 * F
# flattening of Jupiter, and half of m a^2 of Io, Europa, Ganymede and Callisto (a in million km), in au^2
QJ = (0.0146966 * 0.071492 ** 2 + 0.5 * (4.704e-5 * 0.4218 ** 2 + 2.528e-5 * 0.6711 ** 2 + 7.805e-5 * 1.0704 ** 2 + 5.667e-5 * 1.8827 ** 2)) / 149.5979 ** 2
a, d = math.radians(268.057), math.radians(64.495); POLE = np.array([math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)])
G = np.arange(2451400.0, 2461600.0, 2.0); J = K[0, 5].compute(G) / AU; JUP = CubicSpline(G, J.T)
PULL = [(g, CubicSpline(G, (K[0, b].compute(G) / AU - J).T)) for g, b in ((GSUN, 10), (GSAT, 6), (GURA, 7))]
SITE = {"T14": (19.8253, 204.5311, 4204), "W84": (-30.1691, 289.1935, 2215), "807": (-30.1691, 289.1935, 2215), "568": (19.8261, 204.528, 4180)}
T0 = 2457900.5; SC = np.array([1e-2] * 3 + [1e-4] * 3)
START = np.array([0.0908358721, -0.117799214, -0.0106451001, -0.000870202805, -0.00102776517, -0.000277924029])          # au and au/day at T0, seen from Jupiter, axes of the equator of 2000


def force(t, y):
    x, v = y[:3], y[3:]; r2 = x @ x; r = math.sqrt(r2); w = x @ POLE
    f = -GJ * x / r ** 3 + 1.5 * GJ * QJ / r ** 5 * (x * (5 * w * w / r2 - 1) - 2 * w * POLE)
    for g, s in PULL:
        p = s(t); q = p - x; f = f + g * (q / (q @ q) ** 1.5 - p / (p @ p) ** 1.5)
    return np.concatenate([v, f])


def tdb(jd): return jd + (64.184 + sum(jd > x for x in (2453736.5, 2454832.5, 2456109.5, 2457204.5, 2457754.5))) / 86400


def observer(jd, station):
    t = tdb(jd); e = (K[0, 3].compute(t) + K[3, 399].compute(t)) / AU; la, lo, h = SITE[station]
    th = math.radians((280.46061837 + 360.98564736629 * (jd - 2451545) + lo - 0.0128 * (jd - 2451545) / 365.25) % 360); la = math.radians(la)
    return e + 4.26352e-5 * (1 + h / 6.378e6) * np.array([math.cos(la) * math.cos(th), math.cos(la) * math.sin(th), math.sin(la)])


def directions(y, jd, O):
    t = np.array([tdb(x) for x in jd]); lt = np.linalg.norm(JUP(t) - O, axis=1) / C; sol = {}
    for up in (True, False):
        if ((t >= T0) == up).any():
            sol[up] = solve_ivp(force, (T0, t.max() + 1 if up else t.min() - 1), y, "DOP853", dense_output=True, rtol=1e-9, atol=1e-13).sol
    for _ in range(3):
        te = t - lt; X = np.array([sol[q](x)[:3] if (q := bool(t[i] >= T0)) in sol else None for i, x in enumerate(te)]); z = X + JUP(te) - O; lt = np.linalg.norm(z, axis=1) / C
    return z / np.linalg.norm(z, axis=1)[:, None]


def elements(y):
    h = np.linalg.norm(y[:3]); al = 2 / h - y[3:] @ y[3:] / GJ; L = np.cross(y[:3], y[3:]); ob = math.radians(23.43928)
    ev = np.cross(y[3:], L) / GJ - y[:3] / h; tilt = math.degrees(math.acos((math.cos(ob) * L[2] - math.sin(ob) * L[1]) / np.linalg.norm(L)))
    return "a %.2f million km, e %.3f, i %.1f deg (ecliptic)" % (AU / al / 1e6, np.linalg.norm(ev), tilt)


R = [r for r in csv.DictReader(open(sys.argv[1])) if r["used"] == "yes"]; jd = np.array([float(r["jd_utc"]) for r in R]); O = np.array([observer(x, r["station"]) for x, r in zip(jd, R)])
ra, de = (np.radians([float(r[k]) for r in R]) for k in ("ra_deg", "dec_deg")); sg = np.array([float(r["sigma_arcsec"]) for r in R]); n = len(R)
U = np.stack([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)], 1); E = np.stack([-np.sin(ra), np.cos(ra), 0 * ra], 1); N = np.cross(U, E); year = np.array([r["night"][:4] for r in R])


def miss(p, k):
    z = directions(p * SC, jd[k], O[k]); return np.concatenate([-(z * E[k]).sum(1), -(z * N[k]).sum(1)]) * ARC


own = np.array([r["source"].startswith("measured here") for r in R])
for name, k in (("only the page's eleven places", np.where(~own)[0]), ("only 2017 and 2018", np.where(year > "2010")[0]), ("without 2003", np.where(year != "2003")[0]), ("without 2009", np.where(year != "2009")[0]), ("all places", np.arange(n))):
    s = least_squares(lambda p: miss(p, k) / np.tile(sg[k], 2), START / SC, method="lm", max_nfev=200); m = miss(s.x, np.arange(n))
    print("\n%s: chi-squared %.1f for %d free" % (name, 2 * s.cost, 2 * len(k) - 6))
    out = np.array([i for i in range(n) if i not in k], int)
    if len(out):
        L = np.linalg.cholesky(np.linalg.inv(s.jac.T @ s.jac)); g = np.random.default_rng(3); v = np.std([miss(s.x + L @ g.normal(size=6), np.arange(n)) - m for _ in range(40)], 0)
    for i, r in enumerate(R): print("  %-17s %+6.2f %+6.2f arcsec east, north%s" % (r["night"], m[i], m[i + n], "" if i in k else "   not in the fit; good to %.2f and %.2f" % (v[i], v[i + n])))
print("\norbit from all places: on JD 2457836.5", elements(solve_ivp(force, (T0, 2457836.5), s.x * SC, "DOP853", rtol=1e-9, atol=1e-13).y[:, -1]), "| on JD 2457900.5", elements(s.x * SC))
L = np.linalg.cholesky(np.linalg.inv(s.jac.T @ s.jac)); g = np.random.default_rng(3); t = np.array([2461442.916667, 2461443.916667, 2461472.916667]); o = np.array([observer(x, "568") for x in t]); z = directions(s.x * SC, t, o)
w = np.sqrt(np.mean([((directions((s.x + L @ g.normal(size=6)) * SC, t, o) - z) ** 2).sum(1) for _ in range(40)], 0)) * ARC
for i, x in enumerate(t): print((datetime.datetime(2000, 1, 1, 12) + datetime.timedelta(days=x - 2451545)).strftime("%Y-%m-%d %H:%M UTC, from Mauna Kea:"), "%.5f %+.5f" % (math.degrees(math.atan2(z[i, 1], z[i, 0])) % 360, math.degrees(math.asin(z[i, 2]))), "good to %.2f arcsec" % w[i])
