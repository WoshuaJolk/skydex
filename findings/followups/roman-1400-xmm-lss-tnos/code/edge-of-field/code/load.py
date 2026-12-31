"""Merge the reduced catalogues of one RA range into one table, on one tangent plane, aligned on stationary sources.
usage: load.py <cat dir> <out.npz> <ra_min> <ra_max>
Positions x (east), y (north) in arcsec about (35.65, -4.85) deg; t in days (UTC) after MJD 61397.0 at mid-exposure.
The range is cut on each source's own RA, so a development table never contains search-set sources."""
import json
import sys
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq
from scipy.spatial import cKDTree

RA0, DE0, MJD0 = 35.65, -4.85, 61397.0
EPOCHS = ["61F087", "61F146", "62F087", "62F146", "72F129", "72F106", "73F129", "73F106", "63F146", "75F213", "76F213"]
ZN = np.load(Path(__file__).resolve().parent.parent / "zone.npz")


def grid(name, ra, de):
    """value of a map of zone.npz at the places given (cells of 0.01 deg)"""
    i, j = np.round((ra - ZN["ra"][0]) / .01).astype(int), np.round((de - ZN["de"][0]) / .01).astype(int); M = ZN[name]; ok = (i >= 0) & (i < M.shape[0]) & (j >= 0) & (j < M.shape[1])
    return np.where(ok, M[np.clip(i, 0, M.shape[0] - 1), np.clip(j, 0, M.shape[1] - 1)], False)


def tan(ra, de):
    a, d, d0 = np.radians(ra - RA0), np.radians(de), np.radians(DE0)
    c = np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(a)
    k = 206264.80624709636 / c
    return k * np.cos(d) * np.sin(a), k * (np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(a))


def mjd(s):
    return (np.datetime64(s[:23], "ms") - np.datetime64("1858-11-17T00:00:00", "ms")).astype(float) / 86400000.0


def main(cat, out, lo, hi):
    cols = ["x_psf", "y_psf", "ra_psf", "dec_psf", "ra_psf_err", "dec_psf_err", "psf_flux", "psf_flux_err", "semimajor", "sharpness", "warning_flags", "psf_gof", "label"]
    parts, exps = [], []
    for f in [Path(q) for q in json.load(open(cat))]:
        m = {k.decode(): v.decode() for k, v in pq.read_schema(f).metadata.items() if k.startswith(b"roman.meta")}
        g = lambda k: m["roman.meta." + k]
        poly = np.array(g("wcsinfo.s_region").split()[2:], float).reshape(-1, 2)
        if poly[:, 0].max() < lo or poly[:, 0].min() > hi:
            continue
        t = pq.read_table(f, columns=cols)
        d = {c: t[c].to_numpy(zero_copy_only=False) for c in cols}
        ok = (d["ra_psf"] >= lo) & (d["ra_psf"] < hi) & np.isfinite(d["dec_psf"]) & (d["psf_flux"] > 0) & (d["psf_flux_err"] > 0) & grid("W", np.nan_to_num(d["ra_psf"]), np.nan_to_num(d["dec_psf"])).astype(bool)
        if not ok.any():
            continue
        t0, t1 = mjd(g("exposure.start_time")), mjd(g("exposure.end_time"))
        exps.append(dict(file=f.stem, epoch=EPOCHS.index(g("observation.pass") + g("instrument.optical_element")),
                         det=int(g("instrument.detector")[3:]), visit=int(g("observation.visit")), exp=int(g("observation.exposure")),
                         t=(t0 + t1) / 2 - MJD0, dt=t1 - t0, poly=poly.tolist(), quality=g("exposure.engineering_quality")))
        p = {c: d[c][ok].astype(np.float64 if c in ("ra_psf", "dec_psf") else np.int64 if "flags" in c or c == "label" else np.float32) for c in cols}
        p["img"] = np.full(ok.sum(), len(exps) - 1, np.int32)
        parts.append(p)
    T = {c: np.concatenate([p[c] for p in parts]) for c in parts[0]}
    T["x"], T["y"] = tan(T.pop("ra_psf"), T.pop("dec_psf"))
    ep = np.array([e["epoch"] for e in exps])
    T["ep"], T["t"] = ep[T["img"]].astype(np.int8), np.array([e["t"] for e in exps])[T["img"]]
    # alignment: point-like, S/N > 20; offsets of each image from the mean of the other epochs, three rounds
    good = np.where((T["psf_flux"] > 20 * T["psf_flux_err"]) & (np.abs(T["psf_gof"]) < 3))[0]
    off = np.zeros((len(exps), 2))
    for it in range(3):
        xy = np.c_[T["x"][good], T["y"][good]] - off[T["img"][good]]
        res, img = [], []
        for e in np.unique(T["ep"]):
            a, b = T["ep"][good] == e, T["ep"][good] != e
            if not a.any() or not b.any():
                continue
            dist, j = cKDTree(xy[b]).query(xy[a], k=6, distance_upper_bound=0.08)
            jj = np.where(np.isfinite(dist), j, 0)
            w = np.isfinite(dist)[..., None]
            n = w.sum(1)
            mean = (xy[b][jj] * w).sum(1) / np.maximum(n, 1)
            k = n[:, 0] >= 2
            res.append((xy[a] - mean)[k]); img.append(T["img"][good][a][k])
        res, img = np.concatenate(res), np.concatenate(img)
        o = np.argsort(img, kind="stable"); res, img = res[o], img[o]
        s = np.searchsorted(img, np.arange(len(exps) + 1))
        nst, scat = np.diff(s), np.full((len(exps), 2), np.nan)
        for i in range(len(exps)):
            if nst[i] >= 8:
                r = res[s[i]:s[i + 1]]; med = np.median(r, 0)
                off[i] += med; scat[i] = 1.4826 * np.median(abs(r - med), 0)
        print("round", it, "stars per image", int(np.median(nst)), "images without offset", int((nst < 8).sum()), "median |offset| mas",
              np.round(1000 * np.median(abs(off), 0), 1), "max", np.round(1000 * abs(off).max(0), 1), "scatter mas", np.round(1000 * np.nanmedian(scat, 0), 1), flush=True)
    T["x"] -= off[T["img"], 0]; T["y"] -= off[T["img"], 1]
    for i, e in enumerate(exps):
        e["off_mas"] = (1000 * off[i]).round(2).tolist(); e["nstar"] = int(nst[i])
    np.savez(out, **T)
    json.dump(exps, open(str(out).replace(".npz", "_exp.json"), "w"))
    print(len(exps), "images", len(T["x"]), "detections; per epoch", np.bincount(ep, minlength=len(EPOCHS)), "quality", {e["quality"] for e in exps})


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
