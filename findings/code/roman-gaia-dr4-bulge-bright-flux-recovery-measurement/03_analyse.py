import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import numpy as np, pandas as pd

W = "./work/muse_bulgebrightflux"
calib = pd.read_csv(f"{W}/controls_calib.csv")
meas = pd.read_csv(f"{W}/measurements.csv")
RADII = [5,10,20,40,70,100]

def design(df):
    return np.column_stack([np.ones(len(df)), df.G.to_numpy(float), df.bp_rp.to_numpy(float), df.bp_rp.to_numpy(float)**2])
def fit_filter(df):
    d = df[np.isfinite(df.psf_flux) & (df.psf_flux > 0)].copy()
    X, y = design(d), np.log10(d.psf_flux.to_numpy(float))
    keep = np.ones(len(d), bool); coef = None
    for _ in range(3):
        coef, *_ = np.linalg.lstsq(X[keep], y[keep], rcond=None)
        resid = y - X @ coef
        s = 1.4826 * np.median(np.abs(resid[keep] - np.median(resid[keep])))
        keep = np.abs(resid) < 4 * max(s, 1e-6)
    resid = y - X @ coef
    return coef, int(keep.sum()), float(np.sqrt(np.mean(resid[keep]**2))), d

calib = calib[calib.sep_arcsec < 0.5].copy()  # Amendment A6 clean-match controls only
coefs, calib_info = {}, []
for filt, g in calib.groupby("filt"):
    if len(g) < 30:
        calib_info.append(dict(filt=filt, n=len(g), n_keep=0, a=np.nan, b_G=np.nan, c_col=np.nan, d_col2=np.nan, rms_dex=np.nan))
        print(filt, "SKIP fit: n(sep<0.5)=", len(g), flush=True); continue
    coef, nkeep, rms, d = fit_filter(g); coefs[filt] = coef
    calib_info.append(dict(filt=filt, n=len(d), n_keep=nkeep, a=coef[0], b_G=coef[1], c_col=coef[2], d_col2=coef[3], rms_dex=rms))
    print(filt, calib_info[-1], flush=True)
pd.DataFrame(calib_info).to_csv(f"{W}/calibration.csv", index=False)
def predict(df):
    out = np.full(len(df), np.nan)
    for filt, g in df.groupby("filt"):
        if filt in coefs: out[g.index.to_numpy()] = 10 ** (design(g) @ coefs[filt])
    return out
meas["F_pred"] = predict(meas)
meas["pred_AB"] = 31.4 - 2.5*np.log10(meas.F_pred.where(meas.F_pred>0))
# Rc (frozen crowding-aware truncated radius)
def compute_Rc(nn):
    lim = min(100.0, max(10.0, 0.5*float(nn))) if np.isfinite(nn) else 100.0
    cand = [r for r in RADII if r <= lim]
    return max(cand) if cand else 5
meas["Rc"] = meas.nn_sig_px.map(compute_Rc)
meas["F_crowd"] = [meas[f"F{int(r)}"].iloc[i] if np.isfinite(meas[f"F{int(r)}"].iloc[i]) else np.nan for i, r in enumerate(meas.Rc)]
# C_filt from stamp controls Tier A+B quality (fallback pooled if n<10, flagged in corr table)
bey_cols = [c for c in meas.columns if c.startswith("bey_") and c.endswith("_maskfrac")]
meas["quality"] = (meas.maskfrac100 <= 0.50) & (meas[bey_cols].max(axis=1) <= 0.60)
ctrl = meas[meas.kind=="control"].copy()
corr_rows = []
corr = {}
for filt, g in ctrl.groupby("filt"):
    okq = g[g.quality & g.tier.isin(["A","B"]) & np.isfinite(g.F_tot) & np.isfinite(g.psf_flux) & (g.psf_flux>0)]
    used_fallback = False
    if len(okq) < 10:
        okq = g[np.isfinite(g.F_tot) & np.isfinite(g.psf_flux) & (g.psf_flux>0)]; used_fallback = True
    cval = float(np.median(okq.F_tot/okq.psf_flux)) if len(okq) else np.nan
    corr[filt] = cval
    corr_rows.append(dict(filt=filt, C_filt=cval, n_ctrl=len(okq), fallback_pooled=used_fallback))
print("C_filt", corr, flush=True)
# C per (filter,Rc)
corr_rc = {}
for (filt, rc), g in ctrl.groupby(["filt","Rc"]):
    okq = g[g.quality & g.tier.isin(["A","B"]) & np.isfinite(g.F_crowd) & (g.psf_flux>0)]
    if len(okq) >= 10:
        corr_rc[(filt,int(rc))] = float(np.median(okq.F_crowd/okq.psf_flux))
    else:
        # fallback: pooled-Rc per filter from controls (counts-based, recorded)
        gg = ctrl[(ctrl.filt==filt) & ctrl.quality & ctrl.tier.isin(["A","B"]) & np.isfinite(g.F_crowd) & (g.psf_flux>0)]
        corr_rc[(filt,int(rc))] = float(np.median(gg.F_crowd/gg.psf_flux)) if len(gg) else corr.get(filt, np.nan)
pd.DataFrame(corr_rows).to_csv(f"{W}/aperture_correction.csv", index=False)
pd.DataFrame([dict(filt=k[0], Rc=k[1], C_Rc=v) for k,v in sorted(corr_rc.items())]).to_csv(f"{W}/aperture_correction_Rc.csv", index=False)
meas["C_filt"] = meas.filt.map(corr)
meas["C_Rc"] = [corr_rc.get((f,int(r)), np.nan) for f,r in zip(meas.filt, meas.Rc)]
meas["R"] = meas.F_tot/meas.F_pred
meas["R_corr"] = meas.R/meas.C_filt
meas["R_crowd_corr"] = (meas.F_crowd/meas.F_pred)/meas.C_Rc
meas["R_kron"] = meas.kron_flux/meas.F_pred
meas["R_psfcat"] = meas.psf_flux/meas.F_pred
meas["R_ap100"] = meas.F100/meas.F_pred/meas.C_filt
_sepmed_pre = meas[(meas.kind=="bright") & (meas.tier=="A")].groupby("filt").sep.median()
meas["matchfail_filt"] = meas.filt.map(_sepmed_pre) >= 0.3
meas.to_csv(f"{W}/measurements_ratio.csv", index=False)

_sepmed = meas[(meas.kind=="bright") & (meas.tier=="A")].groupby("filt").sep.median()
meas["matchfail_filt"] = meas.filt.map(_sepmed) >= 0.3
print("bright median sep by filt:", _sepmed.round(3).to_dict(), "MATCHFAIL(>=0.3as):", sorted(_sepmed[_sepmed>=0.3].index), flush=True)
bright_all = meas[(meas.kind=="bright") & np.isfinite(meas.R_corr) & (meas.R_corr>0)].copy()
bright = bright_all[bright_all.quality & (bright_all.tier=="A") & (~bright_all.matchfail_filt)].copy()
bright["Gbin"] = pd.cut(bright.G, [-99,10,11,12,13], labels=["<10","10-11","11-12","12-13"])
bright["predABbin"] = pd.cut(bright.pred_AB, [-99,11,12,13,14,99], labels=["<11","11-12","12-13","13-14",">14"])
def med_table(df, keys):
    if len(df)==0: return pd.DataFrame()
    g = df.groupby(keys, observed=True)
    return g.agg(n=("R_corr","size"), n_src=("source_id","nunique"), med_Rcorr=("R_corr","median"),
                 mad_Rcorr=("R_corr", lambda v: 1.4826*np.median(np.abs(np.log10(v)-np.median(np.log10(v)))) if len(v) else np.nan),
                 med_R=("R","median"), med_Rkron=("R_kron","median"), med_Rpsfcat=("R_psfcat","median"),
                 med_Rap100=("R_ap100","median"), med_Rcrowd=("R_crowd_corr","median"),
                 med_nan_core=("nanfrac_core11","median"), med_maskfrac100=("maskfrac100","median"), med_Ftot=("F_tot","median"), med_Fpred=("F_pred","median"),
                 med_peak=("peak11","median"), med_nnsig=("nn_sig_px","median")).reset_index()
med_table(bright, ["filt","Gbin"]).to_csv(f"{W}/law_filter_Gbin.csv", index=False)
med_table(bright, ["subfield","filt"]).to_csv(f"{W}/law_subfield_filter.csv", index=False)
med_table(bright, ["subfield"]).to_csv(f"{W}/law_subfield.csv", index=False)
med_table(bright, ["filt"]).to_csv(f"{W}/law_filter.csv", index=False)
med_table(bright, ["Gbin"]).to_csv(f"{W}/law_Gbin.csv", index=False)
med_table(bright, ["filt","predABbin"]).to_csv(f"{W}/law_filter_predAB.csv", index=False)
med_table(bright, ["tier"]).to_csv(f"{W}/law_tierA.csv", index=False)
# Tier B secondary + NN bins (all tiers for bin table)
bB = bright_all[bright_all.quality & (bright_all.tier=="B") & (~bright_all.matchfail_filt)].copy()
med_table(bB, ["filt"]).to_csv(f"{W}/law_tierB_filter.csv", index=False)
med_table(bB, ["filt","Gbin"] if "Gbin" in bB else ["filt"]).to_csv(f"{W}/law_tierB_filter_Gbin.csv", index=False) if len(bB) else None
nnb = bright_all[bright_all.quality].copy()
nnb["nnbin"] = pd.cut(nnb.nn_sig_px, [-1,20,40,90,1e9], labels=["<20","20-40","40-90",">=90"])
med_table(nnb, ["nnbin"]).to_csv(f"{W}/law_nnbin.csv", index=False)
med_table(nnb, ["filt","nnbin"]).to_csv(f"{W}/law_filter_nnbin.csv", index=False)
# crowd law per filter / Rc
if len(bright):
    bright[["filt","Rc"]].value_counts(dropna=False)
    med_table(bright, ["filt","Rc"]).to_csv(f"{W}/law_crowd_filter_Rc.csv", index=False)
# growth
grow=[]
for (kind,filt), g0 in meas[meas.quality & (~meas.matchfail_filt)].groupby(["kind","filt"]):
    gg = g0[np.isfinite(g0.F_pred)]
    if kind=="bright": gg = gg[(gg.G<13) & (gg.tier=="A")]
    row=dict(kind=kind, filt=filt, n=len(gg))
    for r in RADII:
        row[f"med_F{r}_over_pred"] = float(np.median(gg[f"F{r}"]/gg.F_pred)) if len(gg) else np.nan
    row["med_Ftot_over_pred_corr"] = float(np.median(gg.F_tot/gg.F_pred/gg.C_filt)) if len(gg) else np.nan
    row["med_Rcrowd"] = float(np.median(gg.R_crowd_corr)) if len(gg) else np.nan
    grow.append(row)
pd.DataFrame(grow).to_csv(f"{W}/growth.csv", index=False)
# corridors per Gbin (Tier A)
cor=[]
for (filt,gb), g in bright.groupby(["filt","Gbin"], observed=True):
    row=dict(filt=filt, Gbin=str(gb), n=len(g))
    for tag in ("px","mx","py","my"):
        row[f"med_bey_{tag}_over_pred"] = float(np.median(g[f"bey_{tag}"]/g.F_pred)) if len(g) else np.nan
        row[f"med_corr_{tag}_over_pred"] = float(np.median(g[f"corr_{tag}"]/g.F_pred)) if len(g) else np.nan
    cor.append(row)
pd.DataFrame(cor).to_csv(f"{W}/corridors.csv", index=False)
det = med_table(bright, ["det"]); det.to_csv(f"{W}/per_detector.csv", index=False)
med_table(bright, ["filt","det"]).to_csv(f"{W}/per_detector_filter.csv", index=False)
sh = meas[np.isfinite(meas.F_shift40)]
sh_stats = dict(n=len(sh), med_Fshift40=float(sh.F_shift40.median()) if len(sh) else np.nan,
                med_abs_Fshift40=float(sh.F_shift40.abs().median()) if len(sh) else np.nan,
                med_Fshift40_over_Ftot_bright=float((sh[sh.kind=="bright"].F_shift40/sh[sh.kind=="bright"].F_tot).median()) if (sh.kind=="bright").any() else np.nan)
with open(f"{W}/shifted_summary.txt","w") as f: f.write(str(sh_stats)+"\n")
# frozen outlier gate -> UNKNOWN-OBJECTS
bright = bright[np.isfinite(bright.R_crowd_corr) & (bright.R_crowd_corr>0)].copy()
bright["logR"] = np.log10(bright.R_crowd_corr)
flags=[]; gate_info={}
for filt, g in bright.groupby("filt"):
    gg = g
    used = "A"
    if len(gg) < 20:
        gg = bright_all[bright_all.quality & (bright_all.tier.isin(["A","B"])) & (bright_all.filt==filt) & np.isfinite(bright_all.R_crowd_corr) & (bright_all.R_crowd_corr>0)].copy()
        gg["logR"] = np.log10(gg.R_crowd_corr); used = "A+B(fallback n<20)"
    if len(gg)==0: continue
    m = float(np.median(gg.logR)); s = float(1.4826*np.median(np.abs(gg.logR-m))); thr = max(0.30, 5*s)
    gate_info[filt] = dict(pool=used, median_logR=m, mad_sigma=s, thr_dex=thr, n=len(gg))
    hit = gg[np.abs(gg.logR-m) > thr].copy(); hit["gate_pool"]=used; hit["gate_thr_dex"]=thr; flags.append(hit)
flag = pd.concat(flags, ignore_index=True) if flags else bright.iloc[0:0].copy()
if len(flag):
    agg = flag.groupby("source_id").agg(n_flag=("logR","size")).reset_index()
    tot = bright_all[bright_all.quality].groupby("source_id").size().rename("n_meas").reset_index()
    agg = agg.merge(tot, on="source_id", how="left")
    flag = flag.merge(agg[["source_id","n_flag","n_meas"]], on="source_id")
    def disp(v):
        if len(v)>=2 and bool(np.all(v>0) or np.all(v<0)): return "repeatable-outlier"
        if len(v)>=2: return "repeatable-mixed-sign"
        return "single-exposure-outlier"
    # sign relative to filter median: use logR - gate median approx via sign of logR-median per row stored? use deviation sign
    flag["dev_sign"] = np.sign(flag.logR - flag.groupby("filt").logR.transform("median"))
    dmap = flag.groupby("source_id").dev_sign.apply(lambda v: "repeatable-outlier" if len(v)>=2 and (np.all(v>0) or np.all(v<0)) else ("repeatable-mixed-sign" if len(v)>=2 else "single-exposure-outlier"))
    flag["disposition"] = flag.source_id.map(dmap)
keep = ["source_id","ra_gaia","dec_gaia","G","bp_rp","subfield","exp","filt","det","tier","nn_sig_px","nn_all_arcsec","Rc",
        "sep","F_tot","F_crowd","F_pred","R_corr","R_crowd_corr","R_kron","R_psfcat","psf_flux","kron_flux","image_flags",
        "nanfrac_core11","maskfrac100","n_flag","n_meas","disposition","gate_pool","gate_thr_dex"]
for c in keep:
    if c not in flag: flag[c]=np.nan
flag[keep].sort_values(["disposition","source_id","filt"]).to_csv(f"{W}/UNKNOWN-OBJECTS.csv", index=False)
with open(f"{W}/outlier_gate.txt","w") as f:
    f.write(str(gate_info)+"\n"); f.write(f"flagged rows={len(flag)} unique={flag.source_id.nunique() if len(flag) else 0}\n")
    if len(flag): f.write(flag.groupby("disposition").size().to_string()+"\n")
with open(f"{W}/summary.txt","w") as f:
    f.write(f"calibration: {calib_info}\nC_filt={corr}\nC_Rc={corr_rc}\n")
    f.write(f"bright measured={int((meas.kind=="bright").sum())} quality={int(meas[(meas.kind=="bright")].quality.sum())} TierA headline(Rcrowd finite)={len(bright)} unique={bright.source_id.nunique() if len(bright) else 0}\n")
    f.write(f"TierB quality bright={len(bB)}\ncontrol stamp rows={int((meas.kind=="control").sum())}\nshifted: {sh_stats}\n")
    f.write(f"outlier gate: {gate_info} flagged={len(flag)}\n")
    if len(bright):
        f.write("\nlaw per filter (Tier A):\n"+med_table(bright,["filt"]).to_string(index=False)+"\n")
        f.write("\nlaw per subfield x filter (Tier A):\n"+med_table(bright,["subfield","filt"]).to_string(index=False)+"\n")
        f.write("\nlaw per filter x Gbin:\n"+med_table(bright,["filt","Gbin"]).to_string(index=False)+"\n")
    if len(nnb):
        f.write("\nNNbin (all tiers, quality):\n"+med_table(nnb,["nnbin"]).to_string(index=False)+"\n")
    if len(det):
        f.write("\nper detector:\n"+det.to_string(index=False)+"\n")
print(open(f"{W}/summary.txt").read())
