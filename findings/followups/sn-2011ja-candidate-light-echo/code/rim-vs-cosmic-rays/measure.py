"""Cross-register cutouts and form empirical cross-convolved differences."""

import warnings
from astropy.wcs import FITSFixedWarning
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as nd, optimize as opt, signal
from scipy.spatial import cKDTree
from archive import PRODUCTS, SN, DATA, OUT

S = 39.62  # mas/px
KNOT = np.array([504.2, 511.6])  # on the V22 grid, zero based
CENTER = np.array([503.0, 503.0])  # rounded from F814W ring fit
N = 58  # +/- pixels around centre of cutout
LO = 500 - N


def mad(x, axis=None):
    return 1.4826022 * np.nanmedian(
        abs(x - np.nanmedian(x, axis=axis, keepdims=True)), axis=axis
    )


def openimg(lab):
    d, h = fits.getdata(DATA / (lab + ".fits"), header=True)
    sn = WCS(h).all_world2pix([SN], 0)[0]
    return d.astype(float), h, sn


def peaks(im, cut, number=170, edge=14):
    # Bright local maxima after subtracting a smoothed background, excluding SN.
    z = nd.gaussian_filter(im, 0.6) - nd.gaussian_filter(im, 3.5)
    a, b = np.indices(im.shape)
    r = np.hypot(a - im.shape[0] // 2, b - im.shape[1] // 2)
    y, x = np.where(
        (z > cut)
        & (z == nd.maximum_filter(z, size=13))
        & (r > 52)
        & (r < (im.shape[0] // 2 - edge))
    )
    order = np.argsort(-z[y, x])[:number]
    return np.column_stack([x[order], y[order]])


def centroids(im, px):
    # All PSF stars start on this image's own peak.
    y, x = np.mgrid[-4.0:5.0, -4.0:5.0]

    def err(a):
        dx, dy, sig, amp, b, bx, by = a
        return (
            amp * np.exp(-0.5 * ((x - dx) ** 2 + (y - dy) ** 2) / sig**2)
            + b
            + bx * x
            + by * y
            - crop
        ).ravel()

    hits = []
    for cx, cy in px:
        crop = im[cy - 4 : cy + 5, cx - 4 : cx + 5]
        med = np.median(crop)
        peak = crop[4, 4] - med
        if peak <= 0:
            continue
        f = opt.least_squares(
            err,
            [0.0, 0.0, 0.97, peak, med, 0.0, 0.0],
            loss="soft_l1",
            f_scale=0.045 * peak,
            max_nfev=24,
        )
        dx, dy, sig, a, _, _, _ = f.x
        if (
            abs(dx) < 1
            and abs(dy) < 1
            and 0.5 < sig < 1.6
            and a > 0
            and mad(f.fun) < 0.11 * a
        ):
            hits.append((cx + dx, cy + dy, sig, a, mad(f.fun) / a))
    return np.array(hits).reshape(-1, 5)


def psf(im, cat, hw=7):
    # Work within the native sampling using recentered, background-subtracted stamps.
    y, x = np.mgrid[-hw : hw + 1, -hw : hw + 1]
    r = np.hypot(x, y)
    selected = []
    for cx, cy, sig, a, res in cat:
        if res > 0.06:
            continue
        ix = int(np.round(cx))
        iy = int(np.round(cy))
        img = im[iy - hw - 4 : iy + hw + 5, ix - hw - 4 : ix + hw + 5]
        cut = nd.map_coordinates(
            img, [y + hw + 4 + cy - iy, x + hw + 4 + cx - ix], order=3
        )
        cut = (cut - np.median(cut[(r > 5) & (r < 7)])) / a
        norm = np.sum(cut[r < 3.5])
        if not (2.0 < norm < 12):
            continue
        selected.append(cut / norm)
    if len(selected) < 4:
        raise ValueError("Few PSF stars")
    ps = np.median(selected, axis=0)
    ps = np.maximum(ps, 0) * np.clip((hw - r) / 2, 0, 1)
    ps /= np.sum(ps)
    return ps, len(selected)


def align(cat, ref):
    d, ii = cKDTree(cat[:, :2]).query(ref[:, :2])
    good = d < 1.5
    delta = cat[ii[good], :2] - ref[good, :2]
    if len(delta) < 5:
        raise ValueError("Few common stars")
    for _ in range(4):
        sh = np.median(delta, axis=0)
        sig = np.maximum(0.02, mad(delta, axis=0))
        ok = np.all(abs(delta - sh) < 4 * sig, axis=1)
        delta = delta[ok]
    return np.mean(delta, axis=0), mad(delta, axis=0), len(delta)


def prepare():
    ref = None
    state = {}
    for lab in PRODUCTS:
        im, h, sn = openimg(lab)
        cat = centroids(im, peaks(im, 0.05 if lab == "U23" else 0.34))
        if ref is None:
            ref = cat
        print(
            lab, len(cat), "stars, median width & peak", np.median(cat[:, 2:4], axis=0)
        )
        ps, nps = psf(im, cat)
        if lab == "V22":
            s = np.zeros(2)
            sg = np.zeros(2)
            n = len(cat)
        else:
            s, sg, n = align(cat, ref)
        print(
            " offset vs V22",
            s,
            "scatter",
            sg,
            "common",
            n,
            "stars in PSF",
            nps,
            "PSF peak",
            ps.max(),
        )
        state[lab + "sn"] = sn
        state[lab + "offset"] = s
        state[lab + "scatter"] = sg
        state[lab + "nmatch"] = n
        state[lab + "psf"] = ps
        state[lab + "stars"] = cat
        state[lab + "fnu"] = 1e6 * h["PHOTFNU"]
        state[lab + "npsf"] = nps
    np.savez(OUT / "stars.npz", **state)
    return state


def aligned(lab, state):
    im, h, sn = openimg(lab)
    # Empirical offsets, from sources measured on each visit mosaic.
    shift = state[lab[:3] + "offset"]
    im = np.where(np.isfinite(im), im, np.nanmedian(im))
    # NaNs occur at chip gaps. Exclude control boxes near gaps downstream.
    im = nd.shift(im, -shift[::-1], order=3, mode="nearest")
    return im * 1.0e6 * h["PHOTFNU"]  # microJy per sampled sky pixel


def cross(lab, lab2, state):
    im = aligned(lab, state)
    return signal.fftconvolve(im, state[lab2[:3] + "psf"], mode="same")


def diff(state):
    a = cross("V22", "V23", state)
    b = cross("V23", "V22", state)
    return a, b, b - a - np.median(b - a)


def detector(lab, suffix, state):
    """Read each FLC's native detector values and flags near the knot.
    Return detector centre positions in a common V22 tangent plane.
    """
    name = PRODUCTS[lab] + suffix + "_flc.fits"
    w = WCS(fits.getheader(DATA / (lab + ".fits")))
    shift = state[lab + "offset"]
    pos = w.all_pix2world([KNOT + shift], 0)
    with fits.open(DATA / name) as hdul:
        for k in [1, 2]:
            sc = hdul["SCI", k]
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", FITSFixedWarning)
                wc = WCS(sc.header, hdul)
            x, y = wc.all_world2pix(pos, 0)[0]
            ix, iy = int(round(x)), int(round(y))
            if not (120 < ix < 3970 and 120 < iy < 1925):
                continue
            y1, x1 = np.mgrid[iy - 110 : iy + 111, ix - 110 : ix + 111]
            coords = np.column_stack([x1.ravel(), y1.ravel()])
            gx, gy = (
                w.all_world2pix(wc.all_pix2world(coords, 0), 0) - shift
            ).T.reshape(2, *x1.shape)
            data = sc.data[y1, x1].astype(float)
            dq = hdul["DQ", k].data[y1, x1]
            return dict(
                root=hdul[0].header["ROOTNAME"],
                ext=k,
                gx=gx,
                gy=gy,
                data=data,
                dq=dq,
                exptime=hdul[0].header["EXPTIME"],
                x1=x1 + 1,
                y1=y1 + 1,
                xc=x,
                yc=y,
            )
    raise ValueError("Outside detector")


def local(lab, st, pair):
    # Mosaic and calibrated individual-exposure DRCs, brought to a common sky.
    m = aligned(lab, st)[LO : LO + 2 * N, LO : LO + 2 * N].copy()
    obs = []
    for letter in "ab":
        p = aligned(lab + letter, st)[240 - N : 240 + N, 240 - N : 240 + N]
        p = p - np.median(p - m)
        obs.append(p)
    return dict(mosaic=m, single=obs, det=pair)


def distances(det, flags=4096):
    bad = (det["dq"] & flags) != 0
    tree = cKDTree(np.column_stack((det["gx"][bad], det["gy"][bad])))
    yy, xx = np.mgrid[LO : LO + 2 * N, LO : LO + 2 * N]
    near, _ = tree.query(np.stack((xx, yy), axis=-1))
    return near


def clean(bundle, radius, knot_only=False, kind="raw"):
    """Flag mask dilation in output pixels. For singly affected pixels take
    the other exposure, retaining the original mosaic if both are affected
    unless a sensitivity check requests local interpolation.
    """
    affected = np.array([d < radius for d in bundle["dist"]])
    if knot_only:
        y, x = np.mgrid[LO : LO + 2 * N, LO : LO + 2 * N]
        affected &= np.hypot(x - KNOT[0], y - KNOT[1]) < 6.0
    both = affected[0] & affected[1]
    m = bundle["mosaic"].copy()
    for i in range(2):
        sel = affected[i] & ~both
        m[sel] = bundle["single"][1 - i][sel]
    if kind == "interp":
        m[both] = nd.median_filter(m, size=5)[both]
    return m, both


def smooth(im, ps):
    return signal.fftconvolve(im, ps, mode="same")


def match(a, b, st):
    early = smooth(a, st["V23psf"])
    late = smooth(b, st["V22psf"])
    return early, late, late - early - np.median(late - early)


def aperture(diff, xy, r=2.0, bg=(3.0, 5.0)):
    """Differential aperture in microJy, no aperture correction."""
    x, y = xy
    x0, y0 = round(x), round(y)
    yy, xx = np.mgrid[y0 - 6 : y0 + 7, x0 - 6 : x0 + 7]
    dr = np.hypot(xx - x, yy - y)
    z = diff[yy, xx]
    sky = np.median(z[(dr >= bg[0]) & (dr < bg[1])])
    return np.sum(z[dr < r] - sky)


def polar(img, center, r, ntheta=216):
    a = np.arange(ntheta) * 2 * np.pi / ntheta
    coords = [center[1] + np.cos(a) * r[:, None], center[0] - np.sin(a) * r[:, None]]
    return nd.map_coordinates(img, coords, order=1, mode="nearest")


def model(r, rc=18.0, sig=2.0):
    z = r - rc
    g = np.exp(-0.5 * (z / sig) ** 2)
    return np.column_stack([g, z * g / sig**2, np.ones(len(r)), z])


def estimate_center(img):
    r = np.arange(10.0, 26.01, 0.5)

    def score(x):
        p = polar(img, x[:2], r)
        t = np.linalg.pinv(model(r, x[2]))[0] @ p
        return -np.mean(np.clip(t, -0.025, 0.035))

    sol = opt.differential_evolution(
        score, [(500, 506), (500, 506), (16, 20)], seed=100
    )
    return sol.x


def fit(img, center, rc=18.25, sig=2.25, pad=7.5, keep=None, method="median"):
    """Fit the fixed ring template + its shift derivative + a linear baseline.
    The derivative coefficient has units of intensity times pixels.
    """
    r = rc + np.arange(-pad, pad + 0.01, 0.5)
    p = polar(img, center, r)
    if keep is not None:
        p = p[:, keep]
    inv = np.linalg.pinv(model(r, rc, sig))
    if method == "median":
        return inv @ np.median(p, axis=1)
    if method == "mean":
        return inv @ np.mean(p, axis=1)
    if method == "trim":
        q = np.sort(inv @ p, axis=1)
        n = int(0.2 * p.shape[1])
        return q[:, n:-n].mean(axis=1)
    raise ValueError(method)


def shift_proxy(a, b, d, center=CENTER - LO, **kw):
    amp = fit((a + b) / 2, center, **kw)[0]
    odd = fit(d, center, **kw)[1]
    return amp, odd, S * odd / amp
