#!/usr/bin/env python3
"""Read the public NICER and RXTE photons of Swift J1922.7-1716 and move them to the solar-system barycentre.

Written without the finding's reader or barycentre code. Differences on purpose: JPL DE440 instead of DE421
(pip package naif-de440), the diurnal term of TDB kept, and the spacecraft orbit interpolated in all three axes.

    python3 photons.py CACHE_FOLDER          downloads about 90 MB from the HEASARC bucket on AWS, writes nicer.npz and rxte.npz
"""
import gzip, io, re, sys, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import erfa
import numpy as np
from astropy.io import fits
from jplephem.spk import SPK
from scipy.interpolate import CubicSpline

BUCKET = "https://nasa-heasarc.s3.amazonaws.com/"
STAR = (290.65415, -17.28363)            # Swift/UVOT, GCN 12522
C = 299792.458
AU = 149597870.7


def listing(prefix):
    ns, dirs, files, token = {"a": "http://s3.amazonaws.com/doc/2006-03-01/"}, [], [], None
    while True:
        q = {"list-type": "2", "prefix": prefix, "delimiter": "/", "max-keys": "1000"}
        if token:
            q["continuation-token"] = token
        x = ET.fromstring(urllib.request.urlopen(BUCKET + "?" + urllib.parse.urlencode(q), timeout=60).read())
        dirs += [e.find("a:Prefix", ns).text for e in x.findall("a:CommonPrefixes", ns)]
        files += [e.find("a:Key", ns).text for e in x.findall("a:Contents", ns)]
        token = x.findtext("a:NextContinuationToken", namespaces=ns)
        if not token:
            return dirs, files


def fetch(key, cache):
    path = cache / key.replace("/", "_")
    if not path.exists():
        data = urllib.request.urlopen(BUCKET + key, timeout=600).read()
        path.write_bytes(data)
    raw = path.read_bytes()
    return fits.open(io.BytesIO(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw))


_kernel = None


def kernel():
    global _kernel
    if _kernel is None:
        import naif_de440
        _kernel = SPK.open(naif_de440.de440)
    return _kernel


def unit(ra, dec):
    a, d = np.radians([ra, dec])
    return np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])


class Bary:
    """Barycentre correction for one observation. Times are TT seconds since the mission's reference MJD (day + fraction)."""

    def __init__(self, t0, t1, refday, reffrac, t_orb, xyz_km):
        self.refday, self.reffrac = refday, reffrac
        k = np.unique(t_orb, return_index=True)[1]
        self.orb = CubicSpline(t_orb[k], xyz_km[k])
        self.span = t_orb[k][[0, -1]]
        g = np.arange(t0 - 7200, t1 + 7200 + 600, 600.0)
        day, frac = 2400000.5 + refday, reffrac + g / 86400
        tdb_tt = np.array([erfa.dtdb(day, q, 0.0, 0.0, 0.0, 0.0) for q in frac])
        jd2 = frac + tdb_tt / 86400
        K = kernel()
        emb, vemb = K[0, 3].compute_and_differentiate(day, jd2)
        ear, vear = K[3, 399].compute_and_differentiate(day, jd2)
        sun = K[0, 10].compute(day, jd2)
        self.earth, self.vel = CubicSpline(g, (emb + ear).T), CubicSpline(g, ((vemb + vear) / 86400).T)
        self.sun, self.dt = CubicSpline(g, sun.T), CubicSpline(g, tdb_tt)

    def __call__(self, t, star=STAR):
        """Seconds to add to TT to get TDB at the barycentre."""
        n = unit(*star)
        r, e = self.orb(t), self.earth(t)
        s = e + r - self.sun(t)
        dist = np.linalg.norm(s, axis=1)
        roemer = (e + r) @ n / C
        einstein = self.dt(t) + np.einsum("ij,ij->i", self.vel(t), r) / C ** 2
        shapiro = 9.8509819e-6 * np.log(1 + (s @ n) / dist)
        return roemer + einstein + shapiro

    def lever(self, t):
        """Earth + spacecraft position in light-seconds, for moving the star a little without a new correction."""
        return (self.earth(t) + self.orb(t)) / C


def mission_ref(h):
    if "MJDREFI" in h:
        return float(h["MJDREFI"]), float(h["MJDREFF"])
    v = float(h["MJDREF"])
    return np.floor(v), v - np.floor(v)


def corrected(t, bary, step=1.0):
    """Correction on a 1 s grid, then linear between: the error stays below 0.01 microseconds."""
    g = np.arange(np.floor(t.min()) - 1, t.max() + 2, step)
    g = np.clip(g, *bary.span)
    return np.interp(t, g, bary(g)), np.stack([np.interp(t, g, v) for v in bary.lever(g).T], 1).astype(np.float32)


def one_nicer(path, cache):
    obs = path.rstrip("/").split("/")[-1]
    with fetch(f"{path}xti/event_cl/ni{obs}_0mpu7_cl.evt.gz", cache) as h:
        ev, hd = h["EVENTS"].data, h["EVENTS"].header
        if ev is None or len(ev) == 0:
            return obs, None
        zero = float(hd.get("TIMEZERO", 0))
        t, pi, det = np.array(ev["TIME"], float) + zero, np.array(ev["PI"], np.int32), np.array(ev["DET_ID"], np.int16)
        gti = np.stack([h["GTI"].data["START"], h["GTI"].data["STOP"]], 1).astype(float) + float(h["GTI"].header.get("TIMEZERO", zero))
        ref = mission_ref(hd)
    with fetch(f"{path}auxil/ni{obs}.orb.gz", cache) as h:
        o = next(x for x in h[1:] if x.name.upper().startswith("ORBIT"))
        d, zo = o.data, float(o.header.get("TIMEZERO", 0))
        to = np.array(d["TIME"], float) + zo
        names = [c.upper() for c in d.names]
        xyz = np.stack([d["X"], d["Y"], d["Z"]], 1).astype(float) if "X" in names else np.array(d["POSITION"], float)
    if np.median(np.linalg.norm(xyz, axis=1)) > 1e6:
        xyz = xyz / 1000
    k = np.argsort(t, kind="stable")
    t, pi, det = t[k], pi[k], det[k]
    B = Bary(t[0], t[-1], *ref, to, xyz)
    corr, lever = corrected(t, B)
    return obs, dict(t=t, corr=corr, lever=lever, pi=pi, det=det, gti=gti, ref=ref, zero=(zero, zo))


def nicer(cache):
    paths = []
    for month in ("2024_02", "2024_03", "2024_04", "2024_05", "2024_06"):
        paths += [p for p in listing(f"nicer/data/obs/{month}/")[0] if re.search(r"/(6204180|7204180)\d{3}/$", p)]
    kernel()
    with ThreadPoolExecutor(4) as ex:
        got = list(ex.map(lambda p: one_nicer(p, cache), paths))
    print(len(paths), "NICER observations; without events:", [o for o, e in got if e is None])
    got = sorted([g for g in got if g[1]], key=lambda g: g[1]["t"][0])
    print("reference times and TIMEZERO (events, orbit):", {(g[1]["ref"], g[1]["zero"]) for g in got})
    cat = lambda name: np.concatenate([g[1][name] for g in got])
    np.savez(cache / "nicer.npz", t=cat("t"), corr=cat("corr"), lever=cat("lever"), pi=cat("pi"), det=cat("det"), gti=cat("gti"),
             obs=np.repeat([int(g[0]) for g in got], [len(g[1]["t"]) for g in got]),
             gobs=np.repeat([int(g[0]) for g in got], [len(g[1]["gti"]) for g in got]), ref=got[0][1]["ref"])


def rxte(cache):
    base = "xte/data/archive/AO10/P91430/91430-01-02-00/"
    with fetch(base + "orbit/FPorbit_Day4311", cache) as h:
        o = h[1]
        low = {c.lower(): c for c in o.data.names}
        to = np.array(o.data[low["time"]], float)
        xyz = np.stack([o.data[low[c]] for c in "xyz"], 1).astype(float) / 1000
    out = {}
    for k, name in enumerate(("SE7_1633f050-1633fe33.evt.gz", "SE7_16340680-163407d1.evt.gz")):
        with fetch(base + "pca/" + name, cache) as h:
            e = h["XTE_SE"]
            col = {c.lower(): c for c in e.data.names}
            t = np.array(e.data[col["time"]], float) + float(e.header["TIMEZERO"])
            ref = mission_ref(e.header)
            print("RXTE", name, len(t), "events,", round(t[-1] - t[0]), "s, mode", e.header.get("DATAMODE"), "reference", ref, "columns", e.data.names)
            B = Bary(t.min(), t.max(), *ref, to, xyz)
            corr, lever = corrected(t, B)
            out |= {f"t{k}": t, f"corr{k}": corr, f"lever{k}": lever, f"pha{k}": np.array(e.data[col["pha"]], int), f"pcu{k}": np.array(e.data[col["pcuid"]], int)}
    np.savez(cache / "rxte.npz", ref=ref, **out)


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=True)
    nicer(folder)
    rxte(folder)
