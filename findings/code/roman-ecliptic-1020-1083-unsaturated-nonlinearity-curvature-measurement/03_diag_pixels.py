#!/usr/bin/env python3
"""D1 bright-end diagnostic (frozen RULES: LINEAR faint-end 19<=mp<21 fit
extrapolated to bright bins, bootstrap SE with refits, 200 reps; scramble SD
of A) + P1 pixel subset (frozen: per (prog,tclass) first selected F158
exposure, dets 1/9/18, kepnonlin-form aperture/DQ checks via copied calio).
Run on kurn, 1 worker."""
import os, sys
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.path.insert(0, "code/muse_eclipticnonlin")
import numpy as np
import pandas as pd

WORK = "work/muse_eclipticnonlin"
rng = np.random.default_rng(777)
cells = pd.read_parquet(f"{WORK}/star_cells_primary.parquet")
GROUP = ["prog", "tclass", "filt"]

def lin_design(mp, dets, uniq):
    x = np.asarray(mp, float) - 20.0
    return np.column_stack([(np.asarray(dets) == u).astype(float) for u in uniq] + [x])

def excess(g):
    faint = g[(g["mag_pred"] >= 19) & (g["mag_pred"] < 21)]
    if len(faint) < 100:
        return {}
    uniq = np.unique(faint["det"].to_numpy())
    coef, *_ = np.linalg.lstsq(lin_design(faint["mag_pred"], faint["det"].to_numpy(), uniq),
                               faint["r"].to_numpy(float), rcond=None)
    out = {}
    for a, b in [(17, 18), (18, 19)]:
        s = g[(g["mag_pred"] >= a) & (g["mag_pred"] < b)]
        out[f"n_{a}_{b}"] = len(s)
        if len(s) < 20:
            out[f"excess_{a}_{b}"] = np.nan; out[f"se_{a}_{b}"] = np.nan
            continue
        out[f"excess_{a}_{b}"] = float(np.median(s["r"].to_numpy(float) -
            lin_design(s["mag_pred"], s["det"].to_numpy(), uniq) @ coef))
        vals = []
        fv = faint.reset_index(drop=True); sv = s.reset_index(drop=True)
        for _ in range(200):
            fb = fv.iloc[rng.integers(0, len(fv), len(fv))]
            sb = sv.iloc[rng.integers(0, len(sv), len(sv))]
            cb, *_ = np.linalg.lstsq(lin_design(fb["mag_pred"], fb["det"].to_numpy(), uniq),
                                     fb["r"].to_numpy(float), rcond=None)
            vals.append(float(np.median(sb["r"].to_numpy(float) -
                lin_design(sb["mag_pred"], sb["det"].to_numpy(), uniq) @ cb)))
        out[f"se_{a}_{b}"] = float(np.std(vals))
    return out

rows = []
for key, g in cells.groupby(GROUP, observed=True):
    row = dict(zip(GROUP, key)); row["n"] = len(g)
    row.update(excess(g))
    mp = g["mag_pred"].to_numpy(float); r0 = g["r"].to_numpy(float); dv = g["det"].to_numpy()
    def amp(r):
        b1 = r[(mp >= 17) & (mp < 19)]; b2 = r[(mp >= 20) & (mp < 21)]
        return float(np.median(b1) - np.median(b2)) if len(b1) >= 10 and len(b2) >= 10 else np.nan
    row["A"] = amp(r0)
    avals = []
    for _ in range(200):
        rr = r0.copy()
        for u in np.unique(dv):
            m = dv == u
            rr[m] = rng.permutation(r0[m])
        avals.append(amp(rr))
    row["A_scramble_sd"] = float(np.nanstd(avals))
    rows.append(row); print("diag done", key, flush=True)
diag = pd.DataFrame(rows)
diag.to_csv(f"{WORK}/bright_excess_diag.csv", index=False)
print(diag.round(4).to_string(index=False), flush=True)

# ---------- P1 pixel subset ----------
import calio
det = pd.read_parquet(f"{WORK}/detections_matched.parquet")
expdf = pd.read_csv(f"{WORK}/exposures_full.csv", dtype={"prog": str})
units = []
for (prog, tc), g in expdf[expdf["filt"] == "F158"].groupby(["prog", "tclass"]):
    e = sorted(g["exp"].astype(str))[0]
    units.append((str(prog), str(tc), e))
print("pixel units (prog,tclass,exp):", units, flush=True)
prows = []
for prog, tc, exp in units:
    sub = det[(det["prog"] == prog) & (det["tclass"] == tc) & (det["filt"] == "F158") &
              (det["exp"] == exp) & (det["det"].isin([1, 9, 18])) &
              (det["mag"] >= 17) & (det["mag"] <= 20) & (det["nn_distance"] > 2) &
              (det["sep"] <= 0.10) & det["isolated"] &
              (det["x_psf"] >= 30) & (det["x_psf"] <= 4066) & (det["y_psf"] >= 30) & (det["y_psf"] <= 4066)]
    # cap 12 stars per detector (frozen order: brightest first, deterministic)
    sub = (sub.sort_values(["det", "mag"])
           .groupby("det", observed=True).head(12))
    print(f"{prog} {tc} {exp}: candidate stars={len(sub)}", flush=True)
    for dval in (1, 9, 18):
        sd = sub[sub["det"] == dval]
        filt_l = "f158"
        key_l2 = f"roman/public/{prog}/L2/{exp}_wfi{int(dval):02d}_{filt_l}_cal.asdf"
        arr = meta = None; err = ""
        try:
            arr, meta = calio.read_cal(key_l2, names=("data", "dq"))
        except Exception as e:
            err = f"{type(e).__name__}: {e}"
        for _, u in sd.iterrows():
            rec = dict(prog=prog, tclass=tc, filt="F158", exp=exp, det=int(dval),
                       x_psf=float(u["x_psf"]), y_psf=float(u["y_psf"]), mag=float(u["mag"]),
                       psf_flux=float(u["psf_flux"]), source_id=int(u["source_id"]),
                       mag_pred=np.nan, r_cat=np.nan, key=key_l2, err=err)
            # catalogue residual for this star-cell if present
            cc = cells[(cells["source_id"] == int(u["source_id"])) & (cells["prog"] == prog) &
                       (cells["tclass"] == tc) & (cells["filt"] == "F158") & (cells["det"] == int(dval))]
            if len(cc):
                rec["mag_pred"] = float(cc["mag_pred"].iloc[0]); rec["r_cat"] = float(cc["r"].iloc[0])
            if arr is None:
                rec.update(pixel_pass=False, peak_njy_pix=np.nan, sat_dq_5x5=np.nan,
                           nonlin_dq_5x5=np.nan, aper8_over_psf=np.nan)
            else:
                data = arr["data"].astype(float) * meta["njy_per_pix"]
                dq = arr["dq"]
                finite = np.isfinite(data[::4, ::4])
                sky = float(np.median(data[::4, ::4][finite])) if finite.any() else np.nan
                cx = int(round(float(u["x_psf"]))); cy = int(round(float(u["y_psf"])))
                H, Wd = data.shape
                y0, y1 = max(0, cy - 2), min(H, cy + 3); x0, x1 = max(0, cx - 2), min(Wd, cx + 3)
                stamp = data[y0:y1, x0:x1] - sky
                dstamp = dq[y0:y1, x0:x1]
                peak = float(np.nanmax(stamp)) if np.isfinite(stamp).any() else np.nan
                yy, xx = np.mgrid[max(0, cy - 8):min(H, cy + 9), max(0, cx - 8):min(Wd, cx + 9)]
                subd = data[yy.min():yy.max() + 1, xx.min():xx.max() + 1] - sky
                rr = np.sqrt((xx - float(u["x_psf"])) ** 2 + (yy - float(u["y_psf"])) ** 2)
                aper8 = float(np.nansum(np.where(np.isfinite(subd) & (rr <= 8.0), subd, 0.0)))
                rec.update(sky_njy_pix=sky, peak_njy_pix=peak,
                           sat_dq_5x5=bool(((dstamp & 2) != 0).any()),
                           nonlin_dq_5x5=bool(((dstamp & 65536) != 0).any()),
                           aper8_njy=aper8, aper8_over_psf=aper8 / float(u["psf_flux"]) if float(u["psf_flux"]) > 0 else np.nan)
                rec["pixel_pass"] = bool(np.isfinite(peak) and not rec["sat_dq_5x5"] and
                                         0.7 <= rec["aper8_over_psf"] <= 1.4)
            prows.append(rec)
P = pd.DataFrame(prows)
P.to_csv(f"{WORK}/pixel_subset.csv", index=False)
summ_rows = []
for (prog, tc), g in P.groupby(["prog", "tclass"], observed=True):
    summ_rows.append(dict(prog=prog, tclass=tc, n_attempted=len(g),
                          n_pass=int(g["pixel_pass"].fillna(False).sum()),
                          n_sat_dq=int(g["sat_dq_5x5"].fillna(False).astype(bool).sum()) if "sat_dq_5x5" in g else 0,
                          median_aper8_over_psf=float(g["aper8_over_psf"].median()) if len(g) else np.nan,
                          n_errors=int((g["err"] != "").sum()) if "err" in g else 0))
S = pd.DataFrame(summ_rows)
S.to_csv(f"{WORK}/pixel_summary.csv", index=False)
print(S.to_string(index=False), flush=True)
print("DIAG_PIXELS_DONE")
