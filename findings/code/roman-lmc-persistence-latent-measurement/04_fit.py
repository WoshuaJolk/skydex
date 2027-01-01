import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import json, numpy as np, pandas as pd
ROOT="the project root"; W=ROOT+"/work/muse_lmcpersistence/"
T=pd.read_csv(W+"targets.csv",dtype={"prog":str}); T["target_row"]=np.arange(len(T))
M=pd.read_csv(W+"measurements.csv",dtype={"prog":str,"succ_exp":str})
D=M.merge(T,on=["target_row","prog","filt","det"],suffixes=("","_t"),how="left")
assert D.kron.notna().all(), "merge failed"
# Amendment A1: per-target paired crowding-bias proxy from lag-1 shifted controls
sh=D[(D.lag==1)&(D["shift"]!="centre")].groupby("target_row").agg(shiftmean=("flux02","mean"),shifterr=("err02",lambda s: float(np.sqrt(np.sum(np.asarray(s,float)**2))/2.0)))
D=D.join(sh,on="target_row")
D["flux_corr"]=D.flux02-D.shiftmean
D["err_corr"]=np.sqrt(D.err02**2+D.shifterr**2)
D["R"]=D.flux_corr/D.kron
D["R_raw"]=D.flux02/D.kron
def clean(d,lag):
    base=(d.ndq==0)&(d.edge==0)&np.isfinite(d.flux02)&np.isfinite(d.err02)&np.isfinite(d.shiftmean)
    if lag==1: return base&(~d.contam1.astype(bool))
    if lag==2: return base&(~d.contam_mid1.astype(bool))
    return base&(~d.contam_mid2.astype(bool))
def meddesc(x):
    x=np.asarray(x,float); x=x[np.isfinite(x)]
    if len(x)==0: return dict(n=0,med=np.nan,p16=np.nan,p84=np.nan)
    return dict(n=int(len(x)),med=float(np.median(x)),p16=float(np.percentile(x,16)),p84=float(np.percentile(x,84)))
A=D[(D["sample"]=="A")]
lines=[]; S={}
def emit(s=""): lines.append(s); print(s)
emit(f"# LMC persistence measurement tables (programs 1006 Sample A, 1018 Samples B1/B2) 2026-12-13, Amendment A1 estimator")
emit(f"targets total {len(T)} (A {(T['sample']=='A').sum()}, B1 {(T['sample']=='B1').sum()}, B2 {(T['sample']=='B2').sum()}); measurements {len(M)}")
emit("Headline fluxes are bias-corrected paired differences F_corr = F_centre(lag) - mean(shiftA,shiftB at lag 1) (Amendment A1). Raw centre medians are in T1raw.")
emit("\n### T1_lag1_by_sat_ABbin_SampleA_clean_corrected")
emit("sample sat ab_bin n_clean median_fluxcorr_nJy p16 p84 median_Rcorr p16_Rcorr p84_Rcorr")
t1={}
for sat in (True,False):
    for b in ["<15","15-16","16-17","17-18","18-19","19-20","20-21"]:
        d=A[(A["shift"]=="centre")&(A.lag==1)&(A.sat==sat)&(A.ab_bin==b)]
        d=d[clean(d,1)]
        f=meddesc(d.flux_corr); r=meddesc(d.R)
        t1[f"{sat}|{b}"]=dict(n=f["n"],flux=f["med"],flux_p16=f["p16"],flux_p84=f["p84"],R=r["med"],R_p16=r["p16"],R_p84=r["p84"])
        emit(f"A {sat} {b} {f['n']} {f['med']:.2f} {f['p16']:.2f} {f['p84']:.2f} {r['med']:.3e} {r['p16']:.3e} {r['p84']:.3e}")
S["T1"]=t1
emit("\n### T1raw_lag1_centre_raw_median_SampleA_clean")
for sat in (True,False):
    for b in ["<15","15-16","16-17","17-18","18-19","19-20","20-21"]:
        d=A[(A["shift"]=="centre")&(A.lag==1)&(A.sat==sat)&(A.ab_bin==b)]
        d=d[clean(d,1)]; f=meddesc(d.flux02)
        emit(f"A {sat} {b} n={f['n']} raw_median={f['med']:.2f}")
emit("\n### T2_decay_saturated_AB16-19_SampleA_corrected")
piv={}
for lag in (1,2,3):
    d=A[(A["shift"]=="centre")&(A.lag==lag)&(A.sat&(A.ab>=16)&(A.ab<19))]
    d=d[clean(d,lag)]; f=meddesc(d.flux_corr)
    piv[lag]=d.set_index("target_row").flux_corr
    emit(f"lag{lag} n={f['n']} median_fluxcorr={f['med']:.2f} p16={f['p16']:.2f} p84={f['p84']:.2f}")
f1,f2,f3=piv[1],piv[2],piv[3]
both=pd.concat([f1,f2],axis=1,join="inner").dropna(); both.columns=["f1","f2"]
both3=pd.concat([f1,f2,f3],axis=1,join="inner").dropna(); both3.columns=["f1","f2","f3"]
g=both[both.f1>30]
def safe_med(x): return float(np.median(x)) if len(x) else np.nan
S["decay"]=dict(lag1_med=float(f1.median()),lag2_med=float(f2.median()),lag3_med=float(f3.median()),
    ratio2_med=float(f2.median()/f1.median()) if f1.median()!=0 else np.nan,ratio3_med=float(f3.median()/f1.median()) if f1.median()!=0 else np.nan,
    paired2_all=safe_med(both.f2/both.f1), n_paired2=int(len(both)),
    paired2_f1gt30=safe_med(g.f2/g.f1), n_paired2_f1gt30=int(len(g)),
    paired3_all=safe_med(both3.f3/both3.f1), n_paired3=int(len(both3)))
emit(f"paired lag2/lag1 median (all) {S['decay']['paired2_all']:.4f} n={len(both)}; (F1corr>30nJy) {S['decay']['paired2_f1gt30']:.4f} n={len(g)}; lag3/lag1 paired {S['decay']['paired3_all']:.4f} n={len(both3)}")
emit(f"ratio of medians lag2/lag1 {S['decay']['ratio2_med']:.4f} lag3/lag1 {S['decay']['ratio3_med']:.4f}")
emit("\n### T3_per_detector_lag1_saturated_AB16-19_SampleA_clean_corrected")
t3={}
for det in range(1,19):
    d=A[(A["shift"]=="centre")&(A.lag==1)&(A.sat&(A.ab>=16)&(A.ab<19))&(A.det==det)]
    d=d[clean(d,1)]; r=meddesc(d.R); f=meddesc(d.flux_corr)
    t3[str(det)]=dict(n=r["n"],R=r["med"],R_p16=r["p16"],R_p84=r["p84"],flux=f["med"])
    emit(f"wfi{det:02d} n={r['n']} median_Rcorr={r['med']:.3e} p16={r['p16']:.3e} p84={r['p84']:.3e} median_fluxcorr={f['med']:.2f}")
S["per_detector"]=t3
emit("\n### T4_per_filter_lag1_saturated_AB16-19_SampleA_clean_corrected")
t4={}
for filt in ["f213","f062","f106","f129","f158","f184","f146","f087"]:
    d=A[(A["shift"]=="centre")&(A.lag==1)&(A.sat&(A.ab>=16)&(A.ab<19))&(A.filt==filt)]
    d=d[clean(d,1)]; r=meddesc(d.R); f=meddesc(d.flux_corr)
    t4[filt]=dict(n=r["n"],R=r["med"],flux=f["med"],R_p16=r["p16"],R_p84=r["p84"])
    emit(f"{filt} n={r['n']} median_fluxcorr={f['med']:.2f} median_Rcorr={r['med']:.3e}")
S["per_filter"]=t4
emit("\n### T5_shifted_controls_lag1_raw_SampleA_ndq0")
t5={}
for shname in ("shiftA","shiftB"):
    d=A[(A["shift"]==shname)&(A.lag==1)]; d=d[d.ndq==0]
    f=meddesc(d.flux02); t5[shname]=f
    emit(f"{shname} n={f['n']} median_rawflux={f['med']:.2f} p16={f['p16']:.2f} p84={f['p84']:.2f}")
S["shifts"]=t5
emit("\n### T6_B1_B2_lag1_corrected")
t6={}
for samp in ("B1","B2"):
    d=D[(D["sample"]==samp)&(D["shift"]=="centre")&(D.lag==1)]; d=d[clean(d,1)]
    f=meddesc(d.flux_corr); r=meddesc(d.R); fr=meddesc(d.flux02)
    sat=d[d.sat&(d.ab<19)]; fs=meddesc(sat.flux_corr); rs=meddesc(sat.R)
    t6[samp]=dict(n=f["n"],flux=f["med"],flux_raw=fr["med"],R=r["med"],n_sat19=fs["n"],flux_sat19=fs["med"],R_sat19=rs["med"])
    emit(f"{samp} all-clean n={f['n']} median_fluxcorr={f['med']:.2f} raw={fr['med']:.2f}; saturated AB<19 n={fs['n']} median_fluxcorr={fs['med']:.2f} median_Rcorr={rs['med']:.3e}")
    for b in ["<15","15-16","16-17","17-18","18-19"]:
        db=d[d.sat&(d.ab_bin==b)]; fb=meddesc(db.flux_corr)
        emit(f"  {samp} sat {b} n={fb['n']} median_fluxcorr={fb['med']:.2f}")
S["B"]=t6
emit("\n### T7_positive_control_catalogue_detected_SampleA_and_B1")
def poscontrol(samp):
    d1=D[(D["sample"]==samp)&(D["shift"]=="centre")&(D.lag==1)].copy()
    pos=d1[(d1.succ1_dist<1.5)&(d1.succ1_aper04>5*d1.succ1_aper04_err)&(d1.succ1_aper04<0.005*d1.kron)&(~d1.contam1.astype(bool))&(d1.ndq==0)&np.isfinite(d1.flux_corr)]
    rec=(pos.flux_corr>3*pos.err_corr)
    ratio=pos.flux_corr/pos.succ1_aper02
    return dict(n=int(len(pos)),n_rec=int(rec.sum()),frac=float(rec.mean()) if len(pos) else np.nan,med_ratio=float(np.nanmedian(ratio)) if len(pos) else np.nan)
PC=poscontrol("A"); PCB=poscontrol("B1")
S["poscontrol"]=PC; S["poscontrol_B1"]=PCB
emit(f"A catalogue candidates n={PC['n']} recovered>3sigma(corr) {PC['n_rec']} frac={PC['frac']:.3f} median corr/succ_aper02={PC['med_ratio']:.3f}")
emit(f"B1 catalogue candidates n={PCB['n']} recovered>3sigma(corr) {PCB['n_rec']} frac={PCB['frac']:.3f} median corr/succ_aper02={PCB['med_ratio']:.3f}")
emit("\n### T8_planted_proof")
pf=W+"planted_proof.csv"
if os.path.exists(pf):
    P=pd.read_csv(pf); rr=P.measured_nJy/P.expected_nJy
    S["planted"]=dict(n=int(len(P)),med_ratio=float(np.median(rr)),p16=float(np.percentile(rr,16)),p84=float(np.percentile(rr,84)))
    emit(f"planted n={len(P)} median recovered/expected={S['planted']['med_ratio']:.3f} p16={S['planted']['p16']:.3f} p84={S['planted']['p84']:.3f}")
else:
    S["planted"]=dict(n=0); emit("planted proof missing")
emit("\n### T9_outlier_prelim_SampleA_lag1_frozen_gates_part1_corrected")
d1=A[(A["shift"]=="centre")&(A.lag==1)].copy()
out=[]
for (sat,b),g in d1.groupby([d1.sat,d1.ab_bin]):
    gc=g[clean(g,1)]
    if len(gc)<50: continue
    medR=np.median(gc.R)
    sel=gc[(gc.flux_corr>5*gc.err_corr)&(gc.R>8*medR)]
    for r in sel.itertuples():
        out.append(dict(target_row=int(r.target_row),quad_id=r.quad_id,prog=r.prog,filt=r.filt,det=r.det,x=r.x,y=r.y,kron=r.kron,ab=r.ab,sat=bool(r.sat),flux02=r.flux_corr,err02=r.err_corr,R=r.R,group_median_R=float(medR),ratio_to_median=float(r.R/medR),succ1_ra=r.succ1_ra,succ1_dec=r.succ1_dec,succ1_dist=r.succ1_dist,succ1_aper04=r.succ1_aper04))
O=pd.DataFrame(out); O.to_csv(W+"outliers_prelim.csv",index=False)
S["n_outliers_prelim"]=int(len(O))
emit(f"outliers passing part-1 gates (corrected flux): {len(O)}")
if len(O): emit(O.to_string(index=False))
emit("\n### T10_drift1018_dateA_catalogue")
try:
    DR=pd.read_csv(W+"drift1018.csv"); S["drift"]=DR.to_dict("records")
    for r in DR.itertuples(): emit(f"wfi{int(r.det):02d} lag_exp={int(r.lag_exp)} lag_min={r.lag_min:.0f} nmatch={int(r.nmatch)} med_absdisp_pix={r.med_absdisp:.2f} p84={r.p84_absdisp:.2f} med_dx={r.med_dx:.2f} med_dy={r.med_dy:.2f}")
except Exception as e:
    emit(f"drift missing {e}")
dclean=A[(A["shift"]=="centre")&(A.lag==1)]
S["counts"]=dict(n_targets=int(len(T)),n_A=int((T["sample"]=="A").sum()),n_B1=int((T["sample"]=="B1").sum()),n_B2=int((T["sample"]=="B2").sum()),n_measurements=int(len(M)),
                 n_A_lag1_clean=int(clean(dclean,1).sum()))
quads=pd.read_csv(W+"quads.csv",dtype={"prog":str}); S["quads"]=quads.to_dict("records")
emit(f"\ncounts {S['counts']}")
open(W+"tables.txt","w").write("\n".join(lines)+"\n")
json.dump(S,open(W+"summary.json","w"),indent=1,default=float)
print("WROTE tables.txt summary.json")
