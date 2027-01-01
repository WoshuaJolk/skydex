import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import json, sys, time
sys.path.insert(0,"code/muse_1061brightflux")
import numpy as np, pandas as pd
from growthlib import robust_sigma
W="work/muse_1061brightflux"; RES=f"{W}/results"; t0=time.time()
R=pd.read_csv(f"{RES}/l2_growth.csv",dtype={"source_id":str})
fits=json.load(open(f"{RES}/colour_law_fits.json"))
def primary(row):
    # largest complete unionY
    for L in (85,50,25,10):
        v=row.get(f"F_unionY{L}",np.nan)
        if np.isfinite(v): return float(v),L
    return np.nan,0
vals=[primary(r) for _,r in R.iterrows()]
R["F_rec"]=[v[0] for v in vals]; R["Lmax"]=[v[1] for v in vals]
R["AP_LIM"]=R.Lmax<85
R["R_rec"]=R.F_rec/R.fluxpred
R["R30"]=R.F_r30/R.fluxpred
R["dm"]=-2.5*np.log10(R.R_rec.where(R.R_rec>0))
R["saturated"]=(R.dq_sat_r733>0)
# catalogue ratio diagnostic from gaia_with_pred
g=pd.read_csv(f"{RES}/gaia_with_pred.csv",dtype={"source_id":str})
catmap={}
for filt in ("F062","F106","F146","F158","F213"):
    if f"catflux_{filt}" in g:
        d=dict(zip(g.source_id,g[f"catflux_{filt}"])); catmap[filt]=d
R["catflux"]=[catmap.get(f,{}).get(s,np.nan) for s,f in zip(R.source_id,R.filt)]
R["Rcat"]=R.catflux/R.fluxpred
# law fit per filter on saturated B+M, not AP_LIM, not colextrap, tag rep
law={}
R["dm_resid"]=np.nan; R["law_sigma"]=np.nan
for filt in ("F062","F106","F146","F158","F213"):
    m=(R.filt==filt)&(R["sample"].isin(["B","M"]))&(R.tag=="rep")&(R.saturated)&(~R.AP_LIM)&(~R.colextrap)&np.isfinite(R.dm)
    sub=R[m]
    if len(sub)<8:
        law[filt]=dict(n=int(len(sub)),status="too_few"); print(filt,"law too few",len(sub),flush=True); continue
    x=sub.magpred.values; y=sub.dm.values; med=float(np.median(x))
    keep=np.ones(len(sub),bool); coef=None
    for it in range(3):
        A=np.c_[np.ones(keep.sum()),x[keep]-med]
        coef,*_=np.linalg.lstsq(A,y[keep],rcond=None)
        resid=y-(coef[0]+coef[1]*(x-med)); sig=robust_sigma(resid[keep])
        if it<2 and sig>0: keep=np.abs(resid)<3*sig
    resid=y-(coef[0]+coef[1]*(x-med)); sig=float(robust_sigma(resid[keep]))
    law[filt]=dict(n=int(len(sub)),n_fit=int(keep.sum()),p=float(coef[0]),q=float(coef[1]),med_magpred=med,
                   rms_fit=float(np.sqrt(np.mean(resid[keep]**2))),robust_sigma=sig,
                   med_Rrec=float(np.median(sub.R_rec.values)),med_R30=float(np.median(sub.R30.values)))
    idx=sub.index.values
    R.loc[idx,"dm_resid"]=resid; R.loc[idx,"law_sigma"]=sig
    # also compute resid for non-fit rows in same filter sample B/M rep (AP_LIM/extrap excluded from gates separately)
    m2=(R.filt==filt)&(R["sample"].isin(["B","M"]))&(R.tag=="rep")&np.isfinite(R.dm)&R.dm_resid.isna()
    if m2.sum():
        R.loc[m2,"dm_resid"]=R.loc[m2,"dm"].values-(coef[0]+coef[1]*(R.loc[m2,"magpred"].values-med))
        R.loc[m2,"law_sigma"]=sig
    print(filt,law[filt],flush=True)
json.dump(law,open(f"{RES}/law_fits.json","w"),indent=1)
R.to_csv(f"{RES}/l2_with_ratios.csv",index=False)
# binned medians per filter (saturated B+M rep, not AP_LIM)
bins=[]
for filt in ("F062","F106","F146","F158","F213"):
    sub=R[(R.filt==filt)&(R["sample"].isin(["B","M"]))&(R.tag=="rep")&(R.saturated)&(~R.AP_LIM)]
    if len(sub)==0: continue
    edges=np.quantile(sub.magpred.values,np.linspace(0,1,5)) if len(sub)>=8 else np.array([sub.magpred.min(),sub.magpred.max()])
    for i in range(len(edges)-1):
        s=sub[(sub.magpred>=edges[i])&(sub.magpred<=edges[i+1] if i==len(edges)-2 else sub.magpred<edges[i+1])]
        if len(s): bins.append(dict(filt=filt,bin_lo=float(edges[i]),bin_hi=float(edges[i+1]),n=int(len(s)),
                                    med_Rrec=float(np.median(s.R_rec)),med_dm=float(np.median(s.dm)),med_R30=float(np.median(s.R30))))
pd.DataFrame(bins).to_csv(f"{RES}/law_binned.csv",index=False)
# per-detector splits
det_rows=[]
for (filt,det),sub in R[(R["sample"].isin(["B","M"]))&(R.tag=="rep")].groupby(["filt","det"]):
    det_rows.append(dict(filt=filt,det=int(det),n=int(len(sub)),n_sat=int(sub.saturated.sum()),
                         med_Rrec=float(np.nanmedian(sub.R_rec)),med_dm_resid=float(np.nanmedian(sub.dm_resid)) if sub.dm_resid.notna().any() else np.nan,
                         robust_sigma_dmresid=float(robust_sigma(sub.dm_resid.values)) if sub.dm_resid.notna().sum()>=3 else np.nan))
pd.DataFrame(det_rows).to_csv(f"{RES}/per_detector.csv",index=False)
# controls validation
ctrl=[]
for filt,sub in R[R["sample"]=="C"].groupby("filt"):
    ctrl.append(dict(filt=filt,n=int(len(sub)),med_R30=float(np.nanmedian(sub.R30)),med_Rrec=float(np.nanmedian(sub.R_rec)),
                     robust_sigma_R30=float(robust_sigma(sub.R30.values)),n_sat=int(sub.saturated.sum())))
pd.DataFrame(ctrl).to_csv(f"{RES}/controls_validation.csv",index=False)
# repeatability F158 B
rep=R[(R["sample"]=="B")&(R.filt=="F158")]
piv=rep.pivot_table(index="source_id",columns="tag",values="dm",aggfunc="first")
rep_diff=(piv.get("rep",np.nan)-piv.get("rep158",np.nan)).dropna() if "rep158" in piv else pd.Series(dtype=float)
repinfo=dict(n_pairs=int(len(rep_diff)),median_abs_diff=float(np.median(np.abs(rep_diff))) if len(rep_diff) else None,
             robust_sigma=float(robust_sigma(rep_diff.values)) if len(rep_diff)>=3 else None)
json.dump(repinfo,open(f"{RES}/repeatability.json","w"),indent=1)
print("repeat",repinfo,flush=True)
print("controls",ctrl,flush=True)
print("08 DONE",round(time.time()-t0,1),flush=True)
