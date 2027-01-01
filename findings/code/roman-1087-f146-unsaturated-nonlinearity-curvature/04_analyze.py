import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
"""Headline bins + slopes + controls C1-C4, C6. Frozen RULES 2026-12-14 (+A1)."""
import json
import numpy as np, pandas as pd

W = "work/muse_kepnonlin"
U = pd.read_parquet(f"{W}/units_fit.parquet")
M = U[U["meas"]].copy()
EDGES = [15, 16, 17, 18, 19, 20]
M["bin"] = pd.cut(M["mag_pred"], EDGES, right=False)
print("meas units:", len(M), flush=True)

def med_stats(v):
    v = np.asarray(v, float); v = v[np.isfinite(v)]
    n = len(v)
    if n == 0:
        return dict(n=0, median=np.nan, mad=np.nan, se_median=np.nan)
    med = float(np.median(v)); mad = float(1.4826 * np.median(np.abs(v - med)))
    return dict(n=int(n), median=med, mad=mad, se_median=float(mad / np.sqrt(n)) if n else np.nan)

def ols_k(x, y):
    """fit y = alpha - k*x with iterative 3-sigma (MAD) clipping (A6);
    return alpha, k, se_k on the final clipped sample."""
    x = np.asarray(x, float); y = np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y); x, y = x[ok], y[ok]
    n = len(x)
    if n < 3:
        return np.nan, np.nan, np.nan
    keep = np.ones(n, bool)
    coef = np.array([np.nan, np.nan])
    for _ in range(3):
        X = np.column_stack([np.ones(int(keep.sum())), x[keep]])
        coef, res, *_ = np.linalg.lstsq(X, y[keep], rcond=None)
        r = y - (coef[0] + coef[1] * x)
        med = np.median(r[keep]); sig = 1.4826 * np.median(np.abs(r[keep] - med))
        if not np.isfinite(sig) or sig <= 0:
            break
        nk = np.abs(r - med) <= 3.0 * sig
        if nk.sum() == keep.sum() or nk.sum() < 3:
            keep = nk if nk.sum() >= 3 else keep
            break
        keep = nk
    X = np.column_stack([np.ones(int(keep.sum())), x[keep]])
    coef, res, *_ = np.linalg.lstsq(X, y[keep], rcond=None)
    r = y[keep] - X @ coef
    s2 = float(r @ r) / max(int(keep.sum()) - 2, 1)
    cov = s2 * np.linalg.inv(X.T @ X)
    return float(coef[0]), float(-coef[1]), float(np.sqrt(cov[1, 1]))

# --- pooled + per-detector bin medians (by PREDICTED mag; differential to [19,20)) ---
rows = []
cal_med_pool = med_stats(M.loc[(M["mag_pred"] >= 19) & (M["mag_pred"] < 20), "logR"])["median"]
for b in range(5):
    lo, hi = EDGES[b], EDGES[b + 1]
    s = med_stats(M.loc[(M["mag_pred"] >= lo) & (M["mag_pred"] < hi), "logR"])
    rows.append({"scope": "pooled", "det": 0, "bin_lo": lo, "bin_hi": hi, **s,
                 "dlogR": s["median"] - cal_med_pool})
perdet_rows = []
cal_by_det = {}
for det in range(1, 19):
    sub = M[M["det"] == det]
    cm = med_stats(sub.loc[(sub["mag_pred"] >= 19) & (sub["mag_pred"] < 20), "logR"])
    cal_by_det[det] = cm
    for b in range(5):
        lo, hi = EDGES[b], EDGES[b + 1]
        s = med_stats(sub.loc[(sub["mag_pred"] >= lo) & (sub["mag_pred"] < hi), "logR"])
        perdet_rows.append({"det": det, "bin_lo": lo, "bin_hi": hi, **s,
                            "cal_median": cm["median"], "cal_se": cm["se_median"],
                            "dlogR": s["median"] - cm["median"]})
bins_pool = pd.DataFrame(rows); bins_det = pd.DataFrame(perdet_rows)
bins_pool.to_csv(f"{W}/bins_pooled.csv", index=False)
bins_det.to_csv(f"{W}/bins_perdet.csv", index=False)
print(bins_pool.to_string(), flush=True)

# --- slopes ---
sel15 = M["mag_pred"] >= 15.0
a_pool, k_pool, se_pool = ols_k(M.loc[sel15, "x"], M.loc[sel15, "logR"])
krows = []
for det in range(1, 19):
    sub = M[(M["det"] == det) & sel15]
    a, k, se = ols_k(sub["x"], sub["logR"])
    krows.append({"det": det, "n": int(len(sub)), "alpha": a, "k": k, "se_k": se,
                  "cal_offset": cal_by_det[det]["median"], "cal_se": cal_by_det[det]["se_median"]})
kdet = pd.DataFrame(krows); kdet.to_csv(f"{W}/k_perdet.csv", index=False)
print("pooled k:", k_pool, "+-", se_pool, flush=True)
print(kdet.to_string(), flush=True)

# --- C1 faint offsets chi2 ---
offs = np.array([cal_by_det[d]["median"] for d in range(1, 19)])
ses = np.array([cal_by_det[d]["se_median"] for d in range(1, 19)])
okc = np.isfinite(offs) & np.isfinite(ses) & (ses > 0)
wmean = float(np.average(offs[okc], weights=1 / ses[okc] ** 2)) if okc.any() else np.nan
chi2 = float(np.sum(((offs[okc] - wmean) / ses[okc]) ** 2)) if okc.any() else np.nan
c1 = {"n_det": int(okc.sum()), "weighted_mean_offset": wmean, "chi2": chi2,
      "dof": int(okc.sum() - 1), "offset_min": float(np.nanmin(offs)) if okc.any() else None,
      "offset_max": float(np.nanmax(offs)) if okc.any() else None}

# --- C2 scramble within (det x bp tertile) ---
rng = np.random.default_rng(20261214)
Mm = M[sel15].reset_index(drop=True)
ter = pd.qcut(Mm["dr4_bp_rp"], 3, labels=False, duplicates="drop").to_numpy(int)
strat = (Mm["det"].to_numpy(int) - 1) * 3 + ter
order = np.argsort(strat, kind="stable")
strat_sorted = strat[order]
bounds = np.flatnonzero(np.r_[True, strat_sorted[1:] != strat_sorted[:-1], True])
logF_rom = np.log10(Mm["F_roman"].to_numpy(float))
logF_pred = np.log10(Mm["F_pred"].to_numpy(float))
x_all = Mm["x"].to_numpy(float)
det_idx = (Mm["det"].to_numpy(int) - 1)

def k_from_xy(x, y, det_idx, groups):
    out = {}
    # pooled
    out["pooled"] = ols_k(x, y)[1]
    ks = []
    for g in groups:
        m_ = det_idx == g
        ks.append(ols_k(x[m_], y[m_])[1])
    out["maxabs_det"] = float(np.nanmax(np.abs(ks))) if ks else np.nan
    out["perdet"] = ks
    return out

real_k = k_from_xy(x_all, logF_rom - logF_pred, det_idx, range(18))
scr_pool, scr_max = [], []
for rep in range(200):
    perm = np.arange(len(Mm))
    for s0, s1 in zip(bounds[:-1], bounds[1:]):
        seg = order[s0:s1]
        perm[seg] = rng.permutation(seg)
    Fp_shuf = (10.0 ** logF_pred)[perm]
    x_sh = Fp_shuf / (10.0 ** ((31.4 - 19.5) / 2.5))
    y_sh = logF_rom - np.log10(Fp_shuf)
    r = k_from_xy(x_sh, y_sh, det_idx, range(18))
    scr_pool.append(r["pooled"]); scr_max.append(r["maxabs_det"])
scr_pool = np.array(scr_pool); scr_max = np.array(scr_max)
# C2b (Amendment A7): permute logR within strata, x fixed (valid null).
y_all = logF_rom - logF_pred
scr2_pool, scr2_max = [], []
for rep in range(200):
    perm = np.arange(len(Mm))
    for s0, s1 in zip(bounds[:-1], bounds[1:]):
        seg = order[s0:s1]
        perm[seg] = rng.permutation(seg)
    r = k_from_xy(x_all, y_all[perm], det_idx, range(18))
    scr2_pool.append(r["pooled"]); scr2_max.append(r["maxabs_det"])
scr2_pool = np.array(scr2_pool); scr2_max = np.array(scr2_max)
c2b = {"n_rep": 200, "real_k_pooled": float(real_k["pooled"]),
       "scramble_k_pooled_sd": float(np.nanstd(scr2_pool)),
       "scramble_k_pooled_p99_abs": float(np.nanpercentile(np.abs(scr2_pool), 99)),
       "real_maxabs_kdet": float(real_k["maxabs_det"]),
       "scramble_maxabs_p99": float(np.nanpercentile(scr2_max, 99)),
       "frac_scramble_maxabs_ge_real": float(np.mean(scr2_max >= real_k["maxabs_det"])),
       "frac_scramble_pooled_abs_ge_real": float(np.mean(np.abs(scr2_pool) >= abs(real_k["pooled"])))}
print("C2b:", c2b, flush=True)

c2 = {"n_rep": 200,
      "real_k_pooled": float(real_k["pooled"]),
      "scramble_k_pooled_p50": float(np.nanpercentile(scr_pool, 50)),
      "scramble_k_pooled_p99_abs": float(np.nanpercentile(np.abs(scr_pool), 99)),
      "scramble_k_pooled_sd": float(np.nanstd(scr_pool)),
      "real_maxabs_kdet": float(real_k["maxabs_det"]),
      "scramble_maxabs_p99": float(np.nanpercentile(scr_max, 99)),
      "frac_scramble_maxabs_ge_real": float(np.mean(scr_max >= real_k["maxabs_det"])),
      "frac_scramble_pooled_abs_ge_real": float(np.mean(np.abs(scr_pool) >= abs(real_k["pooled"])))}

# --- C3 colour split ---
medcol = float(M["dr4_bp_rp"].median())
c3 = {"colour_median": medcol}
for name, sub in [("blue", M[M["dr4_bp_rp"] < medcol]), ("red", M[M["dr4_bp_rp"] >= medcol])]:
    a, k, se = ols_k(sub.loc[sub["mag_pred"] >= 15, "x"], sub.loc[sub["mag_pred"] >= 15, "logR"])
    c3[name] = {"n": int((sub["mag_pred"] >= 15).sum()), "k": k, "se_k": se, "alpha": a}

# --- C4 epoch split ---
Fref = 10.0 ** ((31.4 - 19.5) / 2.5)
E = M[np.isfinite(M["mag_oct"]) & np.isfinite(M["mag_nov"])].copy()
E["logR_oct"] = np.log10((10.0 ** ((31.4 - E["mag_oct"]) / 2.5)) / E["F_pred"])
E["logR_nov"] = np.log10((10.0 ** ((31.4 - E["mag_nov"]) / 2.5)) / E["F_pred"])
def epoch_bins(df, col):
    cal = med_stats(df.loc[(df["mag_pred"] >= 19) & (df["mag_pred"] < 20), col])["median"]
    out = []
    for b in range(5):
        lo, hi = EDGES[b], EDGES[b + 1]
        s = med_stats(df.loc[(df["mag_pred"] >= lo) & (df["mag_pred"] < hi), col])
        out.append({"bin_lo": lo, **s, "dlogR": s["median"] - cal})
    return out
c4 = {"n_units_both_epochs": int(len(E)),
      "oct": epoch_bins(E, "logR_oct"), "nov": epoch_bins(E, "logR_nov")}
pd.DataFrame(c4["oct"]).to_csv(f"{W}/bins_epoch_oct.csv", index=False)
pd.DataFrame(c4["nov"]).to_csv(f"{W}/bins_epoch_nov.csv", index=False)

# --- C6 aperture diagnostic ---
c6 = {}
for b in range(5):
    lo, hi = EDGES[b], EDGES[b + 1]
    c6[f"bin{lo}"] = med_stats(M.loc[(M["mag_pred"] >= lo) & (M["mag_pred"] < hi), "aper_ratio"])

# --- saturation / nonlin tiers by measured mag ---
sat_rows = []
for b in range(5):
    lo, hi = EDGES[b], EDGES[b + 1]
    sub = U[(U["mag_unit"] >= lo) & (U["mag_unit"] < hi)]
    sat_rows.append({"bin_lo": lo, "n_units": int(len(sub)),
                     "n_satfrac_pos": int((sub["sat_frac"] > 0).sum()),
                     "frac_sat": float((sub["sat_frac"] > 0).mean()) if len(sub) else None,
                     "frac_nonlin_pos": float((sub["nonlin_frac"] > 0).mean()) if len(sub) else None,
                     "median_nonlin_frac": float(sub["nonlin_frac"].median()) if len(sub) else None})
satdf = pd.DataFrame(sat_rows); satdf.to_csv(f"{W}/sat_tiers.csv", index=False)

# sensitivity tier: nonlin_frac==0 pooled bins
sens = []
sub0 = M[M["nonlin_frac"] == 0]
cal0 = med_stats(sub0.loc[(sub0["mag_pred"] >= 19) & (sub0["mag_pred"] < 20), "logR"])["median"]
for b in range(5):
    lo, hi = EDGES[b], EDGES[b + 1]
    s = med_stats(sub0.loc[(sub0["mag_pred"] >= lo) & (sub0["mag_pred"] < hi), "logR"])
    sens.append({"bin_lo": lo, **s, "dlogR": s["median"] - cal0})
pd.DataFrame(sens).to_csv(f"{W}/bins_sensitivity_nonlin0.csv", index=False)

results = {"pooled_alpha": a_pool, "pooled_k": k_pool, "pooled_se_k": se_pool,
           "n_meas_units": int(len(M)), "cal_median_pooled_logR": float(cal_med_pool),
           "C1": c1, "C2": c2, "C2b": c2b, "C3": c3, "C4_n": int(len(E)), "C6_aper": c6,
           "bins_pooled": rows, "k_perdet": krows}
with open(f"{W}/results.json", "w") as fh:
    json.dump(results, fh, indent=1, default=str)
print(json.dumps({"C1": c1, "C2": c2, "C3": c3, "C4_n": int(len(E))}, indent=1, default=str)[:3000], flush=True)
print("DONE 04_analyze")
