"""Where on the sky is the light lost? Image before and after the dips minus image during the dips; a round spot of fixed width is fitted.
Usage: python3 dip_positions.py CUTOUT_FOLDER      writes dip_positions.csv (offset from the star in pixels of 21 arcsec)"""
import csv, glob, io, os, re, sys, warnings, zipfile
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda n: list(csv.DictReader(open(os.path.join(HERE, n))))
out = []
for r in read("stars.csv"):
    k, ra, dec, P, T0, L = r["star"][4:], *[float(r[c]) for c in ("ra", "dec", "period_d", "dip_time_btjd", "length_h")]
    late = {int(s): (float(d["dip_time_btjd"]) - int(d["dip_number"]) * P - T0) * 24 for d in read("dips.csv") if d["star"] == r["star"] for s in d["sectors"].split("+")}
    for s in sorted(late):
        z = zipfile.ZipFile(f"{sys.argv[1]}/{k}_s{s}.zip"); h = fits.open(io.BytesIO(z.read([x for x in z.namelist() if x.endswith(".fits")][0])))
        d, w = h[1].data, WCS(h[2].header); t, F = d["TIME"].astype(float), d["FLUX"].astype(float)
        ok = (d["QUALITY"] == 0) & np.isfinite(t) & (np.nansum(F, (1, 2)) != 0); t, F = t[ok], F[ok]
        E = np.round((t - T0) / P); X = (t - T0 - E * P) * 24 - late[s]; im = []
        for e in np.unique(E):
            i, a, b = [(E == e) & m for m in (abs(X) < .3 * L, (X > -1.8 * L) & (X < -.7 * L), (X > .7 * L) & (X < 1.8 * L))]
            if i.sum() >= 2 and a.sum() >= 3 and b.sum() >= 3:
                im.append((F[a].mean(0) + F[b].mean(0)) / 2 - F[i].mean(0))
        if not im:
            continue
        x0, y0 = map(float, w.all_world2pix(ra, dec, 0)); yy, xx = np.mgrid[:11, :11]; near = np.hypot(xx - x0, yy - y0) < 3
        def centre(z):
            best = None
            for u in np.arange(-1.6, 1.61, .1):
                for v in np.arange(-1.6, 1.61, .1):
                    g = np.exp(-((xx - x0 - u) ** 2 + (yy - y0 - v) ** 2) / 2 / .75 ** 2)[near]
                    A = np.c_[g, np.ones(len(g))]; c, res, *_ = np.linalg.lstsq(A, z[near], rcond=None)
                    if c[0] > 0 and (best is None or res[0] < best[0]):
                        best = (res[0], u, v)
            return best[1:] if best else (np.nan, np.nan)
        u, v = centre(np.mean(im, 0)); med = np.median(F, 0); u1, v1 = centre(med - np.percentile(med, 20)); row = [r["star"], s, len(im), round(u, 1), round(v, 1), round(u1, 1), round(v1, 1)]
        out.append(row); print(*row, flush=True)
with open(os.path.join(HERE, "dip_positions.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow("star,sector,dips,dip_x,dip_y,star_x,star_y".split(",")); w.writerows(out)
