"""Download helpers for K2 pixels and TESS cutouts. Used by analyze.py."""
import io, zipfile

import numpy as np
import requests
from astropy.io import fits
from astropy.wcs import WCS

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
