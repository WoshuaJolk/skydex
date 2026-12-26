"""Independent TESS aperture test at the published occultation frame.

Run from a new working directory. The first call needs --fetch.
Data are read from data/ by default. All output goes to the working directory.
"""
import argparse
import csv
from pathlib import Path
import shutil
import subprocess
from zipfile import ZipFile

from astropy.io import fits
from astropy.wcs import WCS
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.ndimage import convolve1d, map_coordinates
from scipy.optimize import least_squares

TESSCUT = ("https://mast.stsci.edu/tesscut/api/v0.1/astrocut?"
           "ra=101.409570&dec=11.781209&y=35&x=35&units=px&sector=87")
PRFROOT = "https://archive.stsci.edu/missions/tess/models/prf_fitsfiles/start_s0004/cam1_ccd3/"
EVENT = "tess2024357183933-s0087-1-3-0284-s_ffi"
OTHER = "tess2024366165252-s0087-1-3-0284-s_ffi"
YY, XX = np.mgrid[:35, :35]
CUT = np.s_[15:21, 15:21]
CORE = (abs(XX[CUT] - 17.5) < 2) & (abs(YY[CUT] - 17.5) < 2)


def get(url, dest, fetch):
    if dest.exists():
        return
    if not fetch:
        raise FileNotFoundError(f"{dest} absent. Run with --fetch.")
    tmp = dest.with_suffix(".part")
    subprocess.run(["curl", "-q", "--proto", "=https", "--proto-redir", "=https",
                    "--retry", "2", "--max-time", "360", "-fsSL", url,
                    "-o", str(tmp)], check=True)
    tmp.replace(dest)


def inputs(folder, fetch):
    folder.mkdir(parents=True, exist_ok=True)
    dest = folder / "stamp.fits"
    if not dest.exists():
        get(TESSCUT, folder / "s87.zip", fetch)
        with ZipFile(folder / "s87.zip") as archive:
            member, = [n for n in archive.namelist()
                       if n.endswith(".fits") and "s0087-1-3" in n]
            tmp = dest.with_suffix(".tmp")
            with archive.open(member) as src, tmp.open("wb") as sink:
                shutil.copyfileobj(src, sink)
            tmp.replace(dest)
    with fits.open(dest) as hd:
        tb = hd[1].data
        im = tb["FLUX"].copy()
        err = tb["FLUX_ERR"][:, 16:20, 16:20].astype(float)
        t = tb["TIME"] - tb["TIMECORR"]
        quality = tb["QUALITY"].copy()
        files = np.char.strip(np.array(tb["FFI_FILE"], dtype=str))
        j, = np.flatnonzero(files == EVENT)
        alt, = np.flatnonzero(files == OTHER)
        assert im.shape[1:] == (35, 35)
        assert (hd[1].header["1CRV5P"], hd[1].header["2CRV5P"]) == (2032, 658)
        print("Centre (zero based)", WCS(hd[2].header).world_to_pixel_values(101.409570, 11.781209))
    # Detector column and row of the target and 9x oversampled PRF grid.
    dx = (2032 + 17.5 - 1580) / 512
    dy = (658 + 17.2 - 513) / 512
    prf = np.zeros((117, 117))
    for a, row in [(1-dy, 513), (dy, 1025)]:
        for b, col in [(1-dx, 1580), (dx, 2092)]:
            name = f"tess2019107181901-prf-1-3-row{row:04}-col{col:04}.fits"
            get(PRFROOT + name, folder / name, fetch)
            prf += fits.getdata(folder / name) * a * b
    return im, err, t, quality, j, alt, prf


def kernel(radius, degree):
    # Prediction at zero from equally weighted flanking samples, minus observed.
    z = np.r_[-radius:0, 1:radius+1]
    coef = np.linalg.pinv(np.vander(z, degree + 1))[-1]
    return np.insert(coef, radius, -1.)


def good(q, t, n):
    ok = np.zeros(len(q), bool)
    valid = (q == 0) & np.isfinite(t)
    ok[n:-n] = (sliding_window_view(valid, 2*n+1).all(axis=1)
                & sliding_window_view(abs(np.diff(t) * 86400 - 200) < 2, 2*n).all(axis=1))
    return ok


def scene(im, j, q, prf, out):
    def response(x, y):
        return map_coordinates(prf, [58+9*(YY-y), 58+9*(XX-x)], order=1)

    def predict(p):
        return sum(a * response(x, y) for a, x, y in p.reshape(-1, 3))

    def full(p):
        return p[-3] + (XX-17)*p[-2] + (YY-17)*p[-1] + predict(p[:-3])

    def derive(p):
        derivs = []
        for k in (1, 2):
            plus, minus = p.copy(), p.copy()
            plus[k::3] += .03
            minus[k::3] -= .03
            derivs.append((predict(plus) - predict(minus))[CUT] / .06)
        return np.stack(derivs)

    # Estimate a stationary scene outside the moving asteroid's passage.
    # Subtract the bright neighbour and the fitted plane from the empirical
    # image, retaining the star's empirical pixel distribution.
    def fit_field(indices, radius):
        use = indices[q[indices] == 0]
        assert len(use) >= len(indices)*.95
        ref = np.nanmedian(im[use], axis=0)
        region = (abs(XX-17.5) < radius) & (abs(YY-16.5) < radius)
        start = [21000, 17.47, 17.22, 19400, 19, 14, 192, 0, 0]
        fit = least_squares(lambda p: ((full(p)-ref)/np.sqrt(ref))[region],
                            start, x_scale="jac")
        assert fit.success
        p = fit.x
        target = (ref - (full(p) - predict(p[:3])))[CUT]
        return ref, p, target

    ref, params, target = fit_field(j + np.r_[-120:-75, 76:121], 5)
    weights = CORE / target[CORE].sum()
    base = np.einsum("ijk,i->jk", im[j + np.r_[-2,-1,1,2], 15:21, 15:21].astype(float),
                     [-1/6, 2/3, 2/3, -1/6])
    # The moving source fit is used only to estimate a local pointing
    # derivative for guide.py. It cannot constrain a chord in this large PSF.
    body = least_squares(lambda p: ((predict(p)[CUT] - (base-ref[CUT]))
                                    / np.sqrt(base)).ravel(), [5000, *params[1:3]], x_scale="jac")
    assert body.success and np.min(target[CORE]) > 0
    np.savez(out, target=np.maximum(0, target), total=base, weights=weights,
             target_dxy=derive(params[:3]), total_dxy=derive(np.r_[params[:-3], body.x]))
    test = [fit_field(j + np.r_[-d-20:-d, d+1:d+21], r)[2][CORE].sum()
            for d in (60, 85, 100) for r in (4, 5, 6, 7)]
    print("Reference count rate, alternate fits", target[CORE].sum(), min(test), max(test))
    return target


def write(name, fields, rows):
    with open(name, "w", newline="") as f:
        w = csv.writer(f, lineterminator=chr(10))
        w.writerow(fields.split(","))
        w.writerows(rows)


def mad(a):
    return 1.482602 * np.nanmedian(abs(a - np.nanmedian(a)))


def measure(im, err, t, q, j, alt, target):
    raw = im[:, 15:21, 15:21].astype(float)
    rates = raw[:, CORE].sum(axis=1)
    calib = target[CORE].sum()
    grid = []
    for n, degree in [(2, 2), (1, 0), (3, 2), (4, 2), (6, 2), (8, 2),
                      (10, 2), (5, 4), (6, 4), (8, 4), (10, 4), (12, 4), (16, 6)]:
        h = kernel(n, degree)
        assert good(q, t, n)[[j, alt]].all()
        valid = good(q, t, n) & (abs(t-t[j]) > .35)
        for side in ([4, 2, 6] if n in (2, 4) else [4]):
            box = ((abs(XX[CUT]-17.5) < side/2) & (abs(YY[CUT]-17.5) < side/2))
            denom = target[box].sum()
            d = convolve1d(raw[:, box].sum(axis=1), h) * 100 / denom
            grid.append([n, degree, side, int(valid.sum()), *np.round(
                [d[j], d[alt], mad(d[valid]), max(d[valid])], 6)])
    write("filters.csv", "flank,degree,side,controls,event_pct,other_pct,mad_pct,max_pct", grid)
    h = kernel(2, 2)
    delta = convolve1d(rates, h)
    ix = np.arange(len(im))
    valid = good(q, t, 2) & (abs(t - t[j]) > .35)
    near = good(q, t, 2) & (abs(ix-j) <= 30) & (abs(ix-j) > 2)
    noise = np.sqrt(np.sum(err[j-2:j+3]**2 * h[:, None, None]**2))
    print("Indices", j, alt, "measured losses e/s", delta[j], delta[alt])
    print("Far controls", valid.sum(), max(delta[valid]), mad(delta[valid]))
    print("Close controls", near.sum(), max(delta[near]), mad(delta[near]))
    print("FFI independent-pixel noise check e/s", noise)
    keep = valid | (abs(ix-j) <= 30)
    write("cadences.csv", "row,raw_e_s,loss_e_s,loss_pct",
          ([i, *np.round([rates[i], delta[i], 100 * delta[i]/calib], 5)] for i in ix[keep]))
    np.savez("frames.npz", loss=convolve1d(raw, h, axis=0)[[j, alt]], target=target)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--folder", type=Path, default=Path("data"))
    p.add_argument("--fetch", action="store_true")
    args = p.parse_args()
    im, err, t, q, j, alt, prf = inputs(args.folder, args.fetch)
    target = scene(im, j, q, prf, "scene.npz")
    measure(im, err, t, q, j, alt, target)


if __name__ == "__main__":
    main()
