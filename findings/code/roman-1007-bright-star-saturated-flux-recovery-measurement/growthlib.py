import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np


def robust_sigma(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    if len(x) < 3:
        return float("nan")
    return float(1.4826 * np.median(np.abs(x - np.median(x))))


def _grid(shape, cx, cy):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]]
    return np.hypot(xx - cx, yy - cy)


def aperture_flux(data, cx, cy, r, bkg):
    """Sum(data-bkg) inside circle radius r (px) about (cx,cy) in data coords."""
    rr = _grid(data.shape, cx, cy)
    m = rr <= r
    vals = data[m] - bkg
    return float(np.nansum(vals)), int(m.sum()), int(np.isfinite(data[m]).sum())


def growth_curve(data, cx, cy, radii, ann_in, ann_out):
    """Background from annulus median; returns (bkg, fluxes dict, valid_frac dict)."""
    rr = _grid(data.shape, cx, cy)
    ann = (rr >= ann_in) & (rr < ann_out) & np.isfinite(data)
    bkg = float(np.median(data[ann])) if ann.sum() >= 20 else 0.0
    fluxes, valid = {}, {}
    for r in radii:
        # only radii fully inside the stamp are meaningful
        if cx - r < 0 or cy - r < 0 or cx + r > data.shape[1] - 1 or cy + r > data.shape[0] - 1:
            continue
        f, n_tot, n_fin = aperture_flux(data, cx, cy, float(r), bkg)
        fluxes[float(r)] = f
        valid[float(r)] = n_fin / max(n_tot, 1)
    return bkg, fluxes, valid


def dq_counts(dq, cx, cy, r):
    """DQ SATURATED is bit 1 (value 2), DO_NOT_USE bit 0 (value 1) (Kepler precedent)."""
    rr = _grid(dq.shape, cx, cy)
    m = rr <= r
    sat = int(((dq[m] & 2) > 0).sum())
    dnu = int(((dq[m] & 1) > 0).sum())
    return sat, dnu
