"""Calibrate the selected raw OmegaCAM CCDs on field stars, without target access.
The native raw detector data contain no flat-field, fringe or cosmic-ray correction.
"""

from omega_source import *
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter, maximum_filter, map_coordinates
from astropy.wcs import WCS
import json

cal = folder / "cal"
cal.mkdir(exist_ok=True)
stars = folder / "stars"
stars.mkdir(exist_ok=True)


def robust(x, axis=None):
    return (
        np.nanmedian(abs(x - np.nanmedian(x, axis=axis, keepdims=True)), axis=axis)
        * 1.482602218
    )


def read_chip(r, path):
    with fits.open(path, memmap=False) as a:
        assert a[0].header["ARCFILE"] == r.dp_id + ".fits" and len(a) == 2
        h = a[1].header
        image = a[1].data.astype(np.float32)
        assert image.shape == (4200, 2144)
        assert h["ESO DET OUT1 PRSCX"] == 48 and h["ESO DET OUT1 OVSCX"] == 48
        assert h["ESO DET OUT1 NX"] == 2048 and h["ESO DET OUT1 NY"] == 4100
        bias = np.median(np.hstack([image[:, 9:42], image[:, 2101:2135]]), axis=1)
        before = image.copy()
        image -= bias[:, None]
        # Coarse medians over 64-pixel boxes remove the slowly varying sky.
        frame = image[2:4098, 48:2096].reshape((64, 64, 32, 64))
        sky = np.median(np.transpose(frame, (0, 2, 1, 3)).reshape(64, 32, -1), axis=2)
        ix = np.arange(2144)
        for i in range(0, len(image), 128):
            Y, X = np.meshgrid(
                np.arange(i, min(i + 128, len(image))), ix, indexing="ij"
            )
            image[i : i + 128] -= map_coordinates(
                sky, [(Y - 33.5) / 64.0, (X - 79.5) / 64.0], order=1, mode="nearest"
            )
        valid = (before < 60000.0) & np.isfinite(image)
        sigma = robust(image[50:4060:4, 90:2060:4])
        image[~valid] = 0.0
        meta = dict(
            sky=float(np.median(sky)),
            bias=float(np.median(bias)),
            sigma=float(sigma),
            sat=int(np.sum(~valid)),
        )
        return h, image, valid, meta


def ref_data(r, h, table):
    x = table.copy()
    # Propagate catalogue directions with reported proper motion, epoch 2016.0.
    years = (r.utc - 57388.5) / 365.25
    a = x.ra.values + x.pmra.values / 3.6e6 * years / np.cos(np.deg2rad(x.dec.values))
    d = x.dec.values + x.pmdec.values / 3.6e6 * years
    w = WCS(h)
    xy = w.all_world2pix(np.c_[a, d], 0)
    ok = (
        np.isfinite(xy).all(1)
        & (xy[:, 0] > -400.0)
        & (xy[:, 0] < 2550.0)
        & (xy[:, 1] > -400.0)
        & (xy[:, 1] < 4600.0)
    )
    inside = (x.phot_g_mean_mag.values > 14.0) & (x.phot_g_mean_mag.values < 19.3)
    x["star_ra"] = a
    x["star_dec"] = d
    x[["xb", "yb"]] = xy
    return x[ok & inside].copy().reset_index(drop=True)


def peaks(image, valid, sigma, target):
    v = gaussian_filter(image, 1.25)
    y, x = np.nonzero(
        (v == maximum_filter(v, size=9, mode="nearest")) & (v > 2.8 * sigma)
    )
    sel = (
        (x > 67)
        & (x < 2077)
        & (y > 125)
        & (y < 4078)
        & (np.hypot(x - target[0], y - target[1]) > 220.0)
    )
    x = x[sel]
    y = y[sel]
    if len(x) > 6500:
        order = np.argsort(v[y, x])[-6500:]
        x = x[order]
        y = y[order]
    dy, dx = np.mgrid[-7:8, -7:8].reshape(2, -1)
    X = x[:, None] + dx
    Y = y[:, None] + dy
    cut = image[Y, X]
    mask = valid[Y, X].all(1)
    b = np.median(cut[:, np.hypot(dx, dy) > 6.0], axis=1)
    profile = cut - b[:, None]
    w = np.exp(-0.5 * (dx**2 + dy**2) / (3.0**2)) * profile
    F = w.sum(1)
    with np.errstate(divide="ignore", invalid="ignore"):
        mx = (w * dx).sum(1) / F
        my = (w * dy).sum(1) / F
        mxx = (w * dx**2).sum(1) / F - mx**2
        myy = (w * dy**2).sum(1) / F - my**2
        mxy = (w * dy * dx).sum(1) / F - mx * my
        shape = np.hypot(mxx - myy, 2 * mxy) / (mxx + myy)
        max_fraction = profile.max(1) / F
    mask &= (
        (F > 55.0 * sigma)
        & (mxx + myy > 1.4)
        & (mxx + myy < 13.0)
        & (shape < 0.5)
        & (max_fraction < 0.38)
        & (np.hypot(mx, my) < 1.5)
    )
    g = pd.DataFrame(
        dict(
            x=x + mx, y=y + my, flux=F, peak=profile.max(1), size2=mxx + myy, ell=shape
        )
    )
    return g[mask].sort_values("flux", ascending=False).reset_index(drop=True)


def basis(x, order):
    u, v = (x - np.array([1072.0, 2100.0])).T / 2000.0
    if order == 0:
        return np.ones((len(x), 1))
    if order == 1:
        return np.stack([np.ones(len(x)), u, v], axis=-1)
    if order == 2:
        return np.stack([np.ones(len(x)), u, v, u * u, u * v, v * v], axis=-1)
    raise ValueError


def solve_frame(t, obs, verbose=False):
    cat = t[["xb", "yb"]].values
    cand = obs[["x", "y"]].to_numpy()
    if len(cand) < 6 or len(cat) < 8:
        raise ValueError("too few stars")
    c = cat
    z = cand[: min(350, len(cand))]
    d = (z[None, :, :] - c[:, None, :]).reshape((-1, 2))
    d = d[(np.max(abs(d), axis=1) < 360.0)]
    grid = np.arange(-362.5, 363.0, 5.0)
    h = gaussian_filter(np.histogram2d(*d.T, bins=[grid, grid])[0], 1.8)
    idx = np.unravel_index(h.argmax(), h.shape)
    shift = grid[list(idx)] + 2.5
    if verbose:
        print(
            "catalog",
            len(c),
            "candidates",
            len(cand),
            "shift",
            shift,
            "peak",
            round(h.max(), 2),
            flush=True,
        )
    kd = cKDTree(cand)
    pos = c + shift
    for j, radius in enumerate([25.0, 12.0, 6.0, 3.0, 2.0, 1.5, 1.3, 1.2]):
        ds, ii = kd.query(pos)
        keep = ds < radius
        nearest = {v: None for v in ii[keep]}
        for u in np.argsort(ds):
            if not keep[u]:
                continue
            if nearest[ii[u]] is None:
                nearest[ii[u]] = u
            else:
                keep[u] = False
        if keep.sum() < 6:
            raise ValueError("poor fit " + str(keep.sum()))
        order = 2 if keep.sum() >= 16 and j >= 2 else 1
        B = basis(c, order)
        rhs = cand[ii] - c
        G = np.linalg.lstsq(B[keep], rhs[keep], rcond=None)[0]
        pos = c + B @ G
        resid = np.linalg.norm(pos - cand[ii], axis=1)
        if verbose:
            print(
                j,
                keep.sum(),
                order,
                np.round(np.quantile(resid[keep], [0.5, 0.9, 1]), 3),
                flush=True,
            )
    A = B[keep]
    lev = (A * np.linalg.pinv(A).T).sum(1)
    loo = resid[keep] / np.maximum(1.0 - lev, 1.0e-5)
    t = t.copy()
    t[["ax", "ay"]] = pos
    t[["mx", "my"]] = cand[ii]
    t["resid_px"] = resid
    t["kept"] = keep
    t["loo_px"] = np.nan
    t.loc[keep, "loo_px"] = loo
    t[["F", "Fpeak", "size2", "ell"]] = obs.iloc[ii][
        ["flux", "peak", "size2", "ell"]
    ].values
    return t, order, G


def pilot(r, table, verbose=True):
    stem = detector(r)
    h, im, valid, meta = read_chip(r, raw / (stem + ".fits"))
    tab = ref_data(r, h, table)
    obs = peaks(im, valid, meta["sigma"], (r.x, r.y))
    if verbose:
        print(stem, h["EXTNAME"], meta, "peaks", len(obs), flush=True)
    t, order, G = solve_frame(tab, obs, verbose)
    t.to_csv(stars / (stem + ".csv"), index=False)
    print(
        stem,
        "stars",
        t.kept.sum(),
        "order",
        order,
        "median LOO arcsec",
        round(t.loo_px.median() * 0.21343, 3),
        flush=True,
    )
    return h, im, valid, meta, t, order, G
