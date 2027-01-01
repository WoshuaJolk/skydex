import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Per star-filter aggregates, Gaia-predicted magnitudes (fit on unsaturated controls),
frozen categories (RULES.md), control rates C1/C2/C4 and epoch-outlier table.
Outputs: star_filter.csv (all G<18 matched stars x filter), bright_measurements.csv,
outlier_table.csv, epoch_table.csv, controls_summary.txt/json, fit_coefficients.json"""
import sys, json, warnings
sys.path.insert(0, "code")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
from scipy.spatial import cKDTree

W = "work/muse_1043brightflux"
RA0, DEC0 = 294.37, 46.32; COSD = np.cos(np.radians(DEC0))
def robust_sd(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) < 3: return np.nan
    return 1.4826 * np.median(np.abs(x - np.median(x)))
def fit_quad(c, y):
    keep = np.ones(len(y), bool); co = None
    for _ in range(4):
        A = np.c_[np.ones(keep.sum()), c[keep], c[keep] ** 2]
        co, *_ = np.linalg.lstsq(A, y[keep], rcond=None)
        r = y - (co[0] + co[1] * c + co[2] * c ** 2)
        sg = robust_sd(r[keep]) or 1e-4
        keep = np.abs(r) < 3.5 * max(sg, 1e-4)
    return co, keep

M = pd.read_parquet(f"{W}/matches.parquet")
G = pd.read_csv(f"{W}/gaia_box.csv")
# second Gaia source within 2 arcsec (in G<18 box sample)
xy = np.column_stack([(G.ra_p.values - RA0) * COSD, G.dec_p.values - DEC0]) * 3600
tree = cKDTree(xy); dd, _ = tree.query(xy, k=2)
second_sep = dd[:, 1]
G["second_sep"] = second_sep
gmap = G.set_index("source_id")

# per star-filter aggregates
agg = M.groupby(["source_id", "filt"]).agg(
    n_det=("mag_psf", "size"), n_dates=("date", "nunique"),
    mag_psf_med=("mag_psf", "median"), mag_aper02_med=("mag_aper02", "median"),
    mag_psf_mad=("mag_psf", lambda s: robust_sd(s.values)),
    sat_frac=("satbit", "mean"), sharp_med=("sharpness", "median"),
    ext_frac=("is_extended", lambda s: float(np.nanmean(s.astype(float)))),
    nn_med=("nn_distance", "median"), sep_med=("sep_arcsec", "median")).reset_index()
agg["gaia_g"] = agg.source_id.map(gmap.phot_g_mean_mag)
agg["bp_rp"] = agg.source_id.map(gmap.bp_rp)
agg["ruwe"] = agg.source_id.map(gmap.ruwe) if "ruwe" in gmap.columns else np.nan
agg["vari_flag"] = agg.source_id.map(gmap.phot_variable_flag).astype(str) if "phot_variable_flag" in gmap.columns else ""
agg["second_sep"] = agg.source_id.map(gmap.second_sep)
agg["is_bright"] = agg.gaia_g < 13.0
agg.to_csv(f"{W}/star_filter_raw.csv", index=False)

def control_ok(a, gmin=15.0):
    ok = (a.gaia_g >= gmin) & (a.gaia_g < 18) & a.bp_rp.between(0.2, 2.5)
    if np.isfinite(a.ruwe).any(): ok = ok & ((a.ruwe < 1.4) | ~np.isfinite(a.ruwe))
    ok = ok & (a.vari_flag != "VARIABLE") & (a.second_sep >= 2.0) & (a.nn_med >= 2.0)
    return ok.fillna(False)

fits = {}; summary = {"filters": {}}
for filt in ["f062", "f158", "f213"]:
    a = agg[agg.filt == filt]
    if len(a) == 0:
        summary["filters"][filt] = "NO DATA"; continue
    ctrl = a[control_ok(a)]
    fs = ctrl[(ctrl.gaia_g >= 16.0) & (ctrl.sat_frac == 0) & ctrl.sharp_med.between(0.3, 1.3)
              & (ctrl.ext_frac <= 0.1) & (ctrl.n_det >= 5) & (ctrl.n_dates >= 3)].copy()
    widened = False
    if len(fs) < 100:
        fs = ctrl[(ctrl.gaia_g >= 15.0) & (ctrl.sat_frac == 0) & ctrl.sharp_med.between(0.3, 1.3)
                  & (ctrl.ext_frac <= 0.1) & (ctrl.n_det >= 5) & (ctrl.n_dates >= 3)].copy()
        widened = True
    co_psf, keep_psf = fit_quad(fs.bp_rp.values, (fs.mag_psf_med - fs.gaia_g).values)
    co_ap, keep_ap = fit_quad(fs.bp_rp.values, (fs.mag_aper02_med - fs.gaia_g).values)
    fs["resid"] = fs.mag_psf_med - (fs.gaia_g + co_psf[0] + co_psf[1] * fs.bp_rp + co_psf[2] * fs.bp_rp ** 2)
    sig = robust_sd(fs.resid.values[keep_psf])
    fits[filt] = dict(co_psf=co_psf.tolist(), co_aper=co_ap.tolist(), sigma=float(sig),
                      n_fit=int(len(fs)), widened=bool(widened),
                      colour_lo=float(fs.bp_rp.min()), colour_hi=float(fs.bp_rp.max()),
                      fit_ids=fs.source_id.tolist())
    summary["filters"][filt] = dict(n_fit=int(len(fs)), widened=bool(widened), sigma=float(sig),
                                    coef_psf=[round(x, 5) for x in co_psf.tolist()])

# apply predictions + categories to ALL star-filters
out_rows = []
for filt, fit in fits.items():
    a = agg[agg.filt == filt].copy()
    in_col = a.bp_rp.between(fit["colour_lo"], fit["colour_hi"]) & np.isfinite(a.bp_rp)
    pred = a.gaia_g + fit["co_psf"][0] + fit["co_psf"][1] * a.bp_rp + fit["co_psf"][2] * a.bp_rp ** 2
    pred_ap = a.gaia_g + fit["co_aper"][0] + fit["co_aper"][1] * a.bp_rp + fit["co_aper"][2] * a.bp_rp ** 2
    a["pred_psf"] = np.where(in_col, pred, np.nan); a["pred_aper02"] = np.where(in_col, pred_ap, np.nan)
    a["resid_psf"] = a.mag_psf_med - a.pred_psf; a["resid_aper02"] = a.mag_aper02_med - a.pred_aper02
    thr = max(0.20, 5 * fit["sigma"])
    def cat(r):
        if not np.isfinite(r.resid_psf): return "COLOUR-EXTRAPOLATED"
        if r.n_dates < 3 or r.n_det < 5: return "INSUFFICIENT-EPOCHS"
        if r.resid_psf >= thr and np.isfinite(r.resid_aper02) and r.resid_aper02 >= 0.15: return "FLUX-LOSS-OUTLIER"
        if r.resid_psf <= -thr: return "FLUX-EXCESS-OUTLIER"
        if abs(r.resid_psf) <= 0.10: return "RECOVERED"
        return "INTERMEDIATE"
    a["category"] = a.apply(cat, axis=1)
    a["gate_thr"] = thr; a["sigma_filter"] = fit["sigma"]
    a["sat_flagged"] = a.sat_frac >= 0.5
    a["in_fit_sample"] = a.source_id.isin(fit["fit_ids"])
    out_rows.append(a)
S = pd.concat(out_rows, ignore_index=True)
S.to_csv(f"{W}/star_filter.csv", index=False)
json.dump({k: {kk: vv for kk, vv in v.items() if kk != "fit_ids"} for k, v in fits.items()},
          open(f"{W}/fit_coefficients.json", "w"), indent=1)

bright = S[S.is_bright].copy()
bright.to_csv(f"{W}/bright_measurements.csv", index=False)
outliers = bright[bright.category.isin(["FLUX-LOSS-OUTLIER", "FLUX-EXCESS-OUTLIER"])].copy()
outliers = outliers.sort_values("resid_psf", ascending=False)
outliers.to_csv(f"{W}/outlier_table.csv", index=False)

# epoch (per-date) residuals for bright stars
Bm = M[M.source_id.isin(bright.source_id.unique())].copy()
ep_rows = []
for (sid, filt, date), grp in Bm.groupby(["source_id", "filt", "date"]):
    r = bright[(bright.source_id == sid) & (bright.filt == filt)]
    if len(r) == 0 or not np.isfinite(r.pred_psf.iloc[0]): continue
    ep_rows.append(dict(source_id=sid, filt=filt, date=date, n=len(grp),
                        mag_psf_med=grp.mag_psf.median(), resid=grp.mag_psf.median() - r.pred_psf.iloc[0],
                        gaia_g=float(r.gaia_g.iloc[0]), overall_resid=float(r.resid_psf.iloc[0]),
                        overall_category=r.category.iloc[0], sat_frac=float(grp.satbit.mean())))
E = pd.DataFrame(ep_rows)
E.to_csv(f"{W}/epoch_table.csv", index=False)
ep_out = E[(E.resid >= 0.20) & (E.overall_resid < 0.10)] if len(E) else E
ep_out.to_csv(f"{W}/epoch_outliers.csv", index=False)

# controls summary C1/C2/C4
lines = []
for filt, fit in fits.items():
    a = S[S.filt == filt]
    lines.append(f"== {filt}: sigma={fit['sigma']:.4f} mag, gate={max(0.20,5*fit['sigma']):.3f} mag, fit n={fit['n_fit']} widened={fit['widened']}")
    for label, sub in [("C1a fit sample", a[a.in_fit_sample]),
                       ("C1b near-bright 13<=G<15 (control cuts)", a[control_ok(a, gmin=13.0) & (a.gaia_g >= 13) & (a.gaia_g < 15)]),
                       ("C1c controls 15<=G<16 (control cuts)", a[control_ok(a) & (a.gaia_g >= 15) & (a.gaia_g < 16)]),
                       ("all controls 15<=G<18 (control cuts)", a[control_ok(a)]),
                       ("bright G<13", a[a.is_bright])]:
        sub2 = sub[np.isfinite(sub.resid_psf)]
        if len(sub2) == 0: lines.append(f"  {label}: n=0"); continue
        lines.append(f"  {label}: n={len(sub2)} med_resid={sub2.resid_psf.median():+.4f} "
                     f"FLUX-LOSS={int((sub2.category=='FLUX-LOSS-OUTLIER').sum())} "
                     f"FLUX-EXCESS={int((sub2.category=='FLUX-EXCESS-OUTLIER').sum())} "
                     f"RECOVERED={int((sub2.category=='RECOVERED').sum())} INTERMEDIATE={int((sub2.category=='INTERMEDIATE').sum())}")
    lines.append("  C2 residual vs G bins (control cuts for G>=15; all matched for G<15):")
    for lo, hi in [(13, 14), (14, 15), (15, 16), (16, 17), (17, 18)]:
        sub = a[(a.gaia_g >= lo) & (a.gaia_g < hi)]
        if lo >= 15: sub = sub[control_ok(sub)]
        sub = sub[np.isfinite(sub.resid_psf)]
        if len(sub) == 0: lines.append(f"    G [{lo},{hi}): n=0"); continue
        lines.append(f"    G [{lo},{hi}): n={len(sub)} med={sub.resid_psf.median():+.4f} "
                     f"p16={sub.resid_psf.quantile(0.16):+.3f} p84={sub.resid_psf.quantile(0.84):+.3f} "
                     f"frac_loss_outlier={(sub.category=='FLUX-LOSS-OUTLIER').mean():.3f} med_satfrac={sub.sat_frac.median():.2f}")
    # C4 split-half
    fs_ids = np.array(fits[filt]["fit_ids"]); rng_order = fs_ids[np.argsort(fs_ids)]
    half = set(rng_order[1::2].tolist())
    a2 = a[a.source_id.isin(half) & np.isfinite(a.bp_rp)]
    lines.append(f"  C4 split-half (even->odd eval): n_eval={len(a2)}")
    # (fit was on all; split-half value reported in 05_planted.py with a true refit)

# bright stars with no Roman detection
all_bright_ids = set(G[G.phot_g_mean_mag < 13].source_id.tolist())
matched_ids = set(M.source_id.unique())
n_det_bright = len(all_bright_ids & matched_ids)
summary["bright_gaia_total"] = len(all_bright_ids)
summary["bright_matched_any_filter"] = n_det_bright
summary["bright_no_detection"] = sorted(all_bright_ids - matched_ids)
summary["bright_star_filter_rows"] = int(len(bright))
summary["outlier_rows"] = int(len(outliers))
summary["epoch_outlier_rows"] = int(len(ep_out))
for filt in ["f062", "f158", "f213"]:
    b = bright[bright.filt == filt]
    summary.setdefault("bright_by_filter", {})[filt] = {c: int((b.category == c).sum()) for c in
        ["RECOVERED", "FLUX-LOSS-OUTLIER", "FLUX-EXCESS-OUTLIER", "INTERMEDIATE", "INSUFFICIENT-EPOCHS", "COLOUR-EXTRAPOLATED"]}
txt = "\n".join(lines)
open(f"{W}/controls_summary.txt", "w").write(txt + "\n")
json.dump(summary, open(f"{W}/gates_summary.json", "w"), indent=1, default=str)
print(txt)
print(json.dumps(summary, indent=1, default=str)[:3000])
