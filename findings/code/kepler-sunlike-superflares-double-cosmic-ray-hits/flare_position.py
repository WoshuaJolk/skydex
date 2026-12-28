#!/usr/bin/env python3
"""Third round: where on the sky does the light of a flare lie?

The star's mean image and the extra light of the flare are fitted with Kepler's own pixel response function (PRF).
The offset between the two positions is turned to arcseconds east and north. No linear shift of the image is assumed.
Needs numpy, scipy, astropy, a target pixel file and the PRF file of its module and output, both from MAST.
Usage: python3 flare_position.py TARGET_PIXEL_FILE PRF_FOLDER FIRST_BRIGHT_CADENCE
"""
import os
import sys

import numpy as np
from astropy.io import fits
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares


def star_image(folder, module, output, column, row):
    """PRF at one place on the chip: mean of the five measured ones, weighted by distance."""
    parts = [(h.data.astype(float), h.header) for h in fits.open(os.path.join(folder, f"kplr{module:02d}.{output}_2011265_prf.fits"))[1:]]
    w = np.array([1 / max(np.hypot(column - h["CRVAL1P"], row - h["CRVAL2P"]), 1) for _, h in parts])
    img = sum(a * p / p.sum() for a, (p, _) in zip(w / w.sum(), parts))
    h = parts[0][1]
    return img / img.sum() / h["CDELT1P"] ** 2, h["CDELT1P"], h["CRPIX1P"] - 1, h["CRPIX2P"] - 1


def fit(img, err, prf, cols, rows, x0, y0, box=2.5):
    """Best position of one star image plus a flat level. Returns position, its error, chi-square, degrees of freedom, flux."""
    a, step, ox, oy = prf
    ok = np.isfinite(img) & np.isfinite(err) & (err > 0) & (np.abs(cols - x0) <= box) & (np.abs(rows - y0) <= box)
    y = img[ok]
    s = np.sqrt(err[ok] ** 2 + (0.02 * np.nanmax(np.abs(y))) ** 2)

    def solve(p):
        t = map_coordinates(a, [(rows[ok] - p[1]) / step + oy, (cols[ok] - p[0]) / step + ox], order=1, cval=0)
        x = np.c_[t, np.ones(ok.sum())] / s[:, None]
        b = np.linalg.lstsq(x, y / s, rcond=None)[0]
        return b, y / s - x @ b

    starts = ((0, 0), (0.4, 0), (-0.4, 0), (0, 0.4), (0, -0.4))
    lim = ((x0 - 1.6, y0 - 1.6), (x0 + 1.6, y0 + 1.6))
    best = min((least_squares(lambda p: solve(p)[1], (x0 + dx, y0 + dy), bounds=lim, diff_step=1e-3) for dx, dy in starts), key=lambda f: f.cost)
    cov = np.linalg.pinv(best.jac.T @ best.jac)
    return best.x, np.sqrt(np.diag(cov)), 2 * best.cost, ok.sum() - 4, solve(best.x)[0][0]


def flare_position(path, prf_folder, first):
    with fits.open(path) as h:
        h0, h1, d = h[0].header, h[1].header, h[1].data
        n = [c.name for c in h[1].columns].index("FLUX") + 1
        turn = np.array([h1[f"1CDLT{n}"], h1[f"2CDLT{n}"]])[:, None] * 3600 * np.array([[h1[f"11PC{n}"], h1[f"12PC{n}"]], [h1[f"21PC{n}"], h1[f"22PC{n}"]]])
        c0, r0, cad = h1[f"1CRV{n}P"], h1[f"2CRV{n}P"], d["CADENCENO"]
        raw = d["FLUX"].astype(float) + np.nan_to_num(d["COSMIC_RAYS"].astype(float))  # light removed by the cleaner is put back
        err = d["FLUX_ERR"].astype(float)
        drift = d["POS_CORR1"], d["POS_CORR2"]
    good = np.isfinite(raw).any((1, 2))
    on = (cad >= first) & (cad < first + 3) & good
    off = (np.abs(cad - first - 1) <= 16) & ~((cad >= first - 2) & (cad <= first + 8)) & good
    if on.sum() < 2 or off.sum() < 8:
        return None
    star = np.nanmean(raw[off], 0)
    line = np.c_[np.ones(off.sum()), cad[off] - first - 1.0]
    y = np.nan_to_num(raw[off]).reshape(off.sum(), -1)
    coef = np.linalg.lstsq(line, y, rcond=None)[0]
    extra = (np.nan_to_num(raw[on]).reshape(on.sum(), -1) - np.c_[np.ones(on.sum()), cad[on] - first - 1.0] @ coef).sum(0).reshape(star.shape)
    extra[~np.isfinite(star)] = np.nan
    noise = np.sqrt(on.sum()) * np.maximum((y - line @ coef).std(0).reshape(star.shape), np.nanmean(err[off], 0) * 0.7)
    rows, cols = np.mgrid[: star.shape[0], : star.shape[1]]
    rows, cols = rows + r0, cols + c0
    sky = np.array([(h0["RA_OBJ"] - h1[f"1CRVL{n}"]) * np.cos(np.radians(h0["DEC_OBJ"])), h0["DEC_OBJ"] - h1[f"2CRVL{n}"]]) * 3600
    px = np.linalg.inv(turn) @ sky
    x0 = c0 + h1[f"1CRPX{n}"] - 1 + px[0] + np.nanmean(drift[0][off])
    y0 = r0 + h1[f"2CRPX{n}"] - 1 + px[1] + np.nanmean(drift[1][off])
    prf = star_image(prf_folder, h0["MODULE"], h0["OUTPUT"], x0, y0)
    ps = fit(star, np.nanmean(err[off], 0), prf, cols, rows, x0, y0)[0]
    pf, ef, chi2, dof, flux = fit(extra, noise, prf, cols, rows, *ps)
    offset = turn @ (pf - ps)
    error = np.sqrt((turn**2) @ (ef**2 * max(1, chi2 / max(dof, 1))))
    return dict(east=offset[0], north=offset[1], east_error=error[0], north_error=error[1], chi2_per_dof=chi2 / dof, flux=flux)


def place(p, signal):
    """The rule: not shaped like a star, on the star, beside it (up to 4.5 arcsec), or far."""
    dist, err = np.hypot(p["east"], p["north"]), np.sqrt((p["east_error"] ** 2 + p["north_error"] ** 2) / 2)
    if not (p["chi2_per_dof"] < max(3, 2 + 0.01 * signal**2) and err < 0.5 and p["flux"] > 0):
        return "not a star image"
    if dist > 0.6 and dist > 4 * err:
        return "beside" if dist < 4.5 else "far"
    return "star"


if __name__ == "__main__":
    print(flare_position(sys.argv[1], sys.argv[2], int(sys.argv[3])))
