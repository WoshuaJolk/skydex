import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Per star-filter aggregates, Gaia-predicted magnitudes (fit on unsaturated
controls, per filter), frozen categories (RULES.md as amended A1/A2),
per-pointing splits, controls C1-C5. Outputs in work/muse_1007brightflux/."""
import sys, json, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
from scipy.spatial import cKDTree

W = "work/muse_1007brightflux"
RA0, DEC0 = 294.40, 46.35; COSD = float(np.cos(np.radians(DEC0)))
FILTERS = ["f062", "f087", "f106", "f129", "f146", "f158", "f184", "f213"]

def robust_sd(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) < 3: return np.nan
    return 1.4826 * np.median(np.abs(x - np.median(x)))
def fit_quad(c, y):
    c = np.asarray(c, float); y = np.asarray(y, float)
    keep = np.ones(len(y), bool); co = None
    for _ in range(4):
        A = np.c_[np.ones(int(keep.sum())), c[keep], c[keep] ** 2]
        co, *_ = np.linalg.lstsq(A, y[keep], rcond=None)
        r = y - (co[0] + co[1] * c + co[2] * c ** 2)
        sg = robust_sd(r[keep]) or 1e-4
        keep = np.abs(r) < 3.5 * max(sg, 1e-4)
    return co, keep
def pred(co, gmag, c): return gmag + co[0] + co[1] * c + co[2] * c ** 2

M = pd.read_parquet(f"{W}/matches.parquet")
G = pd.read_csv(f"{W}/gaia_box.csv", dtype={"source_id": np.int64})
xy = np.column_stack([(G.ra_p.values - RA0) * COSD, G.dec_p.values - DEC0]) * 3600
tree = cKDTree(xy); dd, _ = tree.query(xy, k=2)
G["second_sep"] = dd[:, 1]
gmap = G.set_index("source_id")
in_vari = set(G.loc[G.get("in_vari_summary", False) == True, "source_id"].astype(np.int64)) if "in_vari_summary" in G else set()

def agg_of(df):
    return df.groupby(["source_id", "filt"]).agg(
        n_det=("mag_psf", "size"), n_pointings=("pointing", "nunique"),
        mag_psf_med=("mag_psf", "median"), mag_aper02_med=("mag_aper02", "median"),
        mag_aper08_med=("mag_aper08", "median"), mag_aper16_med=("mag_aper16", "median"),
        mag_psf_mad=("mag_psf", lambda s: robust_sd(s.values)),
        sat_frac=("satbit", "mean"), sharp_med=("sharpness", "median"),
        ext_frac=("is_extended", lambda s: float(np.nanmean(np.asarray(s, dtype=float)))),
        nn_med=("nn_distance", "median"), sep_med=("sep_arcsec", "median")).reset_index()

agg = agg_of(M)
agg["gaia_g"] = agg.source_id.map(gmap.phot_g_mean_mag)
agg["bp_rp"] = agg.source_id.map(gmap.bp_rp)
agg["ruwe"] = agg.source_id.map(gmap.ruwe) if "ruwe" in gmap.columns else np.nan
vf = agg.source_id.map(gmap.phot_variable_flag).astype(str) if "phot_variable_flag" in gmap.columns else pd.Series("", index=agg.index)
agg["vari_flag"] = vf
agg["in_vari_summary"] = agg.source_id.isin(in_vari)
agg["second_sep"] = agg.source_id.map(gmap.second_sep)
agg["is_bright"] = agg.gaia_g < 13.0
agg.to_csv(f"{W}/star_filter_raw.csv", index=False)

def control_ok(a):
    ok = (a.gaia_g >= 15) & (a.gaia_g < 18) & a.bp_rp.between(0.2, 2.5)
    if np.isfinite(a.ruwe).any(): ok = ok & ((a.ruwe < 1.4) | ~np.isfinite(a.ruwe))
    ok = ok & (a.vari_flag != "VARIABLE") & (a.second_sep >= 2.0) & (a.nn_med >= 2.0)
    return ok.fillna(False)

fits = {}; summary = {"filters": {}}
for filt in FILTERS:
    a = agg[agg.filt == filt]
    ctrl = a[control_ok(a)]
    # Amendment A3: no sat_frac==0 requirement (see RULES.md); validity by
    # clipping + sigma gate instead.
    fs = ctrl[(ctrl.gaia_g >= 16.0) & ctrl.sharp_med.between(0.3, 1.3)
              & (ctrl.ext_frac <= 0.1) & (ctrl.n_det >= 3) & (ctrl.n_pointings >= 2)].copy()
    widened = False
    if len(fs) < 100:
        fs = ctrl[(ctrl.gaia_g >= 15.0) & ctrl.sharp_med.between(0.3, 1.3)
                  & (ctrl.ext_frac <= 0.1) & (ctrl.n_det >= 3) & (ctrl.n_pointings >= 2)].copy()
        widened = True
    if len(fs) < 20:
        summary["filters"][filt] = dict(n_fit=int(len(fs)), note="TOO FEW"); continue
    co_psf, keep_psf = fit_quad(fs.bp_rp.values, (fs.mag_psf_med - fs.gaia_g).values)
    co_ap, keep_ap = fit_quad(fs.bp_rp.values, (fs.mag_aper02_med - fs.gaia_g).values)
    fs_resid = fs.mag_psf_med.values - pred(co_psf, fs.gaia_g.values, fs.bp_rp.values)
    sig = float(robust_sd(fs_resid[keep_psf]))
    valid = bool(len(fs) >= 100 and np.isfinite(sig) and sig <= 0.06)
    fits[filt] = dict(co_psf=co_psf.tolist(), co_aper=co_ap.tolist(), sigma=sig, n_fit=int(len(fs)),
                      widened=bool(widened), valid=valid,
                      colour_lo=float(fs.bp_rp.min()), colour_hi=float(fs.bp_rp.max()),
                      fit_ids=fs.source_id.astype(np.int64).tolist())
    summary["filters"][filt] = dict(n_fit=int(len(fs)), widened=bool(widened), sigma=sig, valid=valid,
                                    coef_psf=[round(x, 5) for x in co_psf.tolist()],
                                    coef_aper02=[round(x, 5) for x in co_ap.tolist()])
    print(filt, summary["filters"][filt], flush=True)

# per-pointing aggregates
pagg = M.groupby(["source_id", "filt", "pointing"]).agg(
    n_det=("mag_psf", "size"), mag_psf_med=("mag_psf", "median"),
    mag_aper02_med=("mag_aper02", "median"), sat_frac=("satbit", "mean")).reset_index()
pagg["gaia_g"] = pagg.source_id.map(gmap.phot_g_mean_mag)
pagg["bp_rp"] = pagg.source_id.map(gmap.bp_rp)

# predictions, residuals, pointing confirmation, categories
rows = []
for filt, fit in fits.items():
    a = agg[agg.filt == filt].copy()
    p = pagg[pagg.filt == filt].copy()
    in_col = a.bp_rp.between(fit["colour_lo"], fit["colour_hi"]) & np.isfinite(a.bp_rp)
    a["pred_psf"] = pred(np.array(fit["co_psf"]), a.gaia_g.values, a.bp_rp.values)
    a["pred_aper02"] = pred(np.array(fit["co_aper"]), a.gaia_g.values, a.bp_rp.values)
    a["resid_psf"] = a.mag_psf_med - a.pred_psf
    a["resid_aper02"] = a.mag_aper02_med - a.pred_aper02
    a.loc[~in_col, ["resid_psf", "resid_aper02"]] = np.nan
    p["pred_psf"] = pred(np.array(fit["co_psf"]), p.gaia_g.values, p.bp_rp.values)
    p["resid_psf"] = p.mag_psf_med - p.pred_psf
    p.loc[~p.bp_rp.between(fit["colour_lo"], fit["colour_hi"]) & np.isfinite(p.bp_rp), "resid_psf"] = np.nan
    p.loc[~np.isfinite(p.bp_rp), "resid_psf"] = np.nan
    p.to_csv(f"{W}/pointing_raw_{filt}.csv", index=False)
    conf = p.groupby("source_id").agg(
        n_pt_loss=("resid_psf", lambda s: int((s >= 0.15).sum())),
        n_pt_excess=("resid_psf", lambda s: int((s <= -0.15).sum())),
        pt_resid_med=("resid_psf", "median"), pt_resid_min=("resid_psf", "min"), pt_resid_max=("resid_psf", "max"))
    a = a.join(conf, on="source_id")
    sig = fit["sigma"]; thr = max(0.20, 5 * sig)
    def cat(r):
        if not fit["valid"]: return "NOT-CALIBRATED"
        if not np.isfinite(r.resid_psf): return "COLOUR-EXTRAPOLATED"
        if r.n_det < 3 or r.n_pointings < 2: return "INSUFFICIENT-EPOCHS"
        if r.resid_psf >= thr and np.isfinite(r.resid_aper02) and r.resid_aper02 >= 0.15 and r.n_pt_loss >= 2: return "FLUX-LOSS-OUTLIER"
        if r.resid_psf <= -thr and np.isfinite(r.resid_aper02) and r.resid_aper02 <= -0.15 and r.n_pt_excess >= 2: return "FLUX-EXCESS-OUTLIER"
        if abs(r.resid_psf) <= 0.10 and abs(r.resid_psf) <= 3 * sig: return "RECOVERED"
        return "INTERMEDIATE"
    a["category"] = a.apply(cat, axis=1)
    a["sat_flagged"] = a.sat_frac >= 0.5
    a["sigma_filter"] = sig; a["gate_thr"] = thr
    rows.append(a)
for filt in FILTERS:
    if filt not in fits:
        a = agg[agg.filt == filt].copy()
        a["category"] = "NOT-CALIBRATED"; a["resid_psf"] = np.nan; a["resid_aper02"] = np.nan
        a["pred_psf"] = np.nan; a["pred_aper02"] = np.nan; a["sigma_filter"] = np.nan; a["gate_thr"] = np.nan
        a["n_pt_loss"] = 0; a["n_pt_excess"] = 0; a["sat_flagged"] = a.sat_frac >= 0.5
        rows.append(a)
# stars with fits missing the filter entirely are absent from agg (no detection): handled in bright table below
S = pd.concat(rows, ignore_index=True)
S.to_csv(f"{W}/star_filter.csv", index=False)

# bright measurements incl. NO-ROMAN-DETECTION rows
bright_g = G[G.phot_g_mean_mag < 13.0].copy()
brows = []
for sid, grow in bright_g.set_index("source_id").iterrows():
    det = S[S.source_id == sid]
    if len(det) == 0:
        brows.append(pd.DataFrame([dict(source_id=sid, gaia_g=grow.phot_g_mean_mag, bp_rp=grow.bp_rp, filt="NONE",
                          category="NO-ROMAN-DETECTION", n_det=0, n_pointings=0)]))
    else:
        brows.append(det)
B = pd.concat(brows, ignore_index=True)
B.to_csv(f"{W}/bright_measurements.csv", index=False)
out = S[S.category.isin(["FLUX-LOSS-OUTLIER", "FLUX-EXCESS-OUTLIER"])].copy()
out.to_csv(f"{W}/outlier_table.csv", index=False)

# pointing table (bright) + pointing outliers
pt = []
for filt, fit in fits.items():
    p = pd.read_csv(f"{W}/pointing_raw_{filt}.csv", dtype={"source_id": np.int64})
    a = S[(S.filt == filt)]
    amap = a.set_index("source_id")
    p["category_overall"] = p.source_id.map(amap.category)
    p["resid_overall"] = p.source_id.map(amap.resid_psf)
    p["is_bright"] = p.gaia_g < 13.0
    pt.append(p)
PT = pd.concat(pt, ignore_index=True) if pt else pd.DataFrame()
PT.to_csv(f"{W}/pointing_table_all.csv", index=False)
PTb = PT[PT.is_bright].copy() if len(PT) else PT
PTb.to_csv(f"{W}/pointing_table.csv", index=False)
po = PTb[(PTb.resid_psf >= 0.20) & (PTb.resid_overall.abs() < 0.10)].copy() if len(PTb) else PTb
po.to_csv(f"{W}/pointing_outlier_table.csv", index=False)

# ---- controls ----
ctrl = {"filters": {}}
for filt, fit in fits.items():
    a = S[S.filt == filt]
    fs_ids = set(fit["fit_ids"])
    def rate(df):
        d = df[df.category.isin(["FLUX-LOSS-OUTLIER", "FLUX-EXCESS-OUTLIER"])]
        return dict(n=int(len(df)), n_out=int(len(d)), frac=float(len(d) / max(len(df), 1)))
    # C3 scramble
    rng = np.random.default_rng(1007)
    fs = a[a.source_id.isin(fs_ids)].copy()
    perm = rng.permutation(fs.bp_rp.values)
    co_s, _ = fit_quad(perm, (fs.mag_psf_med - fs.gaia_g).values)
    r_s = fs.mag_psf_med.values - pred(co_s, fs.gaia_g.values, perm)
    thr = max(0.20, 5 * fit["sigma"])
    c3_frac = float(np.mean(np.abs(r_s) >= thr)) if len(r_s) else np.nan
    ctrl["filters"][filt] = dict(
        C1a_fit=rate(a[a.source_id.isin(fs_ids)]),
        C1b_nearbright=rate(a[(a.gaia_g >= 13) & (a.gaia_g < 15)]),
        C1c_mid1516=rate(a[(a.gaia_g >= 15) & (a.gaia_g < 16) & ~a.source_id.isin(fs_ids)]),
        C3_scramble_outfrac=c3_frac,
        sigma=fit["sigma"], n_fit=fit["n_fit"], valid=fit["valid"])
    # C2 onset bins
    bins = {}
    for lo, hi in [(13,14),(14,15),(15,16),(16,17),(17,18)]:
        d = a[(a.gaia_g >= lo) & (a.gaia_g < hi) & np.isfinite(a.resid_psf)]
        bins[f"{lo}-{hi}"] = dict(n=int(len(d)),
            resid_med=float(d.resid_psf.median()) if len(d) else None,
            out_frac=float(d.category.isin(["FLUX-LOSS-OUTLIER","FLUX-EXCESS-OUTLIER"]).mean()) if len(d) else None)
    ctrl["filters"][filt]["C2_onset"] = bins
    print(filt, ctrl["filters"][filt], flush=True)

# C4 split-half by pointing parity
c4 = {}
for filt, fit in fits.items():
    sub = M[(M.filt == filt) & (M.pointing % 2 == 0)]
    subo = M[(M.filt == filt) & (M.pointing % 2 == 1)]
    ae = agg_of(sub); ao = agg_of(subo)
    for dfr in (ae, ao):
        dfr["gaia_g"] = dfr.source_id.map(gmap.phot_g_mean_mag); dfr["bp_rp"] = dfr.source_id.map(gmap.bp_rp)
    fs_ids = set(fit["fit_ids"])
    fe = ae[ae.source_id.isin(fs_ids) & ae.bp_rp.between(fit["colour_lo"], fit["colour_hi"])]
    fo = ao[ao.source_id.isin(fs_ids) & ao.bp_rp.between(fit["colour_lo"], fit["colour_hi"])]
    if len(fe) >= 20 and len(fo) >= 20:
        co_e, _ = fit_quad(fe.bp_rp.values, (fe.mag_psf_med - fe.gaia_g).values)
        r_o = fo.mag_psf_med.values - pred(co_e, fo.gaia_g.values, fo.bp_rp.values)
        c4[filt] = dict(n_even=int(len(fe)), n_odd=int(len(fo)), resid_med=float(np.median(r_o)),
                        sigma=float(robust_sd(r_o)), out_frac=float(np.mean(np.abs(r_o) >= max(0.20, 5 * fit["sigma"]))))
    else:
        c4[filt] = dict(n_even=int(len(fe)), n_odd=int(len(fo)), note="TOO FEW")
ctrl["C4_split_half_by_pointing"] = c4
ctrl["fits"] = {k: {kk: vv for kk, vv in v.items() if kk != "fit_ids"} for k, v in fits.items()}
pd.DataFrame([dict(filt=f, source_id=s) for f, fit in fits.items() for s in fit["fit_ids"]]).to_csv(f"{W}/fit_ids.csv", index=False)
json.dump(ctrl, open(f"{W}/controls_summary.json", "w"), indent=1)
json.dump(summary, open(f"{W}/fit_summary.json", "w"), indent=1)

lines = [f"filters fitted: {sorted(fits.keys())}"]
for filt in FILTERS:
    if filt in fits:
        s = summary["filters"][filt]
        lines.append(f"{filt}: n_fit={s['n_fit']} sigma={s['sigma']:.4f} valid={s['valid']} widened={s['widened']}")
    else:
        lines.append(f"{filt}: NO FIT {summary['filters'].get(filt)}")
lines.append(f"bright stars in box G<13: {len(bright_g)}; with >=1 detection: {int(B.source_id.nunique()) if len(B) else 0}")
lines.append(f"outlier rows (headline): {len(out)}")
if len(out): lines.append(out.groupby(['filt','category']).size().to_string())
lines.append(f"pointing-outlier rows (bright): {len(po)}")
for filt in FILTERS:
    if filt in ctrl["filters"]:
        c = ctrl["filters"][filt]
        lines.append(f"{filt} C1a fit out {c['C1a_fit']['n_out']}/{c['C1a_fit']['n']}  C1b nearbright {c['C1b_nearbright']['n_out']}/{c['C1b_nearbright']['n']}  C1c mid {c['C1c_mid1516']['n_out']}/{c['C1c_mid1516']['n']}  C3 scramble frac {c['C3_scramble_outfrac']:.4f}")
open(f"{W}/summary_numbers.txt", "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
print("done")
