import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import json, numpy as np, pandas as pd
ROOT="the project root"; W=ROOT+"/work/muse_m13persistence/"
T=pd.read_csv(W+"targets.csv",dtype={"prog":str}); T["target_row"]=np.arange(len(T))
M=pd.read_csv(W+"measurements.csv",dtype={"prog":str,"succ_exp":str})
D=M.merge(T,on=["target_row","prog","filt","det"],suffixes=("","_t"),how="left")
assert D.kron.notna().all(), "merge failed"
# Frozen paired flux per lag: centre minus mean of the two same-lag shifted controls.
sh=D[D["shift"]!="centre"].groupby(["target_row","lag"]).agg(shiftmean=("flux02","mean"),shifterr=("err02",lambda s: float(np.sqrt(np.sum(np.asarray(s,float)**2))/2.0)))
D=D.join(sh,on=["target_row","lag"])
D["flux_corr"]=D.flux02-D.shiftmean
D["err_corr"]=np.sqrt(D.err02**2+D.shifterr**2)
D["R"]=D.flux_corr/D.kron
D["R_raw"]=D.flux02/D.kron
def clean(d,lag):
    base=(d.ndq==0)&(d.edge==0)&np.isfinite(d.flux02)&np.isfinite(d.err02)&np.isfinite(d.shiftmean)
    if lag==1: return base&(~d.contam1.astype(bool))
    if lag==2: return base&(~d.contam_mid1.astype(bool))
    return base&(~(d.contam_mid1.astype(bool)|d.contam_mid2.astype(bool)))
def meddesc(x):
    x=np.asarray(x,float); x=x[np.isfinite(x)]
    if len(x)==0: return dict(n=0,med=np.nan,p16=np.nan,p84=np.nan)
    return dict(n=int(len(x)),med=float(np.median(x)),p16=float(np.percentile(x,16)),p84=float(np.percentile(x,84)))
A=D[D["sample"]=="A"]; C=D[D["sample"]=="C"]
lines=[]; S={}
def emit(s=""): lines.append(s); print(s)
emit("# M13 persistence measurement tables (program 1055 F146; Samples A/B/C) 2026-12-13, frozen rules")
emit(f"targets total {len(T)} (A {(T['sample']=='A').sum()}, C {(T['sample']=='C').sum()}); measurements {len(M)}")
emit("Paired flux per lag: Fcorr = F_centre(lag) - mean(shiftA,shiftB at same lag); raw centre medians in T1raw.")
BINS=["<15","15-16","16-17","17-18","18-19","19-20","20-21"]
emit("\n### T1_lag1_by_sat_ABbin_SampleA_clean_paired")
t1={}
for sat in (True,False):
    for b in BINS:
        d=A[(A["shift"]=="centre")&(A.lag==1)&(A.sat==sat)&(A.ab_bin==b)]; d=d[clean(d,1)]
        f=meddesc(d.flux_corr); r=meddesc(d.R)
        t1[f"{sat}|{b}"]=dict(n=f["n"],flux=f["med"],flux_p16=f["p16"],flux_p84=f["p84"],R=r["med"],R_p16=r["p16"],R_p84=r["p84"],centre_raw=float(d.flux02.median()) if len(d) else np.nan)
        emit(f"A sat={sat} {b} n={f['n']} median_Fcorr={f['med']:.2f} p16={f['p16']:.2f} p84={f['p84']:.2f} median_R={r['med']:.3e} raw_centre_med={t1[f'{sat}|{b}']['centre_raw']:.1f}")
S["T1"]=t1
emit("\n### T1b_lag1_by_block_sat_ABbin_SampleA_clean_paired")
t1b={}
for block in ("oct","nov"):
    for sat in (True,False):
        for b in BINS:
            d=A[(A["shift"]=="centre")&(A.lag==1)&(A.block==block)&(A.sat==sat)&(A.ab_bin==b)]; d=d[clean(d,1)]
            f=meddesc(d.flux_corr); r=meddesc(d.R)
            t1b[f"{block}|{sat}|{b}"]=dict(n=f["n"],flux=f["med"],R=r["med"])
            if f["n"]: emit(f"A {block} sat={sat} {b} n={f['n']} median_Fcorr={f['med']:.2f} median_R={r['med']:.3e}")
S["T1b"]=t1b
emit("\n### T2_decay_saturated_AB16-19_and_ABlt17_SampleA_clean_paired")
t2={}
for lab,maskfn in (("sat1619",lambda d: d.sat&(d.ab>=16)&(d.ab<19)),("satlt17",lambda d: d.sat&(d.ab<17)),("alllt17",lambda d: (d.ab<17))):
    piv={}
    row={}
    for lag in (1,2,3):
        d=A[(A["shift"]=="centre")&(A.lag==lag)&maskfn(A)]; d=d[clean(d,lag)]
        d=d[d[f"sep{lag}_arcsec"]>10]  # frozen per-lag separation gate (RULES.md)
        f=meddesc(d.flux_corr); piv[lag]=d.set_index("target_row").flux_corr
        row[f"lag{lag}_med"]=f["med"]; row[f"lag{lag}_n"]=f["n"]
        emit(f"{lab} lag{lag} n={f['n']} median_Fcorr={f['med']:.2f} p16={f['p16']:.2f} p84={f['p84']:.2f}")
    f1,f2,f3=piv[1],piv[2],piv[3]
    both=pd.concat([f1,f2],axis=1,join="inner").dropna(); both.columns=["f1","f2"]
    both3=pd.concat([f1,f2,f3],axis=1,join="inner").dropna(); both3.columns=["f1","f2","f3"]
    g=both[both.f1>30]
    def safe_med(x): return float(np.median(x)) if len(x) else np.nan
    row.update(ratio2_med=float(f2.median()/f1.median()) if f1.median()!=0 else np.nan,
               ratio3_med=float(f3.median()/f1.median()) if f1.median()!=0 else np.nan,
               paired2_all=safe_med(both.f2/both.f1), n_paired2=int(len(both)),
               paired2_f1gt30=safe_med(g.f2/g.f1), n_paired2_f1gt30=int(len(g)),
               paired3_all=safe_med(both3.f3/both3.f1), n_paired3=int(len(both3)))
    t2[lab]=row
    emit(f"{lab} paired lag2/lag1 median (all) {row['paired2_all']:.4f} n={row['n_paired2']}; (F1corr>30nJy) {row['paired2_f1gt30']:.4f} n={row['n_paired2_f1gt30']}; lag3/lag1 paired {row['paired3_all']:.4f} n={row['n_paired3']}")
    emit(f"{lab} ratio of medians lag2/lag1 {row['ratio2_med']:.4f} lag3/lag1 {row['ratio3_med']:.4f}")
S["T2"]=t2
emit("\n### T3_per_detector_lag1_SampleA_clean_paired")
t3={}
for det in range(1,19):
    d=A[(A["shift"]=="centre")&(A.lag==1)&(A.sat)&(A.ab>=16)&(A.ab<19)&(A.det==det)]; d=d[clean(d,1)]
    f=meddesc(d.flux_corr); r=meddesc(d.R)
    d2=A[(A["shift"]=="centre")&(A.lag==1)&(A.ab<17)&(A.det==det)]; d2=d2[clean(d2,1)]
    f2=meddesc(d2.flux_corr)
    t3[str(det)]=dict(n_sat1619=f["n"],flux_sat1619=f["med"],R_sat1619=r["med"],n_alllt17=f2["n"],flux_alllt17=f2["med"])
    emit(f"wfi{det:02d} sat1619 n={f['n']} median_Fcorr={f['med']:.2f} median_R={r['med']:.3e}; alllt17 n={f2['n']} median_Fcorr={f2['med']:.2f}")
S["T3"]=t3
emit("\n### T4_shifted_controls_raw_by_lag_SampleA_ndq0")
t4={}
for lag in (1,2,3):
    for shname in ("shiftA","shiftB"):
        d=A[(A["shift"]==shname)&(A.lag==lag)]; d=d[d.ndq==0]
        f=meddesc(d.flux02); t4[f"lag{lag}|{shname}"]=f
        emit(f"lag{lag} {shname} n={f['n']} median_raw={f['med']:.2f} p16={f['p16']:.2f} p84={f['p84']:.2f}")
S["T4"]=t4
emit("\n### T5_positive_control_catalogue_detected_SampleA_lag1")
d1=D[(D["sample"]=="A")&(D["shift"]=="centre")&(D.lag==1)].copy()
pos=d1[(d1.succ1_dist<1.5)&(d1.succ1_aper04>5*d1.succ1_aper04_err)&(d1.succ1_aper04<0.005*d1.kron)&(~d1.contam1.astype(bool))&(d1.ndq==0)&np.isfinite(d1.flux_corr)]
rec=(pos.flux_corr>3*pos.err_corr); ratio=pos.flux_corr/pos.succ1_aper02
PC=dict(n=int(len(pos)),n_rec=int(rec.sum()),frac=float(rec.mean()) if len(pos) else np.nan,med_ratio=float(np.nanmedian(ratio)) if len(pos) else np.nan)
S["poscontrol"]=PC
emit(f"A catalogue candidates n={PC['n']} recovered>3sigma(paired) {PC['n_rec']} frac={PC['frac']:.3f} median Fcorr/succ_aper02={PC['med_ratio']:.3f}")
emit("\n### T6_planted_proof")
pf=W+"planted_proof.csv"
if os.path.exists(pf):
    P=pd.read_csv(pf); rr=P.measured_nJy/P.expected_nJy
    S["planted"]=dict(n=int(len(P)),med_ratio=float(np.median(rr)),p16=float(np.percentile(rr,16)),p84=float(np.percentile(rr,84)))
    emit(f"planted n={len(P)} median recovered/expected={S['planted']['med_ratio']:.3f} p16={S['planted']['p16']:.3f} p84={S['planted']['p84']:.3f}")
else:
    S["planted"]=dict(n=0); emit("planted proof missing")
emit("\n### T7_SampleC_stare_diagnostic_centre_on_star")
t7={}
for block in ("oct","nov"):
    for b in BINS:
        d=C[(C["shift"]=="centre")&(C.lag==1)&(C.block==block)&(C.ab_bin==b)]; d=d[(d.ndq==0)&np.isfinite(d.flux02)]
        if len(d)<3: continue
        fc=meddesc(d.flux02); fr=meddesc(d.flux02/d.kron); fp=meddesc(d.flux_corr/d.kron); fs=meddesc(d.shiftmean)
        t7[f"{block}|{b}"]=dict(n=fc["n"],centre_med=fc["med"],centre_over_kron=fr["med"],paired_over_kron=fp["med"],shift_med=fs["med"])
        emit(f"C {block} {b} n={fc['n']} centre_med={fc['med']:.1f} shift_med={fs['med']:.1f} centre/kron={fr['med']:.4f} paired/kron={fp['med']:.4f}")
S["T7"]=t7
for block in ("oct","nov"):
    d=C[(C["shift"]=="centre")&(C.lag==1)&(C.block==block)]; d=d[(d.ndq==0)&np.isfinite(d.flux02)&(d.ab<19)]
    fc=meddesc(d.flux02); fs=meddesc(d.shiftmean); fr=meddesc(d.flux02/d.pred_aper02)
    t7[f"{block}|pooledABlt19"]=dict(n=fc["n"],centre_med=fc["med"],shift_med=fs["med"],centre_over_aper02=fr["med"])
    emit(f"C {block} pooledAB<19 n={fc['n']} centre_med={fc['med']:.1f} shift_med={fs['med']:.1f} centre/pred_aper02={fr['med']:.3f}")
S["T7"]=t7
emit("\n### T8_drift1055_catalogue")
try:
    DR=pd.read_csv(W+"drift1055.csv"); S["drift"]=DR.to_dict("records")
    for r in DR.itertuples(): emit(f"{r.block} wfi{int(r.det):02d} lag_exp={int(r.lag_exp)} lag_s={r.lag_s:.0f} nmatch={int(r.nmatch)} med_absdisp_pix={r.med_absdisp:.3f} p84={r.p84_absdisp:.3f} med_dx={r.med_dx:.3f} med_dy={r.med_dy:.3f}")
except Exception as e:
    emit(f"drift missing {e}")
emit("\n### T9_outlier_prelim_SampleA_lag1_frozen_gates_part1")
d1=A[(A["shift"]=="centre")&(A.lag==1)].copy()
out=[]
for (sat,b),g in d1.groupby([d1.sat,d1.ab_bin],observed=True):
    gc=g[clean(g,1)]
    if len(gc)<50: continue
    medR=np.median(gc.R)
    sel=gc[(gc.flux_corr>5*gc.err_corr)&(gc.R>8*medR)]
    for r in sel.itertuples():
        out.append(dict(target_row=int(r.target_row),pred_id=r.pred_id,block=r.block,prog=r.prog,filt=r.filt,det=r.det,x=r.x,y=r.y,kron=r.kron,ab=r.ab,sat=bool(r.sat),flux02=r.flux_corr,err02=r.err_corr,R=r.R,group_median_R=float(medR),ratio_to_median=float(r.R/medR),succ1_ra=r.succ1_ra,succ1_dec=r.succ1_dec,succ1_dist=r.succ1_dist,succ1_aper04=r.succ1_aper04))
O=pd.DataFrame(out); O.to_csv(W+"outliers_prelim.csv",index=False)
S["n_outliers_prelim"]=int(len(O))
emit(f"outliers passing part-1 gates: {len(O)}")
if len(O): emit(O.to_string(index=False))
dclean=A[(A["shift"]=="centre")&(A.lag==1)]
S["counts"]=dict(n_targets=int(len(T)),n_A=int((T["sample"]=="A").sum()),n_C=int((T["sample"]=="C").sum()),n_measurements=int(len(M)),
                 n_A_lag1_clean=int(clean(dclean,1).sum()))
pairs=pd.read_csv(W+"pairs.csv",dtype={"pred_exp":str}); S["pairs"]=pairs.to_dict("records")
emit(f"\ncounts {S['counts']}")
open(W+"tables.txt","w").write("\n".join(lines)+"\n")
json.dump(S,open(W+"summary.json","w"),indent=1,default=float)
print("WROTE tables.txt summary.json")
