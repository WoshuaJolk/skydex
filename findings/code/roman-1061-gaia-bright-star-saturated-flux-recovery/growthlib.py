"""Aperture growth for saturated stars. Adapted from
code/muse_1026brightflux/growthlib.py (sibling agent), extended with:
- bleed-excluded annulus background (strips |dx|<=5 or |dy|<=5 excluded),
- rectangle (bleed) apertures along both axes,
- union aperture flux (circle OR column rectangle).
DQ SATURATED = bit 1 (value 2), DO_NOT_USE = bit 0 (value 1).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np


def robust_sigma(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) < 3: return float("nan")
    return float(1.4826 * np.median(np.abs(x - np.median(x))))


def _grid(shape, cx, cy):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]]
    return xx - cx, yy - cy


def measure_stamp(data, dq, cx, cy, radii, ann_in, ann_out, rect_Ls=(10, 25, 50, 85), rect_hw=3):
    """data/dq: stamp arrays; (cx,cy) centre in stamp coords (x=col, y=row).
    Returns dict with bkg, circle fluxes, rectY/rectX fluxes, union fluxes, dq counts, peak.
    A flux is NaN when its aperture is not fully inside the stamp."""
    dx, dy = _grid(data.shape, cx, cy)
    r = np.hypot(dx, dy)
    fin = np.isfinite(data)
    ann = (r >= ann_in) & (r < ann_out) & fin & (np.abs(dx) > 5) & (np.abs(dy) > 5)
    bkg = float(np.median(data[ann])) if ann.sum() >= 20 else float(np.nanmedian(data))
    sub = data - bkg
    out = dict(bkg=bkg, ann_n=int(ann.sum()))
    circ = {}
    for rad in radii:
        rad = float(rad)
        if cx - rad < 0 or cy - rad < 0 or cx + rad > data.shape[1] - 1 or cy + rad > data.shape[0] - 1:
            circ[rad] = np.nan; continue
        m = r <= rad
        circ[rad] = float(np.nansum(sub[m]))
        out[f"valid_r{rad:g}"] = float(fin[m].mean())
    out["circ"] = circ
    for axis in ("Y", "X"):
        d = {}
        for L in rect_Ls:
            L = float(L)
            if axis == "Y":
                m = (np.abs(dx) <= rect_hw) & (np.abs(dy) <= L)
                inside = (cx - rect_hw >= 0 and cx + rect_hw <= data.shape[1] - 1 and cy - L >= 0 and cy + L <= data.shape[0] - 1)
            else:
                m = (np.abs(dy) <= rect_hw) & (np.abs(dx) <= L)
                inside = (cy - rect_hw >= 0 and cy + rect_hw <= data.shape[0] - 1 and cx - L >= 0 and cx + L <= data.shape[1] - 1)
            d[float(L)] = float(np.nansum(sub[m])) if inside else np.nan
        out[f"rect{axis}"] = d
    # union circle85(or largest complete) + rectY same L
    for L in rect_Ls:
        L = float(L)
        mc = r <= L; mr = (np.abs(dx) <= rect_hw) & (np.abs(dy) <= L)
        inside = (cy - L >= 0 and cy + L <= data.shape[0] - 1 and cx - L >= 0 and cx + L <= data.shape[1] - 1)
        out[f"unionY{L:g}"] = float(np.nansum(sub[mc | mr])) if inside else np.nan
    if dq is not None:
        sat = (dq & 2) > 0; dnu = (dq & 1) > 0
        out["dq_sat_r366"] = int(sat[r <= 3.6649].sum())
        out["dq_sat_r733"] = int(sat[r <= 7.3298].sum())
        out["dq_sat_r20"] = int(sat[r <= 20].sum())
        out["dq_dnu_r20"] = int(dnu[r <= 20].sum())
        out["dq_sat_rectY85"] = int(sat[(np.abs(dx) <= rect_hw) & (np.abs(dy) <= 85)].sum()) if (abs(dx) <= rect_hw).any() else np.nan
    m20 = r <= 20
    out["peak20"] = float(np.nanmax(data[m20])) if fin[m20].any() else np.nan
    return out
