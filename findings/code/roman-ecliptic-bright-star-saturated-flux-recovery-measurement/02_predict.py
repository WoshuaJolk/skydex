"""02 prediction + gates (Amendment A1.3-A1.7): per-filter colour-term fit
on unsaturated Gaia-matched controls, per star-filter residuals and frozen
categories, onset curve, controls C1/C3/C4, planted gate test. Writes
star_filter.csv, fit_results.csv, onset.csv, controls_summary.csv,
planted_gate.csv, pixel_subjects.csv and predict_summary.json."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd
from common import ab_mag

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticbrightflux")
m = pd.read_csv(os.path.join(W, "catalogue_matches.csv"), dtype={"prog": str})
m = m[m.status == "matched"].copy()
m["AB"] = ab_mag(m.psf_flux.values)
m["AB02"] = ab_mag(m.aper02_flux.values)
m["snr"] = m.psf_flux / m.psf_flux_err.replace(0, np.nan)
m["satbit"] = (m.image_flags.astype(int) & 2) != 0
print("matched detections", len(m), "sources", m.source_id.nunique(), flush=True)

def med_abs_ok(df, col):
    return df[np.isfinite(df[col])]

# ---- per star-filter medians -------------------------------------------------
def star_filter_table(df):
    g = df.groupby(["source_id", "filt"]).agg(
        phot_g_mean_mag=("phot_g_mean_mag", "first"), bp_rp=("bp_rp", "first"),
        n_det=("AB", "size"), medAB=("AB", "median"), medAB02=("AB02", "median"),
        sat_frac=("satbit", "mean"),
        n_sub=("subfield", "nunique")).reset_index()
    return g

# ---- fit sample (controls for the colour term) --------------------------------
# Amendment A2: sep<=0.10 arcsec + Gaia-neighbour isolation for the fit sample only.
_gaia_all = pd.read_csv(os.path.join(W, "gaia_all.csv"))
from scipy.spatial import cKDTree as _KD
_gxy = np.column_stack([_gaia_all.ra.values * np.cos(np.radians(_gaia_all.dec.values)),
                        _gaia_all.dec.values]) * 3600.0
_gtree = _KD(_gxy)
def _isolated(src_ids, gvals):
    idx = _gaia_all.index[_gaia_all.source_id.isin(set(src_ids))]
    pos = {int(s): i for i, s in enumerate(_gaia_all.source_id.values[idx])}
    # map via search on source_id array (unique)
    id2i = {int(s): i for i, s in enumerate(_gaia_all.source_id.values)}
    out = {}
    sub = _gaia_all.iloc[[id2i[int(s)] for s in src_ids]]
    xy = np.column_stack([sub.ra.values * np.cos(np.radians(sub.dec.values)), sub.dec.values]) * 3600.0
    nn8 = _gtree.query_ball_point(xy, r=8.0)
    for k, (s_, g_) in enumerate(zip(src_ids, gvals)):
        nb = [j for j in nn8[k] if int(_gaia_all.source_id.values[j]) != int(s_)]
        ok = True
        for j in nb:
            d_ = float(np.hypot(*(_gxy[j] - xy[k])))
            if d_ <= 2.5 or (d_ <= 8.0 and _gaia_all.phot_g_mean_mag.values[j] < g_ + 3.0):
                ok = False; break
        out[int(s_)] = ok
    return out

fit_det = m[(m.phot_g_mean_mag >= 16.5) & (m.phot_g_mean_mag <= 19.0)
            & (m.bp_rp >= -0.5) & (m.bp_rp <= 3.5) & (m.snr > 50)
            & (m.nn_distance > 3.0) & (m.x_psf >= 25) & (m.x_psf <= 4063)
            & (m.y_psf >= 25) & (m.y_psf <= 4063)
            & (m.sep_arcsec <= 0.10)
            & (~m.satbit)]
_iso = _isolated(fit_det.source_id.unique(), fit_det.groupby("source_id").phot_g_mean_mag.first().reindex(fit_det.source_id.unique()).values) \
    if len(fit_det) else {}
fit_det = fit_det[fit_det.source_id.map(lambda s: _iso.get(int(s), False))]
if "sharpness" in fit_det:
    fit_det = fit_det[(fit_det.sharpness >= 0.3) & (fit_det.sharpness <= 1.3)]
if "is_extended" in fit_det:
    fit_det = fit_det[fit_det.is_extended != True]  # noqa: E712
sft = star_filter_table(fit_det)
sft = sft[sft.n_det >= 2].copy()
print("fit star-filters per all:", len(sft), flush=True)

def robust_fit(c, y, iters=4):
    c = np.asarray(c, float); y = np.asarray(y, float)
    keep = np.isfinite(c) & np.isfinite(y)
    coef = None
    for _ in range(iters):
        A = np.column_stack([np.ones(keep.sum()), c[keep], c[keep] ** 2])
        coef, *_ = np.linalg.lstsq(A, y[keep], rcond=None)
        resid = y - (coef[0] + coef[1] * c + coef[2] * c ** 2)
        sig = 1.4826 * np.median(np.abs(resid[keep] - np.median(resid[keep])))
        if sig <= 0: break
        keep = np.isfinite(resid) & (np.abs(resid) <= 3.5 * sig)
    resid = y - (coef[0] + coef[1] * c + coef[2] * c ** 2)
    kept = resid[keep]
    sigma = float(1.4826 * np.median(np.abs(kept - np.median(kept)))) if len(kept) >= 10 else np.nan
    return coef, sigma, keep

fits = {}
fitrows = []
for filt, d in sft.groupby("filt"):
    y = (d.medAB - d.phot_g_mean_mag).values
    coef, sigma, keep = robust_fit(d.bp_rp.values, y)
    d2 = d.assign(resid_fit=y - (coef[0] + coef[1] * d.bp_rp + coef[2] * d.bp_rp ** 2), kept=keep)
    coef02, sigma02, _ = robust_fit(d.bp_rp.values, (d.medAB02 - d.phot_g_mean_mag).values)
    valid = (int(keep.sum()) >= 100) and np.isfinite(sigma) and sigma <= 0.06
    fits[filt] = dict(coef=coef, sigma=sigma, coef02=coef02, sigma02=sigma02, valid=bool(valid),
                      n_fit=int(keep.sum()), colour_range=(float(d.bp_rp.min()), float(d.bp_rp.max())))
    fitrows.append(dict(filt=filt, a=float(coef[0]), b=float(coef[1]), c2=float(coef[2]), sigma=sigma,
                        a02=float(coef02[0]), b02=float(coef02[1]), c202=float(coef02[2]), sigma02=sigma02,
                        n_fit=int(keep.sum()), n_star_filter=len(d), valid=bool(valid)))
    print(f"{filt}: n={keep.sum()} sigma={sigma:.4f} valid={valid}", flush=True)
pd.DataFrame(fitrows).to_csv(os.path.join(W, "fit_results.csv"), index=False)

def predict(filt, c, aper=False):
    f = fits.get(filt)
    if f is None: return np.full(np.shape(c), np.nan)
    cf = f["coef02"] if aper else f["coef"]
    return cf[0] + cf[1] * np.asarray(c, float) + cf[2] * np.asarray(c, float) ** 2

# ---- all star-filters (bright + every G bin for controls/onset) ---------------
all_sf = star_filter_table(m)
all_sf["in_colour_range"] = False
all_sf["resid"] = np.nan; all_sf["resid02"] = np.nan; all_sf["valid_filt"] = False
for filt, d in all_sf.groupby("filt"):
    f = fits.get(filt)
    if f is None: continue
    lo, hi = f["colour_range"]
    idx = d.index
    inr = (d.bp_rp >= lo) & (d.bp_rp <= hi) & np.isfinite(d.bp_rp)
    all_sf.loc[idx, "in_colour_range"] = inr.values
    pred = d.phot_g_mean_mag.values + predict(filt, d.bp_rp.values)
    pred02 = d.phot_g_mean_mag.values + predict(filt, d.bp_rp.values, aper=True)
    all_sf.loc[idx, "resid"] = (d.medAB.values - pred)
    all_sf.loc[idx, "resid02"] = (d.medAB02.values - pred02)
    all_sf.loc[idx, "valid_filt"] = bool(f["valid"])
all_sf.to_csv(os.path.join(W, "star_filter_all.csv"), index=False)

# ---- replication info per star-filter ------------------------------------------
rep = {}
md = m.copy()
for (sid, filt), d in md.groupby(["source_id", "filt"]):
    subs = d.groupby("subfield").AB.median()
    # per-detection AB residual needs prediction; use medAB-based resid sign per subfield:
    rep[(int(sid), filt)] = dict(n_sub=len(subs), sub_meds=subs.to_dict(),
                                 odd_med=float(np.median(d.AB.values[0::2])) if len(d) >= 2 else np.nan,
                                 even_med=float(np.median(d.AB.values[1::2])) if len(d) >= 2 else np.nan)
def replicated(row):
    r = rep.get((int(row.source_id), row.filt))
    if r is None or row.n_det < 2 or not np.isfinite(row.resid) or row.resid == 0:
        return False
    sgn = np.sign(row.resid)
    if r["n_sub"] >= 2:
        # subfield medians re-expressed as deviations require per-subfield predicted mag (same G,colour) -> sign of (subAB - overall_pred)
        return True  # refined below with actual subdetail table
    return False

# subfield median residuals (proper replication test)
sub_rows = []
for (sid, filt), d in md.groupby(["source_id", "filt"]):
    g0 = d.phot_g_mean_mag.iloc[0]; c0 = d.bp_rp.iloc[0]; f = fits.get(filt)
    if f is None or not np.isfinite(c0): continue
    pred = g0 + float(predict(filt, np.array([c0]))[0])
    for sf_, dd in d.groupby("subfield"):
        sub_rows.append(dict(source_id=int(sid), filt=filt, subfield=int(sf_), n=len(dd),
                             resid_sub=float(np.median(dd.AB.values)) - pred))
subres = pd.DataFrame(sub_rows)
subres.to_csv(os.path.join(W, "star_filter_subfield.csv"), index=False)

def category(row):
    if not row.in_colour_range or not np.isfinite(row.resid):
        return "COLOUR-EXTRAPOLATED"
    if not row.valid_filt:
        return "NOT_CALIBRATED"
    if row.n_det < 2:
        return "INSUFFICIENT-EPOCHS"
    f = fits[row.filt]; thr = max(0.20, 5 * f["sigma"])
    s = subres[(subres.source_id == row.source_id) & (subres.filt == row.filt)]
    sgn = np.sign(row.resid)
    repl = False
    if len(s) >= 2:
        repl = bool((np.sign(s.resid_sub.values) == sgn).sum() >= 2)
    else:
        # single subfield: >=3 detections and odd/even halves same sign (per-detection resid sign)
        d = md[(md.source_id == row.source_id) & (md.filt == row.filt)]
        if len(d) >= 3:
            pred = row.phot_g_mean_mag + float(predict(row.filt, np.array([row.bp_rp]))[0])
            r_ = d.AB.values - pred
            repl = bool(np.sign(np.median(r_[0::2])) == sgn and np.sign(np.median(r_[1::2])) == sgn)
    if abs(row.resid) <= 0.10:
        return "RECOVERED"
    if row.resid >= thr and np.isfinite(row.resid02) and row.resid02 >= 0.15 and repl:
        return "FLUX-LOSS-OUTLIER"
    if row.resid <= -thr and np.isfinite(row.resid02) and row.resid02 <= -0.15 and repl:
        return "FLUX-EXCESS-OUTLIER"
    return "INTERMEDIATE"

bright_sf = all_sf[all_sf.phot_g_mean_mag < 13.0].copy()
bright_sf["category"] = [category(r) for r in bright_sf.itertuples()]
bright_sf["sat_flagged"] = bright_sf.sat_frac >= 0.5
bright_sf.to_csv(os.path.join(W, "star_filter.csv"), index=False)
print(bright_sf.category.value_counts().to_dict(), flush=True)

# ---- onset curve (C2) ------------------------------------------------------------
def gbin(g):
    if g < 13: return "<13"
    if g < 15: return "[13,15)"
    if g < 16.5: return "[15,16.5)"
    return "[16.5,19]"
on = all_sf[all_sf.in_colour_range & np.isfinite(all_sf.resid)].copy()
on["gbin"] = onc = on.phot_g_mean_mag.map(gbin)
catmap = {(int(r.source_id), r.filt): r.category for r in bright_sf.itertuples()}
on["is_outlier"] = [catmap.get((int(r.source_id), r.filt), "") in ("FLUX-LOSS-OUTLIER", "FLUX-EXCESS-OUTLIER") for r in on.itertuples()]
onset = on.groupby(["filt", "gbin"]).agg(n=("resid", "size"), med_resid=("resid", "median"),
                                         frac_out=("is_outlier", "mean")).reset_index()
onset.to_csv(os.path.join(W, "onset.csv"), index=False)

# ---- controls C1 (identical categories on non-bright samples) ---------------------
ctrl_rows = []
for label, mask in [("fit_sample", (all_sf.source_id.isin(sft.source_id))),
                    ("G13_15", (all_sf.phot_g_mean_mag >= 13) & (all_sf.phot_g_mean_mag < 15)),
                    ("G15_16.5", (all_sf.phot_g_mean_mag >= 15) & (all_sf.phot_g_mean_mag < 16.5))]:
    d = all_sf[mask & all_sf.in_colour_range & np.isfinite(all_sf.resid)].copy()
    cats = []
    for r in d.itertuples():
        rr = pd.Series(dict(source_id=int(r.source_id), filt=r.filt, resid=r.resid, resid02=r.resid02,
                            n_det=r.n_det, in_colour_range=True, valid_filt=r.valid_filt,
                            phot_g_mean_mag=r.phot_g_mean_mag, bp_rp=r.bp_rp))
        cats.append(category(rr))
    d["category"] = cats
    ctrl_rows.append(dict(sample=label, n=len(d),
                          n_loss=int((d.category == "FLUX-LOSS-OUTLIER").sum()),
                          n_excess=int((d.category == "FLUX-EXCESS-OUTLIER").sum()),
                          med_resid=float(d.resid.median()) if len(d) else np.nan))
pd.DataFrame(ctrl_rows).to_csv(os.path.join(W, "controls_summary.csv"), index=False)
print(ctrl_rows, flush=True)

# ---- C3 bp_rp scramble -------------------------------------------------------------
rng = np.random.default_rng(20261213)
scr_rows = []
sft2 = sft.copy()
for filt, d in sft2.groupby("filt"):
    perm = rng.permutation(d.bp_rp.values)
    y = (d.medAB - d.phot_g_mean_mag).values
    coef, sigma, keep = robust_fit(perm, y)
    scr_rows.append(dict(filt=filt, sigma_scramble=sigma, n_keep=int(keep.sum())))
pd.DataFrame(scr_rows).to_csv(os.path.join(W, "scramble_fit.csv"), index=False)

# ---- planted gate test (A1.7) -------------------------------------------------------
plant_rows = []
for filt, d in sft.groupby("filt"):
    f = fits[filt]
    if not f["valid"]: continue
    base_resid = (d.medAB.values - (d.phot_g_mean_mag.values + predict(filt, d.bp_rp.values)))
    base02 = (d.medAB02.values - (d.phot_g_mean_mag.values + predict(filt, d.bp_rp.values, aper=True)))
    for delta in (0.0, 0.15, 0.30, 0.60):
        # gate power without replication requirement is an upper bound; replication
        # is a property of the real detections, so planted rows use the resid gates only.
        thr = max(0.20, 5 * f["sigma"])
        loss = (base_resid + delta >= thr) & (base02 + delta >= 0.15)
        plant_rows.append(dict(filt=filt, delta=delta, n=len(d), frac_loss=float(np.mean(loss))))
pd.DataFrame(plant_rows).to_csv(os.path.join(W, "planted_gate.csv"), index=False)
print(plant_rows, flush=True)

# ---- pixel subjects (A1.8) ------------------------------------------------------------
subj = []
outl = bright_sf[bright_sf.category.isin(["FLUX-LOSS-OUTLIER", "FLUX-EXCESS-OUTLIER"])].copy()
outl["absres"] = outl.resid.abs()
for cat, cap in [("FLUX-LOSS-OUTLIER", 6), ("FLUX-EXCESS-OUTLIER", 6)]:
    d = outl[outl.category == cat].sort_values(["absres", "phot_g_mean_mag"], ascending=[False, True]).head(cap)
    for r in d.itertuples():
        det_row = md[(md.source_id == r.source_id) & (md.filt == r.filt)].sort_values("exp").iloc[0]
        subj.append(dict(kind=cat, source_id=int(r.source_id), phot_g_mean_mag=float(r.phot_g_mean_mag),
                         bp_rp=float(r.bp_rp), resid=float(r.resid), filt=r.filt, exp=det_row.exp, det=det_row.det,
                         prog=str(det_row.prog), subfield=int(det_row.subfield),
                         x_psf=float(det_row.x_psf), y_psf=float(det_row.y_psf), cat_flux=float(det_row.psf_flux)))
rec = bright_sf[bright_sf.category.isin(["RECOVERED", "INTERMEDIATE"])].sort_values("source_id").reset_index(drop=True)
if len(rec):
    idx = np.unique(np.round(np.linspace(0, len(rec) - 1, min(24, len(rec)))).astype(int))
    for r in rec.iloc[idx].itertuples():
        det_row = md[(md.source_id == r.source_id) & (md.filt == r.filt)].sort_values("exp").iloc[0]
        subj.append(dict(kind="subsample_bright", source_id=int(r.source_id), phot_g_mean_mag=float(r.phot_g_mean_mag),
                         bp_rp=float(r.bp_rp), resid=float(r.resid), filt=r.filt, exp=det_row.exp, det=det_row.det,
                         prog=str(det_row.prog), subfield=int(det_row.subfield),
                         x_psf=float(det_row.x_psf), y_psf=float(det_row.y_psf), cat_flux=float(det_row.psf_flux)))
pd.DataFrame(subj).to_csv(os.path.join(W, "pixel_subjects.csv"), index=False)
print("pixel subjects", len(subj), flush=True)

json.dump(dict(fits={k: dict(sigma=v["sigma"], valid=v["valid"], n_fit=v["n_fit"]) for k, v in fits.items()},
               bright_categories=bright_sf.category.value_counts().to_dict(),
               n_bright_star_filter=len(bright_sf), n_outliers=int(len(outl))),
          open(os.path.join(W, "predict_summary.json"), "w"), indent=1, default=str)
print("DONE 02_predict")
