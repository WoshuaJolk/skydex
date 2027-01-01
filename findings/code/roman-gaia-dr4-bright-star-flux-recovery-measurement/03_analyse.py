import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import numpy as np, pandas as pd

W = "./work/muse_gaiadr4brightflux"
calib = pd.read_csv(f"{W}/controls_calib.csv")
meas = pd.read_csv(f"{W}/measurements.csv")

def design(df):
    return np.column_stack([np.ones(len(df)), df.G.to_numpy(float), df.bp_rp.to_numpy(float), df.bp_rp.to_numpy(float) ** 2])

def fit_filter(df):
    d = df[np.isfinite(df.psf_flux) & (df.psf_flux > 0)].copy()
    X, y = design(d), np.log10(d.psf_flux.to_numpy(float))
    keep = np.ones(len(d), bool)
    coef = None
    for _ in range(3):
        coef, *_ = np.linalg.lstsq(X[keep], y[keep], rcond=None)
        resid = y - X @ coef
        s = 1.4826 * np.median(np.abs(resid[keep] - np.median(resid[keep])))
        keep = np.abs(resid) < 4 * max(s, 1e-6)
    resid = y - X @ coef
    return coef, int(keep.sum()), float(np.sqrt(np.mean(resid[keep] ** 2))), d

coefs, calib_info = {}, []
for filt, g in calib.groupby("filt"):
    coef, nkeep, rms, d = fit_filter(g)
    coefs[filt] = coef
    calib_info.append(dict(filt=filt, n=len(d), n_keep=nkeep, a=coef[0], b_G=coef[1], c_col=coef[2], d_col2=coef[3], rms_dex=rms))
    print(filt, calib_info[-1], flush=True)
pd.DataFrame(calib_info).to_csv(f"{W}/calibration.csv", index=False)

def predict(df):
    out = np.full(len(df), np.nan)
    for filt, g in df.groupby("filt"):
        if filt in coefs:
            out[g.index.to_numpy()] = 10 ** (design(g) @ coefs[filt])
    return out

meas["F_pred"] = predict(meas)
# aperture correction per filter from stamp-measured unsaturated controls
ctrl = meas[(meas.kind == "control")].copy()
corr = {}
for filt, g in ctrl.groupby("filt"):
    ok = np.isfinite(g.F_tot) & np.isfinite(g.psf_flux) & (g.psf_flux > 0)
    corr[filt] = float(np.median((g.F_tot / g.psf_flux)[ok]))
print("C_filt", corr, flush=True)
meas["C_filt"] = meas.filt.map(corr)
meas["R"] = meas.F_tot / meas.F_pred
meas["R_corr"] = meas.R / meas.C_filt
meas["R_kron"] = meas.kron_flux / meas.F_pred
meas["R_psfcat"] = meas.psf_flux / meas.F_pred
meas["R_ap100"] = meas.F100 / meas.F_pred / meas.C_filt
meas["pred_AB"] = 31.4 - 2.5 * np.log10(meas.F_pred)
bey_cols = [c for c in meas.columns if c.startswith("bey_") and c.endswith("_maskfrac")]
meas["quality"] = (meas.maskfrac100 <= 0.15) & (meas[bey_cols].max(axis=1) <= 0.30)
meas.to_csv(f"{W}/measurements_ratio.csv", index=False)

bright = meas[(meas.kind == "bright") & meas.quality & np.isfinite(meas.R_corr) & (meas.R_corr > 0)].copy()
bright["Gbin"] = pd.cut(bright.G, [-99, 10, 11, 12, 13], labels=["<10", "10-11", "11-12", "12-13"])
bright["predABbin"] = pd.cut(bright.pred_AB, [-99, 11, 12, 13, 14, 99], labels=["<11", "11-12", "12-13", "13-14", ">14"])

def med_table(df, keys):
    g = df.groupby(keys, observed=True)
    t = g.agg(n=("R_corr", "size"), med_Rcorr=("R_corr", "median"), med_R=("R", "median"),
              med_Rkron=("R_kron", "median"), med_Rpsfcat=("R_psfcat", "median"), med_Rap100=("R_ap100", "median"),
              med_nan_core=("nanfrac_core11", "median"), med_Ftot=("F_tot", "median"), med_Fpred=("F_pred", "median"),
              med_peak=("peak11", "median")).reset_index()
    return t

med_table(bright, ["filt", "Gbin"]).to_csv(f"{W}/law_filter_Gbin.csv", index=False)
med_table(bright, ["prog", "filt", "Gbin"]).to_csv(f"{W}/law_prog_filter_Gbin.csv", index=False)
med_table(bright, ["filt"]).to_csv(f"{W}/law_filter.csv", index=False)
med_table(bright, ["Gbin"]).to_csv(f"{W}/law_Gbin.csv", index=False)
med_table(bright, ["filt", "predABbin"]).to_csv(f"{W}/law_filter_predAB.csv", index=False)

# growth
grow = []
for (kind, filt), g0 in meas[meas.quality].groupby(["kind", "filt"]):
    gg = g0[np.isfinite(g0.F_pred)]
    if kind == "bright":
        gg = gg[gg.G < 13]
    row = dict(kind=kind, filt=filt, n=len(gg))
    for r in (5, 10, 20, 40, 70, 100):
        row[f"med_F{r}_over_pred"] = float(np.median(gg[f"F{r}"] / gg.F_pred / gg.C_filt)) if len(gg) else np.nan
    row["med_Ftot_over_pred_corr"] = float(np.median(gg.F_tot / gg.F_pred / gg.C_filt)) if len(gg) else np.nan
    grow.append(row)
pd.DataFrame(grow).to_csv(f"{W}/growth.csv", index=False)

# corridors per Gbin (fractions of F_pred)
cor = []
for (filt, gb), g in bright.groupby(["filt", "Gbin"], observed=True):
    row = dict(filt=filt, Gbin=str(gb), n=len(g))
    for tag in ("px", "mx", "py", "my"):
        row[f"med_bey_{tag}_over_pred"] = float(np.median(g[f"bey_{tag}"] / g.F_pred))
        row[f"med_corr_{tag}_over_pred"] = float(np.median(g[f"corr_{tag}"] / g.F_pred))
    cor.append(row)
pd.DataFrame(cor).to_csv(f"{W}/corridors.csv", index=False)

# per detector
det = med_table(bright, ["det"])
det.to_csv(f"{W}/per_detector.csv", index=False)
det_f = med_table(bright, ["filt", "det"])
det_f.to_csv(f"{W}/per_detector_filter.csv", index=False)

# shifted control stats
sh = meas[np.isfinite(meas.F_shift40)]
sh_stats = dict(n=len(sh), med_Fshift40=float(sh.F_shift40.median()),
                med_abs_Fshift40=float(sh.F_shift40.abs().median()),
                med_Fshift40_over_Ftot_bright=float((sh[sh.kind=="bright"].F_shift40 / sh[sh.kind=="bright"].F_tot).median()))
with open(f"{W}/shifted_summary.txt", "w") as f:
    f.write(str(sh_stats) + "\n")

# frozen outlier gate
bright["logR"] = np.log10(bright.R_corr)
flags = []
gate_info = {}
for filt, g in bright.groupby("filt"):
    m = float(np.median(g.logR)); s = float(1.4826 * np.median(np.abs(g.logR - m)))
    thr = max(0.30, 5 * s)
    gate_info[filt] = dict(median_logR=m, mad_sigma=s, thr_dex=thr, n=len(g))
    hit = g[np.abs(g.logR - m) > thr].copy()
    flags.append(hit)
flag = pd.concat(flags, ignore_index=True) if flags else bright.iloc[0:0].copy()
if len(flag):
    agg = flag.groupby("source_id").agg(n_flag=("logR", "size"), med_logR=("logR", "median"),
                                        signs=("logR", lambda v: int(np.sum(v > 0)) - int(np.sum(v < 0)))).reset_index()
    tot = bright.groupby("source_id").size().rename("n_meas").reset_index()
    agg = agg.merge(tot, on="source_id")
    flag = flag.merge(agg[["source_id", "n_flag", "n_meas"]], on="source_id")
    flag["disposition"] = np.where((flag.n_flag >= 2) & (flag.groupby("source_id").logR.transform(lambda v: True)),
                                   "repeatable-outlier", "single-exposure-outlier")
    # consistent sign check for repeatable
    cons = flag.groupby("source_id").logR.apply(lambda v: bool(np.all(v > np.median(bright.logR)) or np.all(v < np.median(bright.logR))))
    flag["consistent_sign"] = flag.source_id.map(cons)
    flag.loc[(flag.n_flag >= 2) & (~flag.consistent_sign), "disposition"] = "repeatable-mixed-sign"
keep = ["source_id","prog","exp","filt","det","G","bp_rp","sep","F_tot","F_pred","R_corr","R_kron",
        "psf_flux","kron_flux","image_flags","nanfrac_core11","maskfrac100","nn_distance","n_flag","n_meas","disposition"]
flag[keep].sort_values(["disposition", "source_id"]).to_csv(f"{W}/UNKNOWN-OBJECTS.csv", index=False)
with open(f"{W}/outlier_gate.txt", "w") as f:
    f.write(str(gate_info) + "\n")
    f.write(f"flagged rows={len(flag)} unique sources={flag.source_id.nunique() if len(flag) else 0}\n")
    if len(flag):
        f.write(flag.groupby("disposition").size().to_string() + "\n")

# summary text
with open(f"{W}/summary.txt", "w") as f:
    f.write(f"calibration filters: {calib_info}\nC_filt={corr}\n")
    f.write(f"bright measured rows={int((meas.kind=='bright').sum())} quality={int(meas[meas.kind=='bright'].quality.sum())} headline n={len(bright)} unique sources={bright.source_id.nunique()}\n")
    f.write(f"control stamp rows={int((meas.kind=='control').sum())}\n")
    f.write(f"shifted: {sh_stats}\n")
    f.write(f"outlier gate: {gate_info} flagged rows={len(flag)}\n")
    f.write("\nlaw per filter:\n" + med_table(bright, ["filt"]).to_string(index=False) + "\n")
    f.write("\nlaw per filter x Gbin:\n" + med_table(bright, ["filt", "Gbin"]).to_string(index=False) + "\n")
    f.write("\nlaw per Gbin:\n" + med_table(bright, ["Gbin"]).to_string(index=False) + "\n")
    f.write("\nper detector:\n" + det.to_string(index=False) + "\n")
print(open(f"{W}/summary.txt").read())
