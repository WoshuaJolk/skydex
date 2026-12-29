"""Eclipses of 13 stars in K2 and TESS. Reads targets.csv, downloads the public pixels (about 700 MB in total, kept in
memory), and writes catalog.csv, eclipse_times.csv and folded.csv. Needs numpy, scipy, astropy, requests.
Usage: python3 measure.py            all stars, four at a time (a few minutes)"""
import csv, gzip, io, pathlib, zipfile
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares

HERE = pathlib.Path(__file__).parent
K2 = "https://stpubdata.s3.amazonaws.com/k2/public/target_pixel_files/c{0}/{1}00000/{2}000/ktwo{3}-c{4}_lpd-targ.fits.gz"
CUT = "https://mast.stsci.edu/tesscut/api/v0.1/astrocut"
BAD = (1 << 20) | (1 << 21) | (1 << 14) | (1 << 15) | (1 << 2) | (1 << 5)
mad = lambda a: 1.4826 * np.median(np.abs(a - np.median(a)))


def get(url, **par):
    for attempt in range(3):
        try:
            r = requests.get(url, params=par or None, timeout=120); r.raise_for_status(); return r.content
        except requests.RequestException:
            if attempt == 2: raise


def k2_images(e, part):
    raw = get(K2.format(int(part[1:]), e[:4], e[4:6], e, part[1:]))
    with fits.open(io.BytesIO(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)) as h:
        d = h[1].data; t = d["TIME"].astype(float); F = d["FLUX"].astype(float); q = d["QUALITY"]
    ok = np.isfinite(t) & ((q & BAD) == 0) & np.isfinite(F).any(axis=(1, 2)); t, F = t[ok], np.nan_to_num(F[ok])
    return t + 2454833, F


def k2_flux(e, part):
    t, F = k2_images(e, part); image = np.median(F, 0); return t, F[:, image > .02 * image.max()].sum(1)


def tess_flux(ra, dec, sector):
    z = zipfile.ZipFile(io.BytesIO(get(CUT, ra=ra, dec=dec, y=11, x=11, sector=sector))); best = None
    for n in z.namelist():
        with fits.open(io.BytesIO(z.read(n))) as h:
            d = h[1].data; t = d["TIME"].astype(float); F = d["FLUX"].astype(float); q = d["QUALITY"]
            px, py = WCS(h[2].header).all_world2pix(ra, dec, 0)
        ok = np.isfinite(t) & (q == 0) & np.isfinite(F).all((1, 2)); t, F = t[ok], F[ok]
        if len(t) and (best is None or len(t) > len(best[0])): best = t, F, px, py
    t, F, px, py = best; u, i = np.unique(np.floor(t * 48), return_inverse=True); c = np.bincount(i)   # 30-minute means
    G = np.zeros((len(u), 11, 11)); np.add.at(G, i, F); F = G / c[:, None, None]; t = np.bincount(i, t) / c
    y, x = np.mgrid[:11, :11]; image = np.median(F, 0); ap = np.hypot(x - px, y - py) <= 1.5
    sky = np.median(F[:, (image <= np.percentile(image, 25)) & ~ap], 1); f = F[:, ap].sum(1) - sky * ap.sum()
    k = np.isfinite(f) & (np.abs(sky - np.median(sky)) < 6 * mad(sky) + 1); return t[k] + 2457000, f[k]


def flatten(t, f, w):
    good = np.ones(len(t), bool)
    for _ in range(4):
        near = [good & (np.abs(t - s) < .6 + w / 2) for s in t]
        z = f / np.array([np.median(f[n]) if n.sum() > 8 else np.nan for n in near]) - 1
        k = np.isfinite(z); s = mad(z[k]); good = k & (np.abs(z) < 3 * s)
    k = np.isfinite(z) & (z < 5 * s); return t[k], z[k], s


def blind(t, z, s):
    """Box search from 0.55 to 12 days that is told nothing about the K2 result."""
    y = np.maximum(z, -15 * s); y = y - np.median(y); best = (0, 0)
    for P in 1 / np.arange(1 / 12, 1 / .55, 1 / 540):
        n = max(int(P * 48), 6); b = ((t % P) / P * n).astype(int) % n; q = np.bincount(b, -y, n); c = np.bincount(b, minlength=n)
        for w in (3, 5, 8):
            if w < n:
                a = np.convolve(np.r_[q, q[:w - 1]], np.ones(w), "valid"); k = np.convolve(np.r_[c, c[:w - 1]], np.ones(w), "valid")
                best = max(best, (np.max(np.where(k >= 5, a / np.sqrt(np.maximum(k, 1)), 0)) / s, P))
    return best


def middle(t, z, P, T0, w):
    """Mid-time, error and depth of the deeper eclipse, from a trapezoid fitted to the fold."""
    h = max(w * .35, .0125) / P; v = []
    for q in np.arange(0, 1, .002):
        d = np.abs(((t - T0) / P - q + .5) % 1 - .5) < h; v.append(-np.mean(z[d]) * min(1, d.sum() / 3) if d.sum() >= 2 else 0)
    q = .002 * int(np.argmax(v)); T = T0 + (np.round((np.median(t) - T0) / P - q) + q) * P
    x = (t - T + P / 2) % P - P / 2; k = np.abs(x) < w * 1.2 + .05; off = np.linspace(-.5, .5, 7) / 48
    f = lambda p: (-(np.clip((p[2] / 2 - np.abs(x[k][:, None] + off - p[0])) / (p[3] * p[2] / 2), 0, 1) * p[1]).mean(1) + p[4] - z[k]) / .003
    r = least_squares(f, [0, max(v), w, .6, 0], loss="soft_l1", bounds=([-w, 0, w * .4, .05, -.05], [w, 1, w * 2.2, 1, .05]), x_scale=[.01, .01, .02, .2, .001])
    C = np.linalg.pinv(r.jac.T @ r.jac) * max(1, 2 * r.cost / max(k.sum() - 5, 1)); return T + r.x[0], max(np.sqrt(C[0, 0]), 5e-4), r.x[1]


def star(a):
    e = a["epic"]; P = float(a["period_guess_d"]); T0 = float(a["epoch_guess_bjd"]); w = float(a["width_guess_h"]) / 24; sets = []
    for s in ["K2"] + a["tess_sectors"].split():
        t, f = k2_flux(e, a["k2_part"]) if s == "K2" else tess_flux(float(a["ra_deg"]), float(a["dec_deg"]), s); sets.append((s, *flatten(t, f, w)))
    M = [(s, *middle(t, z, P, T0, w), *(blind(t, z, n) if s != "K2" else ("", ""))) for s, t, z, n in sets]
    t, z = sets[0][1:3]; half = t < np.median(t); m1, m2 = (middle(t[h], z[h], P, T0, w) for h in (half, ~half))
    n = max(round((m2[0] - m1[0]) / P), 1); Pk = (m2[0] - m1[0]) / n; ek = np.hypot(m1[1], m2[1]) / n; T = np.array([m[1] for m in M]); E = np.hypot([m[2] for m in M], .002)
    found = {}
    for p in np.arange(Pk - max(5 * ek, 2e-4), Pk + max(5 * ek, 2e-4), P * P / 210000):    # every cycle count K2 allows
        N = np.round((T - T[0]) / p); A = np.c_[np.ones(len(T)), N] / E[:, None]; c = np.linalg.lstsq(A, (T - T[0]) / E, rcond=None)[0]
        if abs(c[1] - Pk) < max(5 * ek, 2e-4): found[tuple(N)] = (np.sum(((T - T[0] - c[0] - c[1] * N) / E) ** 2), c[1], T[0] + c[0], np.sqrt(np.linalg.inv(A.T @ A)[1, 1]))
    fits_ = sorted(found.values()); chi, Pf, Tf, eP = fits_[0]; ph = lambda t: ((t - Tf) / Pf + .25) % 1 - .25; edges = np.arange(-.25, .7501, .005)
    fold = []
    for lab, S in (("K2", sets[:1]), ("TESS", sets[1:])):
        x = np.concatenate([ph(s[1]) for s in S]); y = np.concatenate([s[2] for s in S]); i = np.digitize(x, edges) - 1
        fold += [(e, lab, f"{edges[k] + .0025:.4f}", f"{100 * np.median(y[i == k]):.3f}") for k in range(200) if (i == k).sum() > 1]
    x = np.concatenate([ph(s[1]) for s in sets[1:]]); y = np.concatenate([s[2] for s in sets[1:]]); h = max(w * .35, .0125) / Pf; far = np.arange(.1, .74, .002)
    v = [-np.mean(y[d]) if (d := np.abs((x - q + .5) % 1 - .5) < h).sum() >= 3 else 0 for q in far]; j = int(np.argmax(v))
    row = dict(epic=e, tic=a["tic"], gaia_dr3=a["gaia_dr3"], ra_deg=a["ra_deg"], dec_deg=a["dec_deg"], gmag=a["gmag"], period_d=f"{Pf:.6f}", period_err_d=f"{eP:.6f}", main_eclipse_bjd_tdb=f"{Tf:.4f}",
               other_periods_allowed=" ".join(f"{q[1]:.6f}" for q in fits_[1:] if q[0] < chi + 9), depth_k2_pct=f"{100 * M[0][3]:.1f}", depth_tess_pct=f"{100 * np.median([m[3] for m in M[1:]]):.1f}",
               second_eclipse_phase=f"{far[j]:.3f}", second_depth_tess_pct=f"{100 * v[j]:.2f}", k2_part=a["k2_part"], tess_sectors=a["tess_sectors"])
    return row, [(e, m[0], f"{m[1]:.4f}", f"{m[2]:.4f}", f"{100 * m[3]:.2f}", *((f"{m[5]:.3f}", f"{m[4]:.0f}") if m[5] else ("", ""))) for m in M], fold


if __name__ == "__main__":
    A = list(csv.DictReader(open(HERE / "targets.csv")))
    with ProcessPoolExecutor(4) as pool: R = list(pool.map(star, A))
    with open(HERE / "catalog.csv", "w", newline="") as f: w = csv.DictWriter(f, R[0][0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(r[0] for r in R)
    for name, head, i in (("eclipse_times", "epic,data,mid_time_bjd_tdb,error_d,depth_pct,blind_period_d,blind_signal_to_noise", 1), ("folded", "epic,telescope,phase,change_pct", 2)):
        with open(HERE / f"{name}.csv", "w") as f: f.write(head + "\n" + "\n".join(",".join(r) for q in R for r in q[i]) + "\n")
    for r in R: print({k: v for k, v in r[0].items() if k in ("epic", "period_d", "period_err_d", "other_periods_allowed", "depth_k2_pct", "depth_tess_pct", "second_eclipse_phase", "second_depth_tess_pct")})
