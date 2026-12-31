#!/usr/bin/env python3
"""Rebuild the before/after stamps from the public JWST mosaics.

Reads only a small section of each file, so nothing large is downloaded.
Every stamp is resampled to north up, east left. The earlier image is shifted by
a few hundredths of an arcsecond so that the galaxies line up; the new source is
masked while that shift is measured. Both dates share one brightness scale.
Needs numpy, scipy, astropy, s3fs and Pillow.   Usage: make_stamps.py OUTPUT_DIR
"""
import pathlib
import sys
import warnings
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as nd
from scipy.optimize import minimize

warnings.filterwarnings("ignore")
FOV, SIZE = 3.0, 512  # arcsec, pixels
# name: RA, Dec, filter, earlier mosaic, later mosaic
OBJECTS = {
    "at2026aqmq": (177.4079676, 22.413181, "f150w", "jw01176/L3/t/o231/jw01176-o231_t011", "jw06882/L3/t/o058/jw06882-o058_t058"),
    "at2025anfn": (53.1620451, -27.7463885, "f150w", "jw01180/L3/t/o015/jw01180-o015_t012", "jw04549/L3/t/o006/jw04549-o006_t006"),
    "at2025anfo": (53.1874117, -27.7565979, "f150w", "jw01180/L3/t/o010/jw01180-o010_t009", "jw08060/L3/t/o001/jw08060-o001_t001"),
    "at2025anfp": (53.1626044, -27.7709887, "f150w", "jw01180/L3/t/o013/jw01180-o013_t011", "jw08060/L3/t/o003/jw08060-o003_t003"),
}


def read(stem, filt, ra, dec, half=4.0):
    url = f"s3://stpubdata/jwst/public/{stem}_nircam_clear-{filt}_i2d.fits"
    with fits.open(url, use_fsspec=True, fsspec_kwargs={"anon": True}) as h:
        hdr = h["SCI"].header
        w = WCS(hdr)
        x, y = w.wcs_world2pix(ra, dec, 0)
        n = int(half / (np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600))
        x0, y0 = max(0, int(x) - n), max(0, int(y) - n)
        x1, y1 = min(hdr["NAXIS1"], int(x) + n + 1), min(hdr["NAXIS2"], int(y) + n + 1)
        data = np.asarray(h["SCI"].section[y0:y1, x0:x1], dtype=float)
        bad = nd.binary_dilation(np.abs(data) > 4)  # corrupt mosaic pixels; real light in these stamps stays below 2.5 MJy/sr
        data[bad] = np.nan
        return data, w[y0:y1, x0:x1], h[0].header["DATE-BEG"]


def north_up(data, w, ra, dec, fov, n, shift=(0.0, 0.0)):
    s = fov / n
    j, i = np.mgrid[:n, :n]
    t = WCS(naxis=2)
    t.wcs.ctype = ["RA---TAN", "DEC--TAN"]
    t.wcs.crval, t.wcs.crpix, t.wcs.cdelt = [ra, dec], [1, 1], [1 / 3600, 1 / 3600]
    r, d = t.wcs_pix2world(-(i - (n - 1) / 2) * s + shift[0], -(j - (n - 1) / 2) * s + shift[1], 0)
    x, y = w.wcs_world2pix(r, d, 0)
    return nd.map_coordinates(np.where(np.isfinite(data), data, np.nanmedian(data)), [y, x], order=3, mode="nearest")


def background(a):
    v = a.ravel()
    for _ in range(8):
        m = np.median(v)
        v = v[np.abs(v - m) < 2.5 * 1.4826 * np.median(np.abs(v - m))]
    return np.median(v), 1.4826 * np.median(np.abs(v - np.median(v)))


def pair(name):
    """Earlier stamp, later stamp (background removed), noise of the later stamp, dates."""
    ra, dec, filt, s1, s2 = OBJECTS[name]
    (d1, w1, t1), (d2, w2, t2) = read(s1, filt, ra, dec), read(s2, filt, ra, dec)
    n, fov = 133, 4.0
    a, b = (north_up(d, w, ra, dec, fov, n) for d, w in ((d1, w1), (d2, w2)))
    j, i = np.mgrid[:n, :n]
    mask = nd.gaussian_filter((np.hypot(i - (n - 1) / 2, j - (n - 1) / 2) * fov / n > 0.3).astype(float), 2)
    a, b = (nd.gaussian_filter((v - background(v)[0]) * mask, 1) for v in (a, b))

    def cost(p):
        q = nd.shift(a, (p[1], p[0]), order=1)
        return -np.sum(q * b) / np.sqrt(np.sum(q * q) * np.sum(b * b))

    fit = minimize(cost, [0, 0], method="Nelder-Mead", options={"initial_simplex": [[0, 0], [1, 0], [0, 1]], "xatol": 0.01, "fatol": 1e-7})
    shift = tuple(v * fov / n for v in fit.x)
    before = north_up(d1, w1, ra, dec, FOV, SIZE, shift)
    after = north_up(d2, w2, ra, dec, FOV, SIZE)
    noise = background(after)[1]
    return before - background(before)[0], after - background(after)[0], noise, (t1, t2), shift, -fit.fun


def stretch(a, noise, top):
    """Same arcsinh scale for both dates."""
    lo, hi = np.arcsinh(-0.1), np.arcsinh(top / (5 * noise))
    return np.clip((np.arcsinh(a / (5 * noise)) - lo) / (hi - lo), 0, 1)


def main(out):
    from PIL import Image

    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        for name, (before, after, noise, dates, shift, corr) in zip(OBJECTS, pool.map(pair, OBJECTS)):
            c = SIZE // 2
            top = np.percentile(after[c - 200:c + 200, c - 200:c + 200], 99.8)
            for tag, img in (("before", before), ("after", after)):
                px = (stretch(img, noise, top) * 255).round().astype("uint8")
                Image.fromarray(px).convert("RGB").save(out / f"{name}_{tag}.webp", "WEBP", quality=82, method=6)
            print(f"{name}: {dates[0][:10]} and {dates[1][:10]}, shift {shift[0] * 1000:+.0f}, {shift[1] * 1000:+.0f} mas, correlation {corr:.3f}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "stamps")
