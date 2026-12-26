"""Register each image separately against 2014 via unsaturated stars."""

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter as g, maximum_filter, map_coordinates
from scipy.optimize import least_squares
from scipy.spatial import cKDTree


def load(label):
    a, h = fits.getdata(f"inputs/{label}.fits", header=True)
    return a.astype(np.float64) * (h["PHOTFLAM"] / 2.0e-18), h


def detect(a):
    surface = g(a, 0.75) - g(a, 2.25)
    y, x = np.where((surface > 0.35) & (surface == maximum_filter(surface, 11)))
    star = []
    for u, v in zip(x, y):
        box = a[v - 5 : v + 6, u - 5 : u + 6]
        if box.shape != (11, 11) or not np.all(np.isfinite(box)):
            continue
        X, Y = np.meshgrid(np.arange(-5, 6.0), np.arange(-5, 6.0))
        box = box - np.median(box)
        peak = box.max()
        if peak > 75:
            continue

        def resid(theta):
            A, xc, yc, s, b = theta
            return (
                (box - b - A * np.exp(-0.5 * ((X - xc) ** 2 + (Y - yc) ** 2) / s**2))
                / peak
            ).ravel()

        r = least_squares(resid, [peak, 0, 0, 1, 0], loss="soft_l1", f_scale=0.05)
        A, dx, dy, s, b = r.x
        if not (
            0.56 < s < 1.25 and abs(dx) < 1 and abs(dy) < 1 and np.std(r.fun) < 0.095
        ):
            continue
        star.append([u + dx, v + dy, A, s, np.std(r.fun)])
    return np.array(star)


def design(pt):
    return np.c_[np.ones(len(pt)), pt - 1100.0]


def match(base, base_hdr, stars, hdr, affine=True, rad=3000, off=(0, 0)):
    center = np.array([1100, 1100])
    guess = WCS(hdr).all_world2pix(WCS(base_hdr).all_pix2world(base[:, :2], 0), 0) + off
    d, ix = cKDTree(stars[:, :2]).query(guess)
    good = (d < 4) & (np.linalg.norm(base[:, :2] - center, axis=1) < rad)
    source = base[good, :2]
    target = stars[ix[good], :2]
    delta = target - source
    X = design(source)

    def fit(ok):
        if affine:
            return np.linalg.lstsq(X[ok], delta[ok], rcond=None)[0]
        else:
            return np.r_[delta[ok].mean(axis=0, keepdims=True), np.zeros((2, 2))]

    off = np.median(delta, axis=0)
    ok = np.linalg.norm(delta - off, axis=1) < 1
    for i in range(10):
        par = fit(ok)
        resid = delta - X @ par
        sig = np.median(abs(resid[ok]), axis=0) * 1.4826
        bad = np.linalg.norm(resid, axis=1) > max(0.12, 3 * np.mean(sig))
        if np.all(ok == ~bad):
            break
        ok = ~bad
    return par, resid[ok], np.c_[source, target][ok]


def remap(a, par, crop=(500, 750, 1500, 1350), order=3):
    x1, y1, x2, y2 = crop
    y, x = np.mgrid[y1:y2, x1:x2]
    p = np.array([x.ravel(), y.ravel()]).T
    to = p + design(p) @ par
    msk = map_coordinates(np.isfinite(a).astype(float), to.T[::-1], order=1)
    out = map_coordinates(np.nan_to_num(a, nan=0), to.T[::-1], order=order)
    out[msk < 0.999] = np.nan
    return out.reshape(y.shape)
