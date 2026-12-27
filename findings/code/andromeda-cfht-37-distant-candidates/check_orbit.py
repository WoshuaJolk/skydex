#!/usr/bin/env python3
"""Refit AND01 (centaur candidate) and AND02 from the attached positions, then predict each night from the others.

usage: python3 check_orbit.py astrometry_568.psv astrometry_W84.psv
needs: numpy, scipy, astropy (built-in Earth ephemeris, no downloads)

Barycentric two-body orbits. The elements in orbits.csv for AND01 come from a fit that also includes
the pull of the four giant planets, so they differ slightly from the ones printed here.
"""
import sys
import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.time import Time
from scipy.optimize import least_squares

GM = 2.9591220828559e-4 * 1.0013418          # au^3/day^2, Sun + planets
C = 173.1446326846693                        # au/day
AU_KM = 149597870.7
EPS = np.radians(23.4392911)
SITES = {"568": (-155.468876, 19.825252, 4.204), "W84": (-70.80628, -30.16606, 2.207)}
START = {"AND01": (17.7, 1.9, 12.4), "AND02": (38.9, 13.5, 15.6)}   # rough first position, au


def read(paths, name):
    rows = []
    for path in paths:
        head = None
        for line in open(path):
            if line[0] in "#!":
                continue
            cells = [c.strip() for c in line.rstrip("\n").split("|")]
            if cells[0] == "trkSub":
                head = cells
            elif cells[0] == name:
                rows.append(dict(zip(head, cells)))
    rows.sort(key=lambda r: r["obsTime"])
    t = Time([r["obsTime"].rstrip("Z") for r in rows], format="isot", scale="utc")
    num = lambda k: np.array([float(r[k]) for r in rows])
    return t, num("ra"), num("dec"), np.hypot(num("rmsRA"), 0.05), [r["stn"] for r in rows]


def observer(t, stn):
    earth = get_body_barycentric("earth", t.tdb).xyz.to_value("au").T
    lst = np.radians((280.46061837 + 360.98564736629 * (t.utc.jd - 2451545.0)) % 360)
    out = earth.copy()
    for k, s in enumerate(stn):
        lon, lat, h = SITES[s]
        la, f = np.radians(lat), 1 / 298.257
        c = 1 / np.sqrt(np.cos(la) ** 2 + (1 - f) ** 2 * np.sin(la) ** 2)
        rho, z = (6378.137 * c + h) * np.cos(la), (6378.137 * c * (1 - f) ** 2 + h) * np.sin(la)
        a = lst[k] + np.radians(lon)
        out[k] += np.array([rho * np.cos(a), rho * np.sin(a), z]) / AU_KM
    return out


def kepler(s, dt):
    """two-body state at times dt (days) after the epoch of state s"""
    r, v = s[:3], s[3:]
    r0 = np.linalg.norm(r)
    a = 1 / (2 / r0 - v @ v / GM)
    if a <= 0:
        return r + np.outer(dt, v)
    n = np.sqrt(GM / a**3)
    ec, es = 1 - r0 / a, (r @ v) / np.sqrt(GM * a)
    x = n * dt
    for _ in range(50):
        x = x - (x - ec * np.sin(x) + es * (1 - np.cos(x)) - n * dt) / (1 - ec * np.cos(x) + es * np.sin(x))
    f = 1 - a / r0 * (1 - np.cos(x))
    g = dt - (x - np.sin(x)) / n
    return np.outer(f, r) + np.outer(g, v)


def sky(s, t0, t, obs):
    dt = t - t0
    lag = np.zeros(len(t))
    for _ in range(3):
        d = kepler(s, dt - lag) - obs
        lag = np.linalg.norm(d, axis=1) / C
    return np.degrees(np.arctan2(d[:, 1], d[:, 0])) % 360, np.degrees(np.arcsin(d[:, 2] / (lag * C)))


def offsets(s, t0, t, obs, ra, dec):
    a, d = sky(s, t0, t, obs)
    return ((a - ra + 180) % 360 - 180) * np.cos(np.radians(dec)) * 3600, (d - dec) * 3600


def fit(t0, t, obs, ra, dec, sig, s0):
    f = lambda s: np.concatenate([o / sig for o in offsets(s, t0, t, obs, ra, dec)])
    return least_squares(f, s0, x_scale=np.r_[np.ones(3), np.full(3, 1e-3)], xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=400)


def elements(s):
    rot = np.array([[1, 0, 0], [0, np.cos(EPS), np.sin(EPS)], [0, -np.sin(EPS), np.cos(EPS)]])
    r, v = rot @ s[:3], rot @ s[3:]
    h = np.cross(r, v)
    e = np.cross(v, h) / GM - r / np.linalg.norm(r)
    a = 1 / (2 / np.linalg.norm(r) - v @ v / GM)
    node = np.degrees(np.arctan2(h[0], -h[1])) % 360
    m = np.array([-h[1], h[0], 0])
    peri = np.degrees(np.arctan2(np.cross(m, e) @ h / np.linalg.norm(h), m @ e)) % 360
    return a, np.linalg.norm(e), np.degrees(np.arccos(h[2] / np.linalg.norm(h))), node, peri


def start(name, t0, t, obs, ra, dec, sig):
    """rough state: the listed position, plus the velocity that best follows the first weeks"""
    r = np.array(START[name])
    k = t < t[0] + 80
    best = None
    for speed in np.linspace(-0.6, 0.6, 7):
        vc = np.sqrt(GM / np.linalg.norm(r)) * speed * r / np.linalg.norm(r)
        q = fit(t0, t[k], obs[k], ra[k], dec[k], sig[k], np.r_[r, vc + np.cross([0, -0.4, 0.92], r) / np.linalg.norm(r) * np.sqrt(GM / np.linalg.norm(r))])
        if best is None or q.cost < best.cost:
            best = q
    return best.x


def main(paths):
    for name in START:
        t, ra, dec, sig, stn = read(paths, name)
        obs, tdb = observer(t, stn), t.tdb.mjd
        night = np.floor(t.utc.mjd - 0.2).astype(int)
        t0 = tdb[0] + 40
        s = start(name, t0, tdb, obs, ra, dec, sig)
        for years in (2, 5, 20):                       # lengthen the arc step by step
            k = tdb < tdb[0] + years * 365.25
            s = fit(t0, tdb[k], obs[k], ra[k], dec[k], sig[k], s).x
        q = fit(t0, tdb, obs, ra, dec, sig, s)
        dx, dy = offsets(q.x, t0, tdb, obs, ra, dec)
        a, e, i, node, peri = elements(q.x)
        print(f"{name}: {len(t)} positions, {len(set(night))} nights, {(tdb[-1] - tdb[0]) / 365.25:.2f} years")
        print(f"  a {a:.3f} au  e {e:.4f}  i {i:.3f}  node {node:.2f}  peri {peri:.2f}  q {a * (1 - e):.2f} au (barycentric)")
        print(f"  chi2 {2 * q.cost:.1f} for {2 * len(t) - 6} degrees of freedom, rms {np.sqrt(np.mean(np.r_[dx, dy] ** 2)):.3f} arcsec per axis")
        print("  each night predicted from the others (arcsec):")
        for n in sorted(set(night)):
            k = night != n
            p = fit(t0, tdb[k], obs[k], ra[k], dec[k], sig[k], q.x)
            u, w = offsets(p.x, t0, tdb[~k], obs[~k], ra[~k], dec[~k])
            print(f"    {t[~k][0].utc.isot[:10]}  {len(u)} positions  mean miss {np.hypot(u.mean(), w.mean()):.2f}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["astrometry_568.psv", "astrometry_W84.psv"])
