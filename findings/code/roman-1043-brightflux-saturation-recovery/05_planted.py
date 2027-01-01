import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Planted test + true split-half refit (C4) + BP-RP scramble (C3), per frozen RULES.
Star-level: add delta mag (flux loss) to fit-sample median mags, run identical gate.
Epoch: add 0.40 mag to one date for 200 deterministic fit-sample stars in F062.
Outputs: planted_summary.txt"""
import sys, json, warnings
sys.path.insert(0, "code")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd

W = "work/muse_1043brightflux"
S = pd.read_csv(f"{W}/star_filter.csv")
M = pd.read_parquet(f"{W}/matches.parquet")
coef = json.load(open(f"{W}/fit_coefficients.json"))
def robust_sd(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    return 1.4826 * np.median(np.abs(x - np.median(x))) if len(x) >= 3 else np.nan
def fit_quad(c, y):
    keep = np.ones(len(y), bool)
    for _ in range(4):
        A = np.c_[np.ones(keep.sum()), c[keep], c[keep] ** 2]
        co, *_ = np.linalg.lstsq(A, y[keep], rcond=None)
        r = y - (co[0] + co[1] * c + co[2] * c ** 2)
        keep = np.abs(r) < 3.5 * max(robust_sd(r[keep]) or 1e-4, 1e-4)
    return co
def gate(resid, resid_ap, sigma):
    thr = max(0.20, 5 * sigma)
    if resid >= thr and resid_ap >= 0.15: return "FLUX-LOSS-OUTLIER"
    if resid <= -thr: return "FLUX-EXCESS-OUTLIER"
    if abs(resid) <= 0.10: return "RECOVERED"
    return "INTERMEDIATE"

lines = []
rng = np.random.default_rng(1043)
for filt in ["f062", "f158", "f213"]:
    if filt not in coef: continue
    fit = coef[filt]; sigma = fit["sigma"]
    fs = S[(S.filt == filt) & (S.in_fit_sample == True) & np.isfinite(S.resid_psf)].copy()
    if len(fs) < 20: lines.append(f"{filt}: fit sample too small ({len(fs)})"); continue
    lines.append(f"== {filt}: n_fit={len(fs)} sigma={sigma:.4f}")
    for delta in [0.0, 0.15, 0.30, 0.60]:
        cats = [gate(r + delta, ra + delta, sigma) for r, ra in zip(fs.resid_psf, fs.resid_aper02)]
        cats = pd.Series(cats)
        lines.append(f"  planted delta={delta:.2f} mag: FLUX-LOSS frac={(cats=='FLUX-LOSS-OUTLIER').mean():.3f} "
                     f"RECOVERED={(cats=='RECOVERED').mean():.3f} INTERMEDIATE={(cats=='INTERMEDIATE').mean():.3f} "
                     f"n={len(cats)}")
    # C3 scramble BP-RP among fit sample, refit, outlier rate on same stars
    c_shuf = rng.permutation(fs.bp_rp.values)
    co_s = fit_quad(c_shuf, (fs.mag_psf_med - fs.gaia_g).values)
    resid_s = fs.mag_psf_med.values - (fs.gaia_g.values + co_s[0] + co_s[1] * c_shuf + co_s[2] * c_shuf ** 2)
    sig_s = robust_sd(resid_s)
    cats = [gate(r, r, sig_s) for r in resid_s]
    lines.append(f"  C3 BP-RP scramble: sigma_scr={sig_s:.4f} FLUX-LOSS frac={(pd.Series(cats)=='FLUX-LOSS-OUTLIER').mean():.3f}")
    # C4 true split-half: fit even source_id index half, eval odd half
    fs_sorted = fs.sort_values("source_id")
    tr = fs_sorted.iloc[0::2]; te = fs_sorted.iloc[1::2]
    co2 = fit_quad(tr.bp_rp.values, (tr.mag_psf_med - tr.gaia_g).values)
    resid_te = te.mag_psf_med.values - (te.gaia_g.values + co2[0] + co2[1] * te.bp_rp.values + co2[2] * te.bp_rp.values ** 2)
    sig_te = robust_sd(resid_te)
    cats = [gate(r, r, sig_te) for r in resid_te]
    lines.append(f"  C4 split-half refit: n_train={len(tr)} n_eval={len(te)} med_eval={np.median(resid_te):+.4f} "
                 f"sigma_eval={sig_te:.4f} FLUX-LOSS frac={(pd.Series(cats)=='FLUX-LOSS-OUTLIER').mean():.3f} "
                 f"RECOVERED frac={(pd.Series(cats)=='RECOVERED').mean():.3f}")

# epoch planting (F062)
filt = "f062"
if filt in coef:
    fs = S[(S.filt == filt) & (S.in_fit_sample == True)].sort_values("source_id")
    hosts = fs.iloc[np.linspace(0, len(fs) - 1, min(200, len(fs))).astype(int)]
    hit_ep = 0; hit_overall_loss = 0; n_done = 0
    for sid in hosts.source_id:
        sub = M[(M.source_id == sid) & (M.filt == filt)]
        if sub.date.nunique() < 3: continue
        dates = sorted(sub.date.unique()); d0 = dates[rng.integers(len(dates))]
        row = fs[fs.source_id == sid].iloc[0]
        pred = row.pred_psf
        if not np.isfinite(pred): continue
        resid_dates = {d: sub[sub.date == d].mag_psf.median() - pred for d in dates}
        resid_dates[d0] += 0.40
        overall = np.median(list(resid_dates.values()))
        n_done += 1
        if resid_dates[d0] >= 0.20 and overall < 0.10: hit_ep += 1
        if overall >= max(0.20, 5 * coef[filt]["sigma"]): hit_overall_loss += 1
    lines.append(f"epoch planting (f062, +0.40 mag on one date): hosts={n_done} "
                 f"EPOCH-OUTLIER fires={hit_ep} ({hit_ep/max(n_done,1):.3f}); "
                 f"overall FLUX-LOSS (should be ~0)={hit_overall_loss}")
txt = "\n".join(lines)
open(f"{W}/planted_summary.txt", "w").write(txt + "\n")
print(txt)
