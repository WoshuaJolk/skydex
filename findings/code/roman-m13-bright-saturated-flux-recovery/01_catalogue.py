import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import numpy as np, pandas as pd, json
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
RES=os.path.join(ROOT,"work/muse_m13brightflux/results")
os.makedirs(RES,exist_ok=True)
log=[]
def p(s=""):
    print(s,flush=True); log.append(str(s))
def mad_sig(x):
    x=np.asarray(x,float); x=x[np.isfinite(x)]
    return float(1.4826*np.median(np.abs(x-np.median(x)))) if len(x) else np.nan
st=pd.read_parquet(os.path.join(ROOT,"work/m13/results/startable.parquet"))
s1=st[st.date==1].reset_index(drop=True)
dr=pd.read_parquet(os.path.join(ROOT,"work/muse_gaiadr4m13/results/roman_dr4_matched.parquet"))
dr=dr.sort_values("roman_idx").reset_index(drop=True)
assert len(dr)==len(s1), (len(dr),len(s1))
assert np.allclose(dr.ra.values,s1.ra.values,atol=1e-6) and np.allclose(dr.dec.values,s1.dec.values,atol=1e-6), "ra/dec alignment failed"
assert (dr.sid.values==s1.sid.values).all() and (dr.det.values==s1.det.values).all(), "sid/det alignment failed"
p("alignment OK: date1 rows %d, ra/dec/sid/det identical"%len(s1))
M=s1.copy()
for c in ["dr4_matched03","dr4_ambig","dr4_source_id","dr4_phot_g_mean_mag","dr4_bp_rp","dr4_pm_verdict","dr4_is_vari","dr4_period_d","dr4_period_table","dr4_class","dr4_ruwe","dr4_parallax","sep_known","sep_simbadfield","sep_dr3vari","dr4_sep"]:
    if c in dr.columns: M[c]=dr[c].values
M["G"]=pd.to_numeric(M.dr4_phot_g_mean_mag,errors="coerce")
M["bp_rp"]=pd.to_numeric(M.dr4_bp_rp,errors="coerce")
known_any=(M.k_Clement!="")|(M.k_VSX!="")|(M.k_GaiaDR3!="")|(M.k_SIMBAD!="")|(M.k_ATNF!="")
M["known_any"]=known_any.values
# control pool C frozen
Cmask=(M.dr4_matched03==True)&(M.dr4_ambig==False)&(M.G>17.0)&(M.G<=20.0)&np.isfinite(M.bp_rp)&(M.sat_frac==0)&(M.qual==True)&(M.nn>=1.0)&(M.r_arcmin>=8)&(M.mag>=18.0)&(M.mag<=21.0)&(~M.known_any)&(M.dr4_is_vari==False)&np.isfinite(M.m_f146)
for col in ["sep_known","sep_simbadfield"]:
    if col in M: Cmask &= ~(M[col].values<=2.0)
C=M[Cmask].copy()
p("control pool C n=%d"%len(C))
def fit_predict(train,ycol):
    X=np.c_[np.ones(len(train)),train.G.values,train.bp_rp.values]; y=train[ycol].values.astype(float)
    ok=np.isfinite(y)&np.isfinite(X).all(1); X,y=X[ok],y[ok]
    coef,*_=np.linalg.lstsq(X,y,rcond=None)
    resid=y-X@coef; s=mad_sig(resid); keep=np.abs(resid-np.median(resid))<=3*s
    coef2,*_=np.linalg.lstsq(X[keep],y[keep],rcond=None)
    resid2=y-X@coef2; s2=mad_sig(resid2[keep])
    return coef2, float(s2), int(keep.sum()), int((~keep).sum())
coef,sig_ctrl,nkeep,nclip=fit_predict(C,"m_f146")
p("fit m_f146: coef [1,G,bp_rp]=%s sigma_ctrl=%.4f mag kept=%d clipped=%d"%(np.round(coef,4),sig_ctrl,nkeep,nclip))
coefp,sigp,_,_=fit_predict(C,"mag")
p("fit mag (secondary): coef=%s sigma=%.4f"%(np.round(coefp,4),sigp))
def pred(df,cf):
    return cf[0]+cf[1]*df.G.values+cf[2]*df.bp_rp.values
M["m_pred"]=pred(M,coef); M["m_pred_psf"]=pred(M,coefp)
M["dm"]=M.m_f146-M.m_pred; M["dm_psf"]=M.mag-M.m_pred_psf
M["R_cat"]=10**(-0.4*M.dm); M["F_pred"]=10**((31.4-M.m_pred)/2.5)
gate_thr=max(0.30,5*sig_ctrl)
M["outlier"]=(np.abs(M.dm)>gate_thr)&(M.e_f146<0.05)
M["outlier_dir"]=np.where((M.dm>gate_thr)&(M.e_f146<0.05),"low_R",np.where((M.dm<-gate_thr)&(M.e_f146<0.05),"high_R",""))
p("gate thr=%.4f mag (max(0.30,5*sigma))"%gate_thr)
# bright parent P
Pmask=(M.dr4_matched03==True)&(M.dr4_ambig==False)&(M.G<=17.0)&np.isfinite(M.bp_rp)&np.isfinite(M.m_f146)&(M.med_psf>0)
P=M[Pmask].copy()
p("BRIGHT parent P n=%d  sat>0.5 n=%d  outlier n=%d (low %d high %d)"%(len(P),(P.sat_frac>0.5).sum(),P.outlier.sum(),(P.outlier_dir=="low_R").sum()&(P.outlier_dir=="low_R").sum() if False else (P.outlier_dir=="low_R").sum(),(P.outlier_dir=="high_R").sum()))
p("P known_any n=%d outlier among known=%d (%.3f)"%(P.known_any.sum(),(P.known_any&P.outlier).sum(),(P.outlier[P.known_any].mean() if P.known_any.sum() else np.nan)))
# strata
strata=[(0,2),(2,5),(5,8),(8,15),(15,30),(30,45)]
def stratum_table(df,label):
    rows=[]
    p("--- %s ---"%label)
    for lo,hi in strata:
        sub=df[(df.r_arcmin>=lo)&(df.r_arcmin<hi)]
        sat=sub[sub.sat_frac>0.5]; uns=sub[sub.sat_frac<=0.5]
        def med(x,c):
            return float(np.nanmedian(x[c])) if len(x) and np.isfinite(x[c]).any() else np.nan
        def msig(x,c):
            return mad_sig(x[c].values) if len(x) else np.nan
        r=dict(label=label,stratum="%s-%s"%(lo,hi),rlo=lo,rhi=hi,n=len(sub),n_sat=len(sat),n_unsat=len(uns),
               med_R=med(sub,"R_cat"),med_dm=med(sub,"dm"),mad_dm=msig(sub,"dm"),
               med_R_sat=med(sat,"R_cat"),med_dm_sat=med(sat,"dm"),med_R_unsat=med(uns,"R_cat"),med_dm_unsat=med(uns,"dm"),
               n_out=int(sub.outlier.sum()),n_low=int((sub.outlier_dir=="low_R").sum()),n_high=int((sub.outlier_dir=="high_R").sum()),
               frac_out=float(sub.outlier.mean()) if len(sub) else np.nan,
               med_nn=med(sub,"nn"),med_satfrac=med(sub,"sat_frac"))
        rows.append(r)
        p("r %s-%s n=%d sat=%d medR=%.3f meddm=%+.3f mad=%.3f medR_sat=%.3f medR_unsat=%.3f out=%d(low%d/high%d) frac=%.3f"%(lo,hi,r["n"],r["n_sat"],r["med_R"],r["med_dm"],r["mad_dm"],r["med_R_sat"],r["med_R_unsat"],r["n_out"],r["n_low"],r["n_high"],r["frac_out"]))
    return pd.DataFrame(rows)
def gbin_table(df):
    rows=[]; p("--- G bins (P) ---")
    for lo,hi in [(0,14),(14,15),(15,16),(16,17.0001)]:
        sub=df[(df.G>=lo)&(df.G<hi)]
        r=dict(Gbin="%s-%s"%(lo,hi),n=len(sub),med_R=float(np.nanmedian(sub.R_cat)) if len(sub) else np.nan,med_dm=float(np.nanmedian(sub.dm)) if len(sub) else np.nan,mad_dm=mad_sig(sub.dm.values),n_out=int(sub.outlier.sum()),frac_out=float(sub.outlier.mean()) if len(sub) else np.nan,med_satfrac=float(np.nanmedian(sub.sat_frac)) if len(sub) else np.nan)
        rows.append(r); p("G %s n=%d medR=%.3f meddm=%+.3f mad=%.3f out=%d frac=%.3f medsat=%.2f"%(r["Gbin"],r["n"],r["med_R"],r["med_dm"],r["mad_dm"],r["n_out"],r["frac_out"],r["med_satfrac"]))
    return pd.DataFrame(rows)
tab_all=stratum_table(P,"P_all")
tab_clean=stratum_table(P[P.nn>=1.5],"P_nn>=1.5")
tab_g=gbin_table(P)
# control false rate + C-like all radii secondary
M["C_like"]=Cmask.values
C=M[Cmask].copy()
p("control C (rederived post-fit) n=%d"%len(C))
p("control C outlier-gate false rate: n=%d out=%d frac=%.4f"%(len(C), int((np.abs(C.dm)>gate_thr).sum()), float((np.abs(C.dm)>gate_thr).mean())))
Clike=M[(M.dr4_matched03==True)&(M.dr4_ambig==False)&(M.G>17)&(M.G<=20)&np.isfinite(M.bp_rp)&(M.sat_frac==0)&(M.qual==True)&(M.nn>=1.0)&(M.dr4_is_vari==False)&np.isfinite(M.m_f146)&(~M.known_any)].copy()
Clike["outlier"]=(np.abs(Clike.dm)>gate_thr)&(Clike.e_f146<0.05)
p("C-like all-radii n=%d out=%d frac=%.4f"%(len(Clike),int(Clike.outlier.sum()),float(Clike.outlier.mean())))
tab_clike=stratum_table(Clike.assign(R_cat=Clike.R_cat),"C_like_allradii(secondary)")
# permutation control within strata on P
rng=np.random.default_rng(13); perm_counts=[]
Pidx=P.index.values
for it in range(20):
    dm_p=np.full(len(M),np.nan)
    for lo,hi in strata:
        ii=np.where(Pmask.values & (M.r_arcmin.values>=lo)&(M.r_arcmin.values<hi))[0]
        if len(ii)<2: continue
        perm=rng.permutation(ii)
        mp=coef[0]+coef[1]*M.G.values[perm]+coef[2]*M.bp_rp.values[perm]
        dm_p[ii]=M.m_f146.values[ii]-mp
    cnt=int((np.abs(dm_p[Pidx])>gate_thr).sum())
    perm_counts.append(cnt)
p("permutation (20x, within-stratum shuffle of G,bp_rp) outlier counts: %s  real=%d"%(perm_counts,int(P.outlier.sum())))
# injection on C
Cidx=C.index.values; inj_ok=0; inj_tot=0
sel=rng.choice(Cidx,size=200,replace=False)
for j,idx in enumerate(sel):
    shift=0.5 if j<100 else -0.5
    dm_inj=(M.m_f146.values[idx]+shift)-M.m_pred.values[idx]
    inj_tot+=1; inj_ok+= int(abs(dm_inj)>gate_thr and M.e_f146.values[idx]<0.05)
p("catalogue injection: %d/%d shifted controls flagged (expect ~200 if sigma small)"%(inj_ok,inj_tot))
# known variables in P
kv=P[P.known_any].sort_values("dm",key=lambda s: s.abs(),ascending=False)
p("known-var bright rows n=%d outlier=%d"%(len(kv),int(kv.outlier.sum())))
p(kv[["ra","dec","G","bp_rp","r_arcmin","nn","sat_frac","m_f146","m_pred","dm","R_cat","outlier","k_Clement","k_VSX","k_GaiaDR3","k_SIMBAD","det","sid"]].head(40).to_string())
# save
Pout=P.copy()
Pout.to_csv(RES+"/bright_parent.csv",index=False)
C.to_csv(RES+"/control_pool.csv",index=False)
tab_all.to_csv(RES+"/strata_P.csv",index=False); tab_clean.to_csv(RES+"/strata_P_nn15.csv",index=False); tab_g.to_csv(RES+"/gbins_P.csv",index=False); tab_clike.to_csv(RES+"/strata_Clike.csv",index=False)
kv.to_csv(RES+"/known_vars_bright.csv",index=False)
info=dict(coef_mf146=coef.tolist(),sigma_ctrl=sig_ctrl,coef_mag=coefp.tolist(),sigma_mag=sigp,gate_thr=gate_thr,n_C=len(C),n_P=len(P),n_P_outlier=int(P.outlier.sum()),perm_counts=perm_counts,inj_ok=inj_ok,inj_tot=inj_tot)
json.dump(info,open(RES+"/catalogue_info.json","w"),indent=1)
open(RES+"/catalogue_log.txt","w").write("\n".join(log)+"\n")
p("saved bright_parent.csv etc")
