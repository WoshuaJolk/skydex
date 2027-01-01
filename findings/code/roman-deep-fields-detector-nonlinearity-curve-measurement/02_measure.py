#!/usr/bin/env python3
"""Nonlinearity-curve measurement (frozen RULES.md 2026-12-14): anchor-only
Gaia calibration per (prog,filt); residual r vs predicted mag; quadratic
curvature q per (prog,filt,det) and pooled; controls C1-C8; planted test.
Reads work/muse_nonlindeep/detections_matched.parquet. Run on kurn, 1 worker."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import csv
import numpy as np
import pandas as pd

WORK = "work/muse_nonlindeep"
rng = np.random.default_rng(20261214)
det = pd.read_parquet(f"{WORK}/detections_matched.parquet")
det["det"] = det["det"].astype(int)
det["source_id"] = det["source_id"].astype(np.int64)

def star_cells(d):
    """per (source,prog,filt,det): median mag/flux, median sep, n_det"""
    g = d.groupby(["source_id", "prog", "filt", "det"], observed=True)
    out = g.agg(mag_obs=("mag", "median"), flux_med=("psf_flux", "median"),
                sep_med=("sep", "median"), n_det=("mag", "size"),
                G=("G", "first"), bp_rp=("bp_rp", "first")).reset_index()
    return out

def design_cal(G, C, cubic=False):
    cols = [np.ones_like(G), G, C, C * C]
    if cubic:
        cols.append(C ** 3)
    return np.column_stack(cols)

def fit_calibration(cells, anchor_glo=19.5, cubic=False):
    """per (prog,filt) anchor fit (Amendment A1: anchor on G, regressor side);
    returns cells with mag_pred, r and calibration rows"""
    rows = []
    cells = cells.copy()
    cells["mag_pred"] = np.nan
    for (prog, filt), idx in cells.groupby(["prog", "filt"], observed=True).groups.items():
        sub = cells.loc[idx]
        anch = sub[(sub["G"] >= anchor_glo) &
                   (sub["bp_rp"] >= -0.5) & (sub["bp_rp"] <= 3.5)]
        y = np.log10(anch["flux_med"].to_numpy(float))
        X = design_cal(anch["G"].to_numpy(float), anch["bp_rp"].to_numpy(float), cubic)
        mask = np.ones(len(anch), bool)
        coef = None
        for _ in range(3):
            coef, *_ = np.linalg.lstsq(X[mask], y[mask], rcond=None)
            resid = y - X @ coef
            sd = 1.4826 * np.median(np.abs(resid[mask] - np.median(resid[mask])))
            if sd <= 0:
                break
            mask = np.abs(resid - np.median(resid[mask])) < 4 * sd
        Xall = design_cal(sub["G"].to_numpy(float), sub["bp_rp"].to_numpy(float), cubic)
        logF = Xall @ coef
        cells.loc[idx, "mag_pred"] = 31.4 - 2.5 * logF
        rows.append(dict(prog=prog, filt=filt, anchor_glo=anchor_glo, cubic=cubic,
                         a=coef[0], b_G=coef[1], c_col=coef[2], d_col2=coef[3],
                         e_col3=coef[4] if cubic else np.nan,
                         n_anchor=len(anch), n_clipped=int((~mask).sum()),
                         rms_anchor_mag=float(np.std(31.4 - 2.5 * resid)) if len(resid) else np.nan))
    cells["r"] = cells["mag_obs"] - cells["mag_pred"]
    return cells, pd.DataFrame(rows)

def quad_q(mp, r, dets=None):
    """OLS r = alpha(+det dummies) + beta*x + q*x^2, x=mp-20, on the A2 fit
    domain 17<=mag_pred<21 (sample-truncation guard). Returns q, beta."""
    mp = np.asarray(mp, float); r = np.asarray(r, float)
    m = (mp >= 17.0) & (mp < 21.0) & np.isfinite(mp) & np.isfinite(r)
    mp, r = mp[m], r[m]
    if dets is not None:
        dets = np.asarray(dets)[m]
    x = mp - 20.0
    if dets is None:
        X = np.column_stack([np.ones_like(x), x, x * x])
        coef, *_ = np.linalg.lstsq(X, r, rcond=None)
        return coef[2], coef[1]
    dets = np.asarray(dets)
    uniq = np.unique(dets)
    cols = [(dets == u).astype(float) for u in uniq] + [x, x * x]
    X = np.column_stack(cols)
    coef, *_ = np.linalg.lstsq(X, r, rcond=None)
    return coef[-1], coef[-2]

def scramble_q(mp, r, dets, n=200, seed0=5000):
    qs = []
    mp = np.asarray(mp, float); r = np.asarray(r, float)
    m = (mp >= 17.0) & (mp < 21.0) & np.isfinite(mp) & np.isfinite(r)
    mp, r = mp[m], r[m]
    if dets is not None:
        dets = np.asarray(dets)[m]
    for i in range(n):
        rr = rng.permutation(r) if dets is None else r.copy()
        if dets is not None:
            rr = r.copy()
            for u in np.unique(dets):
                m = dets == u
                rr[m] = rng.permutation(r[m])
        qs.append(quad_q(mp, rr, dets)[0])
    return np.array(qs)

def binned(cells, keys):
    rows = []
    edges = [(17, 18), (18, 19), (19, 20), (20, 21), (21, 22)]
    for key, g in cells.groupby(keys, observed=True):
        if not isinstance(key, tuple):
            key = (key,)
        for a, b in edges:
            s = g[(g["mag_pred"] >= a) & (g["mag_pred"] < b)]["r"].to_numpy(float)
            if len(s) == 0:
                rows.append(dict(zip(keys, key), bin_lo=a, bin_hi=b, n=0, median=np.nan, se=np.nan))
            else:
                mad = np.median(np.abs(s - np.median(s)))
                rows.append(dict(zip(keys, key), bin_lo=a, bin_hi=b, n=len(s),
                                 median=float(np.median(s)),
                                 se=float(1.2533 * 1.4826 * mad / np.sqrt(len(s)))))
    return pd.DataFrame(rows)

def measurable(g):
    if len(g) < 100:
        return False
    nb = sum(int((((g["mag_pred"] >= a) & (g["mag_pred"] < b)).sum() >= 10))
             for a, b in [(17, 18), (18, 19), (19, 20), (20, 21), (21, 22)])
    span = np.percentile(g["mag_pred"], 90) - np.percentile(g["mag_pred"], 10)
    return bool(nb >= 3 and span >= 1.5)

def amplitude(g):
    b1 = g[(g["mag_pred"] >= 17) & (g["mag_pred"] < 19)]["r"]
    b2 = g[(g["mag_pred"] >= 20) & (g["mag_pred"] < 21)]["r"]
    if len(b1) < 10 or len(b2) < 10:
        return np.nan
    return float(b1.median() - b2.median())

# ---------- primary sample ----------
prim_det = det[(det["sep"] <= 0.10) & det["isolated"] &
               (det["bp_rp"] >= -0.5) & (det["bp_rp"] <= 3.5)]
cells = star_cells(prim_det)
cells, calib = fit_calibration(cells)
calib.to_csv(f"{WORK}/calibration.csv", index=False)
cells.to_parquet(f"{WORK}/star_cells_primary.parquet")
lines = [f"primary detections={len(prim_det)} star_cells={len(cells)} unique_sources={cells['source_id'].nunique()}"]
lines.append(calib.to_string(index=False))

cell_rows, pooled_rows, ctrl_rows, bin_rows = [], [], [], []
bin_rows.append(binned(cells, ["prog", "filt", "det"]))
bin_rows.append(binned(cells, ["prog", "filt"]).assign(det=-1))

# cubic-colour refit (C3a)
cells_cub, _ = fit_calibration(cells.drop(columns=["mag_pred", "r"]), cubic=True)

for (prog, filt), g in cells.groupby(["prog", "filt"], observed=True):
    # pooled
    q_pool, beta_pool = quad_q(g["mag_pred"], g["r"], g["det"].to_numpy())
    qs = scramble_q(g["mag_pred"].to_numpy(), g["r"].to_numpy(), g["det"].to_numpy())
    pooled_rows.append(dict(prog=prog, filt=filt, n=len(g), measurable=measurable(g),
                            q=q_pool, beta=beta_pool, scr_sd=float(qs.std()),
                            scr_p99=float(np.percentile(np.abs(qs), 99)),
                            amplitude=amplitude(g)))
    # C3b colour terciles (pooled, det intercepts inside tercile)
    terc = pd.qcut(g["bp_rp"], 3, duplicates="drop")
    for ti, (_, gt) in enumerate(g.groupby(terc, observed=True)):
        if len(gt) >= 50:
            qt, _ = quad_q(gt["mag_pred"], gt["r"], gt["det"].to_numpy())
            ctrl_rows.append(dict(control="C3_tercile", prog=prog, filt=filt, det=-1,
                                  subset=f"terc{ti}", n=len(gt), q=qt))
    # C8 anchor self-null (A1: G-anchor cells)
    ga = g[g["G"] >= 19.5]
    if len(ga) >= 50:
        qa, _ = quad_q(ga["mag_pred"], ga["r"], ga["det"].to_numpy())
        ctrl_rows.append(dict(control="C8_anchor_q", prog=prog, filt=filt, det=-1,
                              subset="anchor", n=len(ga), q=qa))
    # per-detector cells
    gc = cells_cub[(cells_cub["prog"] == prog) & (cells_cub["filt"] == filt)]
    for dval, gd in g.groupby("det", observed=True):
        meas = measurable(gd)
        q, beta = quad_q(gd["mag_pred"], gd["r"])
        row = dict(prog=prog, filt=filt, det=int(dval), n=len(gd), measurable=meas,
                   q=q, beta=beta, amplitude=amplitude(gd))
        if meas:
            qsc = scramble_q(gd["mag_pred"].to_numpy(), gd["r"].to_numpy(), None)
            row["scr_sd"] = float(qsc.std()); row["scr_p99"] = float(np.percentile(np.abs(qsc), 99))
            h = (gd["source_id"].to_numpy(np.int64) >> 7) & 1
            qh = [quad_q(gd["mag_pred"].to_numpy()[h == k], gd["r"].to_numpy()[h == k])[0] if (h == k).sum() >= 30 else np.nan for k in (0, 1)]
            row["q_half0"], row["q_half1"] = qh
            gd_c = gc[gc["det"] == dval]
            row["q_cubic"] = quad_q(gd_c["mag_pred"], gd_c["r"])[0] if len(gd_c) >= 30 else np.nan
            row["pass_scramble"] = bool(abs(q) > 3 * row["scr_sd"] and abs(q) > row["scr_p99"])
            row["pass_halves"] = bool(np.sign(qh[0]) == np.sign(q) and np.sign(qh[1]) == np.sign(q))
            row["pass_colour"] = bool(np.sign(row["q_cubic"]) == np.sign(q) and
                                      0.5 <= abs(row["q_cubic"]) / max(abs(q), 1e-12) <= 2.0)
            row["flag_curve"] = bool(row["pass_scramble"] and row["pass_halves"] and row["pass_colour"])
        cell_rows.append(row)

celldf = pd.DataFrame(cell_rows)
pooldf = pd.DataFrame(pooled_rows)
celldf.to_csv(f"{WORK}/curvature_per_cell.csv", index=False)
pooldf.to_csv(f"{WORK}/curvature_pooled.csv", index=False)
pd.concat(bin_rows, ignore_index=True).to_csv(f"{WORK}/binned_medians.csv", index=False)
lines.append(f"\nMEASURABLE cells={int(celldf['measurable'].sum())} flagged_curve={int(celldf.get('flag_curve', pd.Series(dtype=bool)).fillna(False).sum())}")
lines.append(pooldf.to_string(index=False))
lines.append(celldf[celldf["measurable"]].sort_values("q", key=lambda s: s.abs(), ascending=False).head(25).to_string(index=False))

# ---------- C4 anchor sensitivity (A1: G>=19.0 anchor) ----------
cells_a195, _ = fit_calibration(cells.drop(columns=["mag_pred", "r"]), anchor_glo=19.0)
for (prog, filt), g in cells_a195.groupby(["prog", "filt"], observed=True):
    q, _ = quad_q(g["mag_pred"], g["r"], g["det"].to_numpy())
    ctrl_rows.append(dict(control="C4_anchorG19.0", prog=prog, filt=filt, det=-1, subset="pooled", n=len(g), q=q))

# ---------- C5 separation sensitivity ----------
for name, dsub in [("C5_sep005", det[(det["sep"] <= 0.05) & det["isolated"] &
                                     (det["bp_rp"] >= -0.5) & (det["bp_rp"] <= 3.5)]),
                   ("C5_loose010_050", det[(det["sep"] > 0.10) & (det["sep"] <= 0.50) &
                                           (det["bp_rp"] >= -0.5) & (det["bp_rp"] <= 3.5)])]:
    cc = star_cells(dsub)
    cc, _ = fit_calibration(cc)
    for (prog, filt), g in cc.groupby(["prog", "filt"], observed=True):
        if measurable(g):
            q, _ = quad_q(g["mag_pred"], g["r"], g["det"].to_numpy())
            ctrl_rows.append(dict(control=name, prog=prog, filt=filt, det=-1, subset="pooled", n=len(g), q=q))

# median sep by mag_pred bin (centroid diagnostic, primary cells)
for (a, b) in [(17, 18), (18, 19), (19, 20), (20, 21), (21, 22)]:
    s = cells[(cells["mag_pred"] >= a) & (cells["mag_pred"] < b)]
    ctrl_rows.append(dict(control="C5_sep_by_bin", prog="ALL", filt=f"{a}-{b}", det=-1,
                          subset="median_sep", n=len(s), q=float(s["sep_med"].median()) if len(s) else np.nan))

# ---------- C6 no-isolation sensitivity ----------
cc6 = star_cells(det[(det["sep"] <= 0.10) & (det["bp_rp"] >= -0.5) & (det["bp_rp"] <= 3.5)])
cc6, _ = fit_calibration(cc6)
for (prog, filt), g in cc6.groupby(["prog", "filt"], observed=True):
    q, _ = quad_q(g["mag_pred"], g["r"], g["det"].to_numpy())
    ctrl_rows.append(dict(control="C6_no_isolation", prog=prog, filt=filt, det=-1, subset="pooled", n=len(g), q=q))

# ---------- C7 planted ----------
plant_rows = []
for (prog, filt), g in cells.groupby(["prog", "filt"], observed=True):
    mp = g["mag_pred"].to_numpy(float); r0 = g["r"].to_numpy(float); dv = g["det"].to_numpy()
    delta = np.where(mp < 20, 0.08 * ((20 - mp) / 3.0) ** 2, 0.0)
    q_real, _ = quad_q(mp, r0, dv)
    q_planted, _ = quad_q(mp, r0 + delta, dv)
    q_delta, _ = quad_q(mp, delta, dv)
    rec = q_planted - q_real
    ok = abs(rec - q_delta) <= 0.25 * abs(q_delta)
    plant_rows.append(dict(prog=prog, filt=filt, n=len(g), q_real=q_real, q_planted=q_planted,
                           q_delta_fit=q_delta, recovery=rec, pass_band=bool(ok)))
plantdf = pd.DataFrame(plant_rows)
plantdf.to_csv(f"{WORK}/planted.csv", index=False)
lines.append("\nPLANTED:\n" + plantdf.to_string(index=False))

# ---------- C9 exptime ----------
exp_lines = []
for prog in ("1049", "1062", "1084"):
    rows = list(csv.DictReader(open(f"data/index/exposures_{prog}.csv")))
    from collections import defaultdict
    byf = defaultdict(set)
    for r in rows:
        if r.get("quality", "OK") == "OK":
            byf[r["filt"]].add(r["exptime"])
    for f in sorted(byf):
        exp_lines.append(f"EXPTIME {prog} {f} {sorted(byf[f])}")
lines.append("\n" + "\n".join(exp_lines))

ctrldf = pd.DataFrame(ctrl_rows)
ctrldf.to_csv(f"{WORK}/controls.csv", index=False)
lines.append("\nCONTROLS:\n" + ctrldf.to_string(index=False))
open(f"{WORK}/summary_numbers.txt", "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
print("MEASURE_DONE")
