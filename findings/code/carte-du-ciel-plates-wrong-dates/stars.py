"""Reads the catalogues and finds every star of the old plates in Gaia DR3."""
import csv, glob, gzip, os
import numpy as np
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.environ.get("DATA", os.path.join(HERE, "data")); path = lambda n: os.path.join(DATA, n)
wrap = lambda z: (z + 180) % 360 - 180; cosd = lambda x: np.cos(np.radians(x)); MAS = 3.6e6


def xyz(r, d): r, d = np.radians(r), np.radians(d); return np.c_[np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)]


def cached(name, make):
    f = path(name + ".npz")
    if not os.path.exists(f): np.savez(f, **make())
    z = np.load(f); return {k: z[k] for k in z.files}


def _lines(pattern):
    for f in sorted(glob.glob(path(pattern))): yield from gzip.open(f, "rt", encoding="latin1")


def _gaia():
    R = np.concatenate([np.array(gzip.open(f, "rt").read().split("\n", 1)[1].replace("\n", ",").rstrip(",").split(","), float).reshape(-1, 5) for f in sorted(glob.glob(path("gaia/*.csv.gz")))]); return dict(ra=R[:, 0], de=R[:, 1], pr=R[:, 2], pd=R[:, 3], mag=R[:, 4])


def _ac():
    R = np.fromiter(((15 * (int(l[0:2]) + int(l[3:5]) / 60 + float(l[6:12]) / 3600), (-1 if l[13] == "-" else 1) * (int(l[14:16]) + int(l[17:19]) / 60 + float(l[20:25]) / 3600), float(l[32:40]), int(l[41:43])) for l in _lines("ac/*.dat.gz")), dtype=np.dtype((float, 4)))
    return dict(ra=R[:, 0], de=R[:, 1], ep=R[:, 2], num=R[:, 3].astype(int))


def _roeser():
    """B1950 places of the plates' own dates, turned to J2000 (ICRS); small errors of this step don't matter, because every plate gets its own offset and scale"""
    import astropy.units as u
    from astropy.coordinates import FK4, ICRS, SkyCoord
    from astropy.time import Time
    R = np.fromiter(((k, int(l[0:2]), int(l[2:5]), (int(l[12:14]) + int(l[15:17]) / 60 + float(l[18:24]) / 3600) * 15, (-1 if l[24] == "-" else 1) * (int(l[25:27]) + int(l[28:30]) / 60 + float(l[31:36]) / 3600), float(l[36:43])) for k in range(1, 6) for l in _lines(f"roeser/f{k}.gz")), dtype=np.dtype((float, 6))); ra, de = R[:, 3].copy(), R[:, 4].copy()
    for y in np.unique(np.floor(R[:, 5])):
        k = np.floor(R[:, 5]) == y; c = SkyCoord(R[k, 3] * u.deg, R[k, 4] * u.deg, frame=FK4(equinox="B1950", obstime=Time(y + .5, format="byear"))).transform_to(ICRS()); ra[k], de[k] = c.ra.deg, c.dec.deg
    return dict(ra=ra, de=de, ep=R[:, 5], tab=R[:, 0].astype(int), zone=R[:, 1].astype(int), plate=R[:, 2].astype(int))


def strasbourg():
    """the date of every plate in the older version of the zones -2 to +31: {(table, zone, plate): date}"""
    D = {(k, int(l[0:2]), int(l[2:5])): "%.2f" % float(l[36:43]) for k, f in ((2, "f05-11"), (3, "f11-17"), (4, "f18-24"), (5, "f25-31")) for l in _lines(f"strasbourg/{f}.gz")}
    D.update({(1, int(l[0:3]), abs(int(l[3:7]))): "%.2f" % (1800 + int(l[31:36]) / 100) for l in _lines("strasbourg/catalog.gz")}); return D


def _tycho():
    R = np.fromiter(((float(a[2]), float(a[3]), float(a[4]), float(a[5])) for a in (l.split("|") for l in _lines("tycho/*.gz")) if a[2].strip()), dtype=np.dtype((float, 4))); return dict(ra=R[:, 0], de=R[:, 1], pr=R[:, 2], pd=R[:, 3])


GAIA = cached("gaia", _gaia)


def find(s, near):
    """index of the Gaia star at the listed date (-1: none); a star may be off by `near` arcsec, or by 20 years of its own motion"""
    out = np.full(len(s["ra"]), -1); g = GAIA
    for e in np.arange(1885, 2005, 5):
        k = np.where((s["ep"] >= e) & (s["ep"] < e + 5))[0]
        if not len(k): continue
        T = s["ep"][k].mean() - 2016; t = cKDTree(xyz(g["ra"] + g["pr"] * T / MAS / cosd(g["de"]), g["de"] + g["pd"] * T / MAS)); _, i = t.query(xyz(s["ra"][k], s["de"][k]), k=2, workers=2); best = np.full(len(k), 1e9); at = np.full(len(k), -1)
        for j in i.T:
            dt = s["ep"][k] - 2016; r = np.hypot(wrap(s["ra"][k] - g["ra"][j] - g["pr"][j] * dt / MAS / cosd(g["de"][j])) * cosd(s["de"][k]), s["de"][k] - g["de"][j] - g["pd"][j] * dt / MAS) * 3600; u = (r < best) & (r < np.maximum(near, np.hypot(g["pr"][j], g["pd"][j]) * .02)); best[u] = r[u]; at[u] = j[u]
        out[k] = at
    return dict(i=out)


AC = cached("ac", _ac); AC["i"] = cached("ac_in_gaia", lambda: find(AC, 3.))["i"]; ROESER = cached("roeser", _roeser); ROESER["i"] = cached("roeser_in_gaia", lambda: find(ROESER, 5.))["i"]
TYCHO = cached("tycho", _tycho); TYCHO["i"] = cached("tycho_in_gaia", lambda: find(dict(TYCHO, ep=np.full(len(TYCHO["ra"]), 2000.)), 1.))["i"]
