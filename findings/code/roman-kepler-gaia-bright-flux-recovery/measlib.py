import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Aperture-growth + bleed-corridor estimator (frozen in RULES.md).
data_njy: 2D float array (nJy/pix, already scaled). dq: uint array or None.
neighbours: list of (x, y) catalogue centres in same detector (excluding target).
cx_float, cy_float: target centre. sky: scalar nJy/pix subtracted.
Returns dict of disk sums, corridor sums, headline flux, masks, diagnostics.
Pixel (col, row) = (x, y) with array index [row, col] = [y, x]."""
import numpy as np

DISK_R = [3.0, 5.0, 8.0, 12.0, 20.0, 35.0, 60.0, 100.0]
CORR_HALF_W = 2          # columns cx-2..cx+2
CORR_OUT = 100           # corridor segments start beyond disk R=100
CORR_MAX = 300

def measure_stamp(data_njy, dq, neighbours, cx, cy, sky):
    H, W = data_njy.shape
    cxi, cyi = int(round(cx)), int(round(cy))
    x0 = max(0, cxi - 315); x1 = min(W, cxi + 316)
    y0 = max(0, cyi - 315); y1 = min(H, cyi + 316)
    sub = data_njy[y0:y1, x0:x1].astype(np.float64) - float(sky)
    yy, xx = np.mgrid[y0:y1, x0:x1]
    dx = xx.astype(np.float64) - float(cx)
    dy = yy.astype(np.float64) - float(cy)
    r = np.sqrt(dx * dx + dy * dy)
    finite = np.isfinite(sub)
    # neighbour mask within window
    nmask = np.zeros(sub.shape, dtype=bool)
    for (nx, ny) in neighbours:
        if not (x0 - 8 <= nx < x1 + 8 and y0 - 8 <= ny < y1 + 8):
            continue
        d2 = (xx - float(nx)) ** 2 + (yy - float(ny)) ** 2
        nmask |= d2 <= 36.0  # within 6 pix
    # target core exemption: within 10 pix of centre never neighbour-masked
    core = r <= 10.0
    nmask &= ~core
    use = finite & ~nmask
    vals = np.where(use, sub, 0.0)
    out = {}
    for R in DISK_R:
        m = (r <= R)
        out[f"disk{int(R)}"] = float(vals[m].sum())
        out[f"disk{int(R)}_maskfrac"] = float((nmask & m).sum() / max(1, m.sum()))
        out[f"disk{int(R)}_npix"] = int(m.sum())
    # corridor: |col-(cxi)|<=2 using integer columns -> use xx-cxi
    col = np.abs(xx - cxi) <= CORR_HALF_W
    dyi = yy - cyi
    cor_p = col & (dyi > CORR_OUT) & (dyi <= CORR_MAX)
    cor_m = col & (dyi < -CORR_OUT) & (dyi >= -CORR_MAX)
    cor = cor_p | cor_m
    out["corr_plus"] = float(vals[cor_p].sum())   # -y/+y column corridor beyond R=100
    out["corr_minus"] = float(vals[cor_m].sum())
    # row corridor: rows cy-2..cy+2, dx beyond 100..300 (both signs; Amendment A1)
    rowm = np.abs(yy - cyi) <= CORR_HALF_W
    rcor_p = rowm & (dx > CORR_OUT) & (dx <= CORR_MAX)
    rcor_m = rowm & (dx < -CORR_OUT) & (dx >= -CORR_MAX)
    out["rowcorr_plus"] = float(vals[rcor_p].sum())
    out["rowcorr_minus"] = float(vals[rcor_m].sum())
    out["rowcorr"] = out["rowcorr_plus"] + out["rowcorr_minus"]
    cor_all = cor | rcor_p | rcor_m
    out["corr_maskfrac"] = float((nmask & cor_all).sum() / max(1, cor_all.sum()))
    out["corr_npix"] = int(cor_all.sum())
    out["rowcorr_maskfrac"] = out["corr_maskfrac"]
    out["F_rec"] = out["disk100"] + out["corr_plus"] + out["corr_minus"] + out["rowcorr"]
    cor60 = (col & ((np.abs(dyi) > 60) & (np.abs(dyi) <= CORR_MAX))) | (rowm & ((np.abs(dx) > 60) & (np.abs(dx) <= CORR_MAX)))
    out["F_rec60"] = out["disk60"] + float(vals[cor60].sum())
    # core diagnostics in original-image coordinates (window covers them)
    cm = (np.abs(xx - cxi) <= 2) & (np.abs(yy - cyi) <= 2)
    cmask = cm & np.isfinite(data_njy[y0:y1, x0:x1] - float(sky)) if False else cm
    core_vals = (data_njy[y0:y1, x0:x1].astype(np.float64) - float(sky))[cm]
    out["peak5"] = float(np.nanmax(core_vals)) if core_vals.size else float("nan")
    if dq is not None:
        dqs = dq[y0:y1, x0:x1]
        m5 = (r <= 5.0)
        out["n_satdq_r5"] = int(((dqs & 2) != 0)[m5].sum())
        out["frac_satdq_r5"] = float(((dqs & 2) != 0)[m5].mean()) if m5.any() else 0.0
        out["peakdq"] = int(dqs[cm].max()) if cm.any() else 0
    else:
        out["n_satdq_r5"] = -1; out["frac_satdq_r5"] = -1.0; out["peakdq"] = -1
    out["sky"] = float(sky)
    out["window"] = (x0, y0, x1, y1)
    # NaN diagnostics (Amendment A4): saturated cores can be partly non-finite in L2;
    # those pixels contribute 0 to sums, so flag targets losing core pixels.
    m100 = (r <= 100.0); m5 = (r <= 5.0); m11 = (r <= 5.5)
    out["nanfrac_disk100"] = float((~finite[m100]).mean()) if m100.any() else 0.0
    out["nanfrac_r5"] = float((~finite[m5]).mean()) if m5.any() else 0.0
    out["nanfrac_core11"] = float((~finite[m11]).mean()) if m11.any() else 0.0
    return out

def sky_median_sample(data_njy):
    s = data_njy[::4, ::4]
    f = s[np.isfinite(s)]
    return float(np.median(f)) if f.size else float("nan")

def neighbours_for(exp, det):
    import pandas as pd
    d = pd.read_parquet(f"work/pm/kepler1087/roman/{exp}_f146.parquet",
                        columns=["x_psf", "y_psf", "det"])
    d = d[(d["det"] == int(det)) & np.isfinite(d["x_psf"]) & np.isfinite(d["y_psf"])]
    return list(zip(d["x_psf"].to_numpy(dtype=float), d["y_psf"].to_numpy(dtype=float)))

def l2_key(exp, det):
    return f"roman/public/1087/L2/{exp}_wfi{int(det):02d}_f146_cal.asdf"

def measure_rows(rows, label=""):
    """rows: iterable of dicts with exp, det, x, y (and id fields copied through).
    Groups by (exp, det), reads each L2 image once via calio range reads."""
    import calio as calio_mod
    rows = [dict(r) for r in rows]
    order = sorted(range(len(rows)), key=lambda i: (str(rows[i]["exp"]), int(rows[i]["det"])))
    results = [None] * len(rows)
    cur_key = None; cur_data = None; cur_dq = None; cur_sky = None; cur_meta = None; cur_nb = None
    for n, i in enumerate(order):
        r = rows[i]
        key = (str(r["exp"]), int(r["det"]))
        try:
            if key != cur_key:
                arr, meta = calio_mod.read_cal(l2_key(*key), names=("data", "dq"))
                scale = float(meta["njy_per_pix"])
                cur_data = arr["data"].astype(np.float64) * scale
                cur_dq = arr["dq"]
                cur_sky = sky_median_sample(cur_data)
                cur_meta = meta
                cur_nb = neighbours_for(key[0], key[1])
                cur_key = key
                print(f"[{label}] {n+1}/{len(rows)} loaded {key} detmeta={meta.get('detector')} elt={meta.get('element')} sky={cur_sky:.3f} nnb={len(cur_nb)}", flush=True)
            nb = [(nx, ny) for (nx, ny) in cur_nb if abs(nx - float(r["x"])) > 1 or abs(ny - float(r["y"])) > 1]
            m = measure_stamp(cur_data, cur_dq, nb, float(r["x"]), float(r["y"]), cur_sky)
            m.pop("window", None)
            out = dict(r); out.update(m)
            out["l2_detector"] = cur_meta.get("detector"); out["l2_element"] = cur_meta.get("element")
            out["njy_per_pix"] = float(cur_meta["njy_per_pix"])
            results[i] = out
        except Exception as e:
            out = dict(r); out["error"] = f"{type(e).__name__}: {e}"
            results[i] = out
            print(f"[{label}] ERROR {key} {r.get('source_id')}: {e}", flush=True)
    return results
