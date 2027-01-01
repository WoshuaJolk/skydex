import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[k]="1"
import numpy as np, pandas as pd
ROOT="the project root"; W=ROOT+"/work/muse_gaiadr4lmcbright/"
M=pd.read_csv(W+"measurements.csv",dtype={"prog":str,"filt":str,"epoch":str,"exp":str,"kind":str})
CAL=pd.read_parquet(W+"calibration_pool.parquet")
CAL["prog"]=CAL["prog"].astype(str); CAL["filt"]=CAL["filt"].astype(str)
def fit_cal(df):
    # v4: slope b fixed -0.4; subset bp_rp in [-0.5,3], G<=19.5. Free-slope fit as diagnostic.
    d0=df[np.isfinite(df.psf_flux)&(df.psf_flux>0)&np.isfinite(df.G)&np.isfinite(df.bp_rp)].copy()
    d=d0[(d0.bp_rp>=-0.5)&(d0.bp_rp<=3.0)&(d0.G<=19.5)].copy()
    y=np.log10(d.psf_flux.values)+0.4*d.G.values
    X=np.c_[np.ones(len(d)),d.bp_rp.values,d.bp_rp.values**2]
    keep=np.ones(len(d),bool); coef3=None
    for it in range(3):
        coef3,_,_,_=np.linalg.lstsq(X[keep],y[keep],rcond=None)
        resid=y-X@coef3; s=1.4826*np.median(np.abs(resid[keep]-np.median(resid[keep])))
        if s<=0: break
        keep=np.abs(resid-np.median(resid[keep]))<4*s
    resid=y-X@coef3
    coef=np.array([coef3[0],-0.4,coef3[1],coef3[2]])
    # free-slope diagnostic on same subset
    yf=np.log10(d.psf_flux.values); Xf=np.c_[np.ones(len(d)),d.G.values,d.bp_rp.values,d.bp_rp.values**2]
    cf,_,_,_=np.linalg.lstsq(Xf[keep],yf[keep],rcond=None)
    return coef, dict(n=int(len(d)),n_pool=int(len(d0)),nkeep=int(keep.sum()),clipped=int((~keep).sum()),
                      b_free=float(cf[1]),
                      rms_dex=float(np.sqrt(np.mean(resid[keep]**2))) if keep.any() else np.nan,
                      mad_dex=float(1.4826*np.median(np.abs(resid[keep]-np.median(resid[keep])))) if keep.any() else np.nan)
def pred(coef,G,bp):
    return 10**(coef[0]+coef[1]*G+coef[2]*bp+coef[3]*bp**2)
fits={}; fitrows=[]
for (prog,filt),g in CAL.groupby(["prog","filt"]):
    coef,stats=fit_cal(g); fits[(prog,filt)]=coef
    fitrows.append(dict(prog=prog,filt=filt,a=coef[0],b=coef[1],c=coef[2],d=coef[3],**stats,
                        Gmin=float(g.G.min()),Gmax=float(g.G.max()),bpmin=float(g.bp_rp.min()),bpmax=float(g.bp_rp.max())))
    print(prog,filt,stats,coef,flush=True)
FITS=pd.DataFrame(fitrows); FITS.to_csv(W+"calibration_fits.csv",index=False)
M["F_pred"]=np.nan; M["fit_ok"]=False
for (prog,filt),idx in M.groupby(["prog","filt"]).groups.items():
    if (prog,filt) in fits:
        M.loc[idx,"F_pred"]=pred(fits[(prog,filt)],M.loc[idx,"G"].values,M.loc[idx,"bp_rp"].values); M.loc[idx,"fit_ok"]=True
M["F_prim"]=M["F_rec"] if "F_rec" in M else M["F_tot"]
M["R_rawprim"]=M.F_prim/M.F_pred; M["R_psf"]=M.psf_flux/M.F_pred; M["R_kron"]=M.kron_flux/M.F_pred
M["R_oldtot"]=M.F_tot/M.F_pred if "F_tot" in M else np.nan
M["logR"]=np.log10(M["R_rawprim"].where(M["R_rawprim"]>0))
_qmask = (M.maskfrac20<=0.30)&(M.maskfrac_beyond20_max<=0.50) if "maskfrac20" in M else (M.maskfrac100<=0.15)&(M.maskfrac_beyond100_max<=0.30)
_qcentre = (M.centre_fallback==0) if "centre_fallback" in M else True
M["colour_ok"]=(M.bp_rp>=-0.5)&(M.bp_rp<=3.0)
M["quality"]=(M.edge_fail==0)&_qmask&_qcentre&M.colour_ok&(M.F_pred>0)&np.isfinite(M.F_prim)
# ADDITIVE contamination A (v3) per prog-filter from stamp controls; multiplicative C diagnostic only
arows=[]; Amap={}; Cmap={}
for (prog,filt),g in M[(M.kind=="control")&M.quality].groupby(["prog","filt"]):
    gg=g[np.isfinite(g.F_prim)&np.isfinite(g.psf_flux)]
    Amap[(prog,filt)]=float(np.median(gg.F_prim-gg.psf_flux)) if len(gg) else np.nan
    Cmap[(prog,filt)]=float(np.median(gg.F_prim/gg.psf_flux)) if len(gg) else np.nan
for (prog,filt,epoch),g in M[(M.kind=="control")&M.quality].groupby(["prog","filt","epoch"]):
    gg=g[np.isfinite(g.F_prim)&np.isfinite(g.psf_flux)]
    a=float(np.median(gg.F_prim-gg.psf_flux)) if len(gg) else np.nan
    c=float(np.median(gg.F_prim/gg.psf_flux)) if len(gg) else np.nan
    arows.append(dict(prog=prog,filt=filt,epoch=epoch,n=len(gg),A_additive=a,C_mult_diag=c,
                      A_pooled=Amap.get((prog,filt),np.nan),C_pooled=Cmap.get((prog,filt),np.nan)))
Cdf=pd.DataFrame(arows)
if len(Cdf):
    Cdf["A_used"]=np.where(Cdf["n"]>=20,Cdf["A_additive"],Cdf["A_pooled"])
else:
    Cdf=pd.DataFrame(columns=["prog","filt","epoch","n","A_additive","C_mult_diag","A_pooled","C_pooled","A_used"])
Cdf.to_csv(W+"aperture_corrections.csv",index=False)
amap_epoch={(r.prog,r.filt,r.epoch):r.A_used for r in Cdf.itertuples()}
M["A_applied"]=[amap_epoch.get((r.prog,r.filt,r.epoch),Amap.get((r.prog,r.filt),0.0)) for r in M.itertuples()]
M["F_corr"]=M.F_prim-M.A_applied
M["R"]=M.F_corr/M.F_pred
M["R_corr"]=M["R"]; M["logRcorr"]=np.log10(M["R_corr"].where(M["R_corr"]>0))
M.to_csv(W+"measurements_with_ratios.csv",index=False)
def medtable(df,keys):
    rows=[]
    for key,g in df.groupby(keys):
        if not isinstance(key,tuple): key=(key,)
        r={k:v for k,v in zip(keys,key)}; r["n"]=len(g)
        for col in ["R_corr","R","R_psf","R_kron","F100","F_tot"]:
            if col in g: r["med_"+col]=float(np.nanmedian(g[col])) if col in ("R_corr","R","R_psf","R_kron") else float(np.nanmedian(g[col]))
        if "logRcorr" in g: r["mad_logRcorr"]=float(1.4826*np.nanmedian(np.abs(g.logRcorr-np.nanmedian(g.logRcorr)))) if len(g)>2 else np.nan
        for R in [3,5,10,20,40,70,100,160]:
            col=f"F{R}"
            if col in g and "F_pred" in g: r[f"med_F{R}_over_pred"]=float(np.nanmedian(g[col]/g.F_pred))
        for col in ["nanfrac_core11","len_xp_20","len_yp_20","peak_core11","G"]:
            if col in g: r["med_"+col]=float(np.nanmedian(g[col]))
        rows.append(r)
    return pd.DataFrame(rows)
bright=M[(M.kind=="bright")&M.quality].copy()
ctrl=M[(M.kind=="control")&M.quality].copy()
headline=medtable(bright,["prog","filt","epoch"]); headline.to_csv(W+"headline_bright.csv",index=False)
ctrl_tab=medtable(ctrl,["prog","filt","epoch"]); ctrl_tab.to_csv(W+"headline_controls.csv",index=False)
bright["Gbin"]=pd.cut(bright.G,[-99,10,11,12,13],labels=["<10","10-11","11-12","12-13"])
gb=medtable(bright,["prog","filt","Gbin"]); gb.to_csv(W+"by_Gbin.csv",index=False)
det=medtable(bright,["det"]); det.to_csv(W+"by_detector.csv",index=False)
detf=medtable(bright,["prog","filt","det"]); detf.to_csv(W+"by_prog_filt_detector.csv",index=False)
sep_tight=medtable(bright[bright.sep_arcsec<=0.3],["prog","filt","epoch"]); sep_tight.to_csv(W+"bright_sep_tight.csv",index=False)
bright["sepbin"]=pd.cut(bright.sep_arcsec,[0,0.3,1.0,1.5],labels=["<=0.3","0.3-1.0",">1.0"])
sepbin=medtable(bright,["prog","filt","sepbin"]); sepbin.to_csv(W+"by_sepbin.csv",index=False)
# shifted control stats
shift_stats=M.groupby(["prog","filt","kind"]).apply(lambda g: pd.Series({
    "n":len(g),"med_Fshift40":float(np.nanmedian(g.Fshift40)),"med_Fshift_over_Ftot":float(np.nanmedian(g.Fshift40/g.F_tot)) if "F_tot" in g else np.nan}),include_groups=False).reset_index()
shift_stats.to_csv(W+"shifted_controls.csv",index=False)
# 1018 epoch comparison per source
lines=[]
lines.append("CALIBRATION FITS (log10 psf_flux = a+bG+c bp_rp+d bp_rp^2, 3x4sig clip)")
lines.append(FITS.to_string())
lines.append("\nADDITIVE CORRECTIONS A=median(F_prim-psf_flux) stamp controls (F_prim=F_rec; multiplicative C diagnostic only)")
lines.append(Cdf.to_string())
lines.append(f"\nMEASUREMENTS total={len(M)} bright={int((M.kind=='bright').sum())} bright_quality={len(bright)} controls={int((M.kind=='control').sum())} controls_quality={len(ctrl)} bright_colour_excluded={int(((M.kind=='bright')&(~M.colour_ok)).sum())}")
lines.append(f"bright unique sources quality: {bright.source_id.nunique()} edge_fail rows: {int((M.edge_fail==1).sum())} multi_match bright: {int(M[(M.kind=='bright')].multi_match.astype(bool).sum())}")
lines.append("\nHEADLINE BRIGHT (prog,filt,epoch)")
lines.append(headline.to_string())
lines.append("\nHEADLINE CONTROLS (prog,filt,epoch) - R_corr~1 by construction, pre-correction R scatter is honesty check")
lines.append(ctrl_tab.to_string())
lines.append("\nBY G BIN bright")
lines.append(gb.to_string())
lines.append("\nBY DETECTOR bright pooled")
lines.append(det.to_string())
lines.append("\nBRIGHT SEP<=0.3 SUBSET (secure catalogue match diagnostic)")
lines.append(sep_tight.to_string())
lines.append("\nBY SEP BIN bright")
lines.append(sepbin.to_string())
if "centre_offset_px" in M:
    bm=M[M.kind=="bright"]
    _fb=int(bm.centre_fallback.sum()) if "centre_fallback" in bm else -1
    lines.append("\nCENTRE offsets Gaia-vs-catalogue bright: median=%.2fpx frac>=8px=%.3f fallback_rows=%d"%(float(np.nanmedian(bm.centre_offset_px)),float(np.nanmean(bm.centre_offset_px>=8)),_fb))
lines.append("\nSHIFTED +41+41")
lines.append(shift_stats.to_string())
# outlier gate
out_rows=[]
for (prog,filt),g in bright.groupby(["prog","filt"]):
    gg=g[np.isfinite(g.logRcorr)].copy()
    if len(gg)<5: continue
    m=float(np.median(gg.logRcorr)); s=float(1.4826*np.median(np.abs(gg.logRcorr-m)))
    thr=max(0.30,5*s)
    gg["dev"]=gg.logRcorr-m; gg["flag"]=gg.dev.abs()>thr
    gg["gate_median"]=m; gg["gate_mad"]=s; gg["gate_thr"]=thr
    out_rows.append(gg)
    lines.append(f"\nOUTLIER GATE {prog} {filt}: n={len(gg)} median_logRcorr={m:.4f} mad={s:.4f} thr={thr:.4f} flagged_rows={int(gg.flag.sum())}")
OUT=pd.concat(out_rows,ignore_index=True) if out_rows else bright.iloc[0:0].copy()
if len(OUT):
    OUT.to_csv(W+"bright_with_gate.csv",index=False)
    flagged=OUT[OUT.flag].copy()
    grp=[]
    for sid,g in flagged.groupby("source_id"):
        sign_consistent = bool((g.dev>0).all() or (g.dev<0).all())
        alln=OUT[OUT.source_id==sid]
        grp.append(dict(source_id=int(sid),G=float(g.G.iloc[0]),bp_rp=float(g.bp_rp.iloc[0]),ra=float(g.ra.iloc[0]),dec=float(g.dec.iloc[0]),
                        n_flagged=len(g),n_measured=len(alln),sign_consistent=sign_consistent,
                        repeatable=bool(len(g)>=2 and sign_consistent),
                        med_logRcorr=float(np.median(g.logRcorr)),med_dev=float(np.median(g.dev)),
                        filters=";".join(sorted(set(g.prog.astype(str)+"/"+g.filt.astype(str)+"/"+g.epoch.astype(str)))),
                        dets=";".join(sorted(set("wfi%02d"%d for d in g.det))),
                        seps=";".join("%.2f"%x for x in g.sep_arcsec),
                        Rcorr_vals=";".join("%.3f"%x for x in g.R_corr),
                        nan_core_med=float(np.median(g.nanfrac_core11)),lenxp_med=float(np.median(g.len_xp_20)) if "len_xp_20" in g else np.nan))
    UNK=pd.DataFrame(grp).sort_values(["repeatable","med_dev"],ascending=[False,True])
    UNK.to_csv(W+"UNKNOWN-OBJECTS.csv",index=False)
    lines.append(f"\nFLAGGED rows={len(flagged)} unique sources={flagged.source_id.nunique()} repeatable sources={int(UNK.repeatable.sum()) if len(UNK) else 0}")
    if len(UNK): lines.append(UNK.to_string())
else:
    pd.DataFrame().to_csv(W+"UNKNOWN-OBJECTS.csv",index=False)
    lines.append("\nNo outlier gate computed (no bright quality rows)")
# 1018 epoch A/B per source median difference
if len(bright):
    b18=bright[bright.prog=="1018"]
    piv=b18.pivot_table(index="source_id",columns="epoch",values="logRcorr",aggfunc="median")
    if "A" in piv and "B" in piv:
        d=piv["B"]-piv["A"]; d=d[np.isfinite(d)]
        lines.append(f"\n1018 epoch B-A logRcorr per source: n={len(d)} median={float(np.median(d)):.4f} mad={float(1.4826*np.median(np.abs(d-np.median(d)))):.4f} frac_abs_gt_0.3={float(np.mean(np.abs(d)>0.3)):.3f}")
        d.rename("dlogR_BminusA").to_csv(W+"epoch1018_diff.csv")
open(W+"summary.txt","w").write("\n".join(lines)+"\n")
print("\n".join(lines))
print("DONE03")
