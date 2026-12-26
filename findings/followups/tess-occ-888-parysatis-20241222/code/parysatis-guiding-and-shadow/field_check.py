"""Can a 4 by 4 TESS aperture identify which overlapping source dimmed?

Read only the Sector 87 TESScut and four PRF files described in photometry.py.
Use --catalog for the small local TIC v8.2 selection. To rebuild it, replace
--catalog FILE by --from-tsv ORIGINAL --export FILE. See FIELD_CHECK.md.
"""

import argparse
import csv
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, spline_filter
from scipy.optimize import least_squares

Y, X = np.mgrid[:35, :35]
CORE = (abs(X - 17.5) < 2) & (abs(Y - 17.5) < 2)
REGION = (abs(X - 17.5) < 5) & (abs(Y - 16.5) < 5)
H = np.array([-1 / 6, 2 / 3, -1.0, 2 / 3, -1 / 6])
FIELDS = "TIC RAJ2000 DEJ2000 pmRA pmDE Tmag".split()


def catalog(path, wcs, tsv=False, export=None):
    """J2000 to the observation date. Zero proper motion for missing values."""
    with path.open() as fp:
        rows = csv.DictReader(
            (s for s in fp if s.strip() and not s.startswith("#")),
            delimiter="\t" if tsv else ",",
        )
        if tsv:
            next(rows)
            next(rows)
        data = [{k: r[k].strip() for k in FIELDS} for r in rows]
    data.sort(key=lambda r: (float(r["Tmag"]), int(r["TIC"])))
    keep = {}
    for r in data:
        key = (r["RAJ2000"], r["DEJ2000"])
        keep.setdefault(key, r)
    data = list(keep.values())
    _, ra, dec, pa, pd, mag = np.array(
        [[float(r[k] or 0) for k in FIELDS] for r in data]
    ).T
    x, y = wcs.world_to_pixel_values(
        ra + 24.976 * pa / 3.6e6 / np.cos(np.deg2rad(dec)), dec + 24.976 * pd / 3.6e6
    )
    sel = (abs(x - 17.5) < 12) & (abs(y - 16.5) < 12)
    if export:
        with export.open("w", newline="") as fp:
            w = csv.DictWriter(fp, FIELDS, lineterminator="\n")
            w.writeheader()
            w.writerows(r for r, s in zip(data, sel) if s)
    ids = np.array([r["TIC"] for r in data])[sel]
    flux = 10 ** (0.4 * (20.44 - mag[sel]))
    stars = np.column_stack((flux, x[sel], y[sel]))
    free = (
        (mag[sel] < 13.5)
        & (abs(stars[:, 1] - 17.5) < 4.6)
        & (abs(stars[:, 2] - 16.5) < 4.6)
    )
    assert ids[free].tolist() == ["202054103", "202054065", "202054115"]
    print("TIC sources, free:", len(stars), ids[free].tolist())
    return stars[free], stars[~free]


def load(folder):
    with fits.open(folder / "stamp.fits") as f:
        a = f[1].data
        assert "tess2024357183933-s0087-1-3" in a["FFI_FILE"][1833]
        t = a["TIME"] - a["TIMECORR"]
        q = a["QUALITY"].copy()
        im = a["FLUX"].astype(float)
        w = WCS(f[2].header)
    p = np.zeros((117, 117))
    # Interpolate to detector (2049.5,675.23), 1-based physical pixels.
    for col in [1580, 2092]:
        for row in [513, 1025]:
            weight = (1 - abs(2049.5 - col) / 512) * (1 - abs(675.23 - row) / 512)
            fn = f"tess2019107181901-prf-1-3-row{row:04}-col{col:04}.fits"
            p += weight * fits.getdata(folder / fn)
    return im, t, q, w, p


def deblend(ref, prf, free, fixed, scale=1.0):
    """Keep the empirical stellar pixels after subtraction of other sources."""
    xx, yy = X[REGION], Y[REGION]
    z = ref[REGION]

    def star(f, x, y):
        return f * map_coordinates(prf, [58 + 9 * (yy - y), 58 + 9 * (xx - x)], order=1)

    faint = scale * np.sum([star(*s) for s in fixed], axis=0)

    def background(p):
        other = np.sum([star(*s) for s in p[3:-3].reshape(-1, 3)], axis=0)
        return faint + other + p[-3] + p[-2] * (xx - 17.5) + p[-1] * (yy - 16.5)

    fit = least_squares(
        lambda p: (z - background(p) - star(*p[:3])) / np.sqrt(z),
        np.r_[free.ravel(), 165.0, 0.0, 0.0],
        x_scale="jac",
    )
    assert fit.success
    return (z - background(fit.x))[CORE[REGION]]


def moving(im, ref, j, prf):
    """Only off-stencil cadences determine the moving-source prediction."""
    spline = spline_filter(prf)

    def star(p, xx, yy):
        f, x, y = p
        return f * map_coordinates(
            spline, [58 + 9 * (yy - y), 58 + 9 * (xx - x)], order=3, prefilter=False
        )

    dt = np.r_[-12:-2, 3:13]
    fits = []
    for k in dt:
        x, y = 17.53 + 0.086 * k, 17.42 - 0.049 * k
        box = (abs(X - x) < 4) & (abs(Y - y) < 4)
        obs = im[j + k][box]
        excess = obs - ref[box]

        def residual(p):
            return (excess - star(p[:3], X[box], Y[box]) - p[-1]) / np.sqrt(obs)

        fit = least_squares(
            residual, [4700.0, x, y, 0.0], loss="soft_l1", f_scale=0.45, x_scale="jac"
        )
        assert fit.success
        fits.append(fit.x[:3])
    # Quadratics in exposure number for amplitude and both positions.
    c = np.polynomial.polynomial.polyfit(dt, np.asarray(fits), 2)

    def frame(k):
        t = k + (np.arange(5) - 2) / 5
        pars = np.polynomial.polynomial.polyval(t, c).T
        return np.mean([star(p, X[CORE], Y[CORE]) for p in pars], axis=0)

    model = np.stack([frame(k) for k in range(-2, 3)])
    print("Smooth-motion aperture loss (e-/s):", H @ model.sum(axis=1))
    return model[2]


def run(args):
    im, t, q, w, p = load(args.folder)
    j = 1833
    assert (q[j - 12 : j + 13] == 0).all()
    free, fixed = catalog(
        args.from_tsv or args.catalog, w, bool(args.from_tsv), args.export
    )
    pick = j + np.r_[-135:-95, 96:136]
    ref = np.median(im[pick[q[pick] == 0]], axis=0)
    star = deblend(ref, p, free, fixed)
    body = moving(im, ref, j, p)
    raw = im[:, CORE]
    windows = np.lib.stride_tricks.sliding_window_view
    loss = windows(raw, 5, axis=0) @ H
    valid = (windows(q, 5).max(axis=1) == 0) & (abs(t[2:-2] - t[j]) > 0.35)
    valid &= (abs(np.diff(windows(t, 5), axis=1) * 86400 - 200) < 2).all(axis=1)
    event = loss[j - 2]
    print(
        "Raw stellar aperture estimate, interpolated excess, loss (e-/s):",
        star.sum(),
        (raw[j] - ref[CORE] + event).sum(),
        event.sum(),
    )
    for scale in [0.8, 1.0, 1.2]:
        rate = deblend(ref, p, free, fixed, scale).sum()
        print(
            "Fixed catalogue scale, aperture rate and depth (%):",
            scale,
            rate,
            100 * event.sum() / rate,
        )
    sd = loss[valid].std(axis=0, ddof=1)
    use = valid & (np.max(np.abs(loss) / sd, axis=1) < 5)
    print("Control windows, after outlier removal:", valid.sum(), use.sum())
    covariance = np.cov(loss[use], rowvar=False) + np.diag(body * (H @ H) / (80 * 1.98))
    L = np.linalg.cholesky(covariance)
    y = np.linalg.solve(L, event - loss[use].mean(axis=0))
    s = np.linalg.solve(L, star)
    a = np.linalg.solve(L, body)
    print(
        "Template cosine in covariance metric:",
        s @ a / np.linalg.norm(s) / np.linalg.norm(a),
    )
    for name, r in [("star", s), ("moving", a)]:
        f = (y @ r) / (r @ r)
        print(
            name,
            "fraction (%), formal scatter (%), residual quadratic form:",
            100 * f,
            100 / np.linalg.norm(r),
            np.sum((y - f * r) ** 2),
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--folder", type=Path, required=True)
    parser.add_argument(
        "--catalog", type=Path, default=Path(__file__).with_name("field_tic.csv")
    )
    parser.add_argument("--from-tsv", type=Path)
    parser.add_argument("--export", type=Path)
    run(parser.parse_args())
