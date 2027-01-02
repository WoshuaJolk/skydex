"""Shared readers and sky geometry. WFPDB epochs are Julian years of the exposure start (UT)."""
import csv, json, os, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "..", "data"); OUT = os.path.join(HERE, "..", "results")
os.makedirs(OUT, exist_ok=True)
SITE = {"ESO100": (-70.73, -29.256666), "SID124": (149.07, -31.273333)}     # east longitude, latitude as in wfpdb.archives
SHIFTS = np.arange(-3, 4); SIDEREAL = 0.99726957


def read(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f: return list(csv.DictReader(f))


def num(x): return float(x) if x not in ("", None) else np.nan


def plates(inst):
    """dict of arrays; mjd is the listed start"""
    R = read("wfpdb_eso100.csv" if inst == "ESO100" else "wfpdb_sid124.csv"); P = dict(id=np.array([r["wfpdbid"].split()[-1] for r in R]), inst=inst)
    P["n"] = np.array([int(re.match(r"\d+", i).group()) for i in P["id"]])
    for k, c in (("ra", "raj2000"), ("de", "dej2000"), ("epoch", "epoch"), ("exp", "exptime")): P[k] = np.array([num(r[c]) for r in R])
    for k in ("object", "method", "waveband", "filter", "emulsion", "notes", "quality"): P[k] = np.array([r[k] or "" for r in R])
    P["mjd"] = 51544.5 + (P["epoch"] - 2000) * 365.25; P["hour"] = (P["mjd"] % 1) * 24; P["day"] = P["exp"] / 86400
    P["h1"] = np.where(P["hour"] < 12, 1., 0.)          # days to add under H1 (whole days)
    return P


_G = None


def sun_moon(mjd):
    """apparent RA, Dec (deg) of Sun and Moon, lit fraction, Moon distance (km): cubic interpolation of a 2-hour grid (error well below 1 arcmin)"""
    global _G
    if _G is None:
        f = os.path.join(HERE, "..", "cache", "sunmoon.npz")
        if not os.path.exists(f):
            from astropy.time import Time; from astropy.coordinates import get_body, TETE; import astropy.units as u
            g = np.arange(41300, 49750, 1 / 12); t = Time(g, format="mjd"); xyz = [get_body(b, t).transform_to(TETE(obstime=t)).cartesian.xyz.to(u.km).value for b in ("sun", "moon")]; os.makedirs(os.path.dirname(f), exist_ok=True); np.savez(f, g=g, sun=xyz[0], moon=xyz[1])
        from scipy.interpolate import CubicSpline
        z = np.load(f); _G = [CubicSpline(z["g"], z[k], axis=1) for k in ("sun", "moon")]
    s, m = (c(mjd) for c in _G); rs, rm = (np.linalg.norm(v, axis=0) for v in (s, m)); el = (s * m).sum(0) / rs / rm
    ang = lambda v, r: (np.degrees(np.arctan2(v[1], v[0])) % 360, np.degrees(np.arcsin(v[2] / r)))
    return *ang(s, rs), *ang(m, rm), (1 - el) / 2, rm


def lst(mjd, lon): return (280.46061837 + 360.98564736629 * (mjd - 51544.5) + lon) % 360


def altitude(ra, de, mjd, site, dist=None):
    lon, lat = SITE[site]; h = np.radians(lst(mjd, lon) - ra); d = np.radians(de); p = np.radians(lat)
    a = np.degrees(np.arcsin(np.sin(p) * np.sin(d) + np.cos(p) * np.cos(d) * np.cos(h)))
    return a if dist is None else a - np.degrees(np.arcsin(6378 / dist)) * np.cos(np.radians(a))


def save(name, obj):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f: json.dump(obj, f, indent=1, default=lambda v: v.item())


def write(name, rows, cols=None):
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols or list(rows[0]) if rows else cols); w.writeheader(); w.writerows(rows)
