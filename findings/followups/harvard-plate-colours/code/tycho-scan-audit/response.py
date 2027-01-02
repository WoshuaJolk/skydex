"""Binned-scan response experiment. Coordinates are always zero based."""

import numpy as np
from scipy.spatial import cKDTree
from scipy.stats import rankdata
from astropy.io import fits
from astropy.wcs import WCS
import zlib


def xyz(ra, de):
    a, d = np.radians(ra), np.radians(de)
    return np.stack([np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)], axis=-1)


def initialize(cache):
    global stars, tree, root
    root = cache
    stars = np.load(cache / "tycho.npy")
    tree = cKDTree(xyz(*stars[:, :2].T))


def load(p, year):
    f = root / "fits" / (p + ".fits")
    with fits.open(f) as hd:
        h = hd[1].header
        im = hd[1].data.astype("f")
    assert p == h["C_SERIES"].lower().strip() + ("%05d" % int(h["C_PLATE"]))
    w = WCS(h, naxis=2)
    H, W = im.shape
    scale = 3600 * np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))
    dt = year - 2000
    ix = np.array(
        tree.query_ball_point(xyz(*w.wcs.crval), np.radians(max(H, W) * scale / 3600))
    )
    a, d, ma, md, b, eb, v, ev, prox = stars[ix].T
    x, y = w.all_world2pix(
        a + dt * ma / 3.6e6 / np.cos(np.radians(d)), d + dt * md / 3.6e6, 0
    )
    ok = (
        (x > 20)
        & (x < W - 20)
        & (y > 20)
        & (y < H - 20)
        & (eb < 0.16)
        & (ev < 0.13)
        & (b - v > -0.4)
        & (b - v < 2.3)
        & (prox > 2 * scale)
    )
    # Proximity is a capped Tycho index in tenths of arcseconds. Initial cut: 0.2 pixels.
    # Also explicitly require two-pixel separation for the sensitivity analysis.
    pos = np.stack([x, y], axis=1)
    near = cKDTree(pos[np.isfinite(pos).all(axis=1)]).query(pos[ok], k=2)[0][:, 1]
    return im, np.stack([x, y, b, v, ix], axis=1)[ok], scale, near


def patch(im, x, y, r):
    i = np.arange(-r, r + 1)
    return im[
        np.rint(y).astype(int)[:, None, None] + i[None, :, None],
        np.rint(x).astype(int)[:, None, None] + i[None, None, :],
    ]


grid = np.arange(-20, 41) / 20


def signal(im, x, y):
    # Circular apertures and local sky in units of 16x pixels.
    dx = x - np.rint(x)
    dy = y - np.rint(y)
    z = patch(im, x, y, 7)
    u = np.arange(-7, 8)
    r2 = (u[None, None, :] - dx[:, None, None]) ** 2 + (
        u[None, :, None] - dy[:, None, None]
    ) ** 2
    sky = np.median(
        z[
            :,
            (u[:, None] ** 2 + u[None, :] ** 2 >= 25)
            & (u[:, None] ** 2 + u[None, :] ** 2 <= 49),
        ],
        axis=1,
    )
    return np.array(
        [((z - sky[:, None, None]) * (r2 <= r * r)).sum((1, 2)) for r in (2.5, 1.6)]
    )


def ranks(b, v):
    return rankdata(-v[None, :] - grid[:, None] * (b - v)[None, :], axis=1)


def best(r, y):
    # Spearman correlation of aperture signal with negative predicted magnitude.
    a = r - r.mean(axis=1)[:, None]
    d = rankdata(y)
    d -= d.mean()
    s = np.sqrt(np.sum(a * a, axis=1) * np.sum(d * d))
    cor = (a @ d) / np.maximum(s, 1.0e-10)
    i = cor.argmax()
    return grid[i], cor[i]


def bounds(r, y, block, rng):
    # Fixed-rank block bootstrap, recomputing weighted means and variances.
    d = rankdata(y)
    _, ix = np.unique(block, return_inverse=True)
    k = ix.max() + 1
    mat = np.eye(k)[ix]
    weights = rng.multinomial(k, np.ones(k) / k, 400).T
    z = mat.sum(0) @ weights

    def mean(a):
        return (a @ mat) @ weights / z

    c = mean(r)
    e = mean(d)
    cor = (mean(r * d) - c * e) / np.sqrt(
        np.maximum((mean(r * r) - c * c) * (mean(d * d) - e * e), 1e-10)
    )
    return np.quantile(grid[np.argmax(cor, axis=0)], [0.025, 0.975], method="nearest")


def run(p, year):
    im, m, s, near = load(p, year)
    first = fit(im, m, p, s)
    isolated = fit(im, m[near > 2], p, s)
    return first, isolated


def fit(im, m, p, s):
    H, W = im.shape
    pairs_n, bluer_wins = pairs(im, m) if len(m) else (0, 0)
    rng = np.random.default_rng(zlib.crc32(p.encode()))
    # Match the sample for the null using an inward shift at the right edge.
    if len(m) > 6000:
        m = m[rng.choice(len(m), 6000, replace=False)]
    x, y, b, v, _ = m.T
    out = dict(
        plate=p, pairs=pairs_n, bluer_wins=bluer_wins, n=len(m), arcsec=round(s, 3)
    )
    if len(m) < 120:
        return out
    main, small = signal(im, x, y)
    null = signal(im, np.where(x < W - 44, x + 35, x - 35), y)[0]
    r = ranks(b, v)
    k, rho = best(r, main)
    small_k, small_rho = best(r, small)
    null_k, null_rho = best(r, null)
    out.update(
        k=k,
        rho=rho,
        small_k=small_k,
        small_rho=small_rho,
        null_k=null_k,
        null_rho=null_rho,
    )
    for side, mask in [("left", x < W / 2), ("right", x >= W / 2)]:
        out[side + "_n"] = mask.sum()
        if mask.sum() >= 50:
            out[side + "_k"], out[side + "_rho"] = best(
                ranks(b[mask], v[mask]), main[mask]
            )
    block = (6 * x / W).astype(int) + 6 * (6 * y / H).astype(int)
    if len(np.unique(block)) >= 12:
        out["lo"], out["hi"] = bounds(r, main, block, rng)
    return {
        k: round(float(v), 5) if isinstance(v, np.floating) else v
        for k, v in out.items()
    }


def pairs(im, m):
    x, y, b, v, ix = m.T
    H, W = im.shape
    # Alternative brightness estimator: 3 brightest central pixels, local sky. Keep well-measured stars only.
    cols = b - v
    avg = (b + v) / 2
    keep = (stars[ix.astype(int), 5] < 0.1) & (stars[ix.astype(int), 7] < 0.1)
    x, y, cols, avg = [a[keep] for a in [x, y, cols, avg]]
    z = patch(im, x, y, 6)
    val = np.partition(z[:, 4:9, 4:9].reshape(len(x), 25), -3, axis=1)[:, -3:].sum(
        axis=1
    ) - 3 * np.median(z, axis=(1, 2))
    # Spatial and matched average magnitude.
    c = cKDTree(np.array([x / (W * 0.20), y / (H * 0.20), avg / 0.12]).T)
    pq = c.query_pairs(1.0, output_type="ndarray")
    i, j = pq.T
    diff = cols[j] - cols[i]
    ij = pq[np.abs(diff) > 0.55]
    if not len(ij):
        return [0, 0]
    # Sort by distance and split into disjoint pairs to avoid pseudo-replication.
    i, j = ij.T
    score = (
        ((x[i] - x[j]) / (W * 0.20)) ** 2
        + ((y[i] - y[j]) / (H * 0.20)) ** 2
        + ((avg[i] - avg[j]) / 0.12) ** 2
    )
    used = set()
    dg = []
    for u, vv in ij[score.argsort()]:
        if u in used or vv in used:
            continue
        used.update([u, vv])
        dg.append((val[u] - val[vv]) * (cols[vv] - cols[u]))
    return len(dg), int(np.sum(np.array(dg) > 0))
