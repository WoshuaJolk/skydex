import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import json, numpy as np, pandas as pd
from scipy.spatial import cKDTree
ROOT="the project root"; W=ROOT+"/work/muse_keppersistence/"
rng=np.random.default_rng(20261213)
M=pd.read_csv(W+"measurements.csv",dtype={"prog":str})
T=pd.read_csv(W+"targets.csv",dtype={"prog":str}); T["target_row"]=np.arange(len(T))
D=M.merge(T,on=["target_row","prog","filt","det"],suffixes=("","_t"),how="left")
assert D.kron.notna().all(), "merge failed"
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
L1=M[M.lag==1]
c=L1[L1["shift"]=="centre"].set_index("target_row")
a=L1[L1["shift"]=="shiftA"].set_index("target_row"); b=L1[L1["shift"]=="shiftB"].set_index("target_row")
J=pd.DataFrame(dict(centre=c.flux02,centre_err=c.err02.values,shiftA=a.flux02.reindex(c.index),shiftB=b.flux02.reindex(c.index),cx=c.x,cy=c.y,ax=a.x.reindex(c.index),ay=a.y.reindex(c.index),bx=b.x.reindex(c.index),by=b.y.reindex(c.index),ndq=c.ndq.values,edge=c.edge.values))
J["shiftmean"]=(J.shiftA+J.shiftB)/2; J["diff"]=J.centre-J.shiftmean
J=J.join(T.set_index("target_row")[["sample","prog","quad_id","filt","det","sat","ab","ab_bin","kron","contam1","succ1_exp","dt1_min"]])
def mindists(sub):
    out_c=np.full(len(sub),np.nan); out_a=np.full(len(sub),np.nan); out_b=np.full(len(sub),np.nan)
    for (prog,exp,filt),idx in sub.groupby(["prog","succ1_exp","filt"]).groups.items():
        detvals=sub.loc[idx,"det"]
        for det,gidx in detvals.groupby(detvals).groups.items():
            f=f"{W}catxy/{prog}_{exp}_{filt}_wfi{int(det):02d}.npy"
            if not os.path.exists(f): continue
            tr=cKDTree(np.load(f)); g=sub.loc[gidx]; pos=sub.index.get_indexer(gidx)
            out_c[pos]=tr.query(np.c_[g.cx,g.cy])[0]; out_a[pos]=tr.query(np.c_[g.ax,g.ay])[0]; out_b[pos]=tr.query(np.c_[g.bx,g.by])[0]
    return out_c,out_a,out_b
dc,da,db=mindists(J); J["dc"]=dc; J["da"]=da; J["db"]=db
J["symclean"]=(J.dc>3)&(J.da>3)&(J.db>3)
J.to_csv(W+"lag1_paired.csv",index=False)
def boot(vals_c,vals_s,nrep=400):
    n=len(vals_c)
    if n<10: return np.nan
    stats=[]
    for _ in range(nrep):
        ii=rng.integers(0,n,n); stats.append(np.median(vals_c[ii])-np.median(vals_s[ii]))
    return float(np.std(stats))
def bracket(g):
    g=g[(g.ndq==0)&(g.edge==0)&np.isfinite(g.centre)&np.isfinite(g.shiftmean)&(~g.contam1.astype(bool))]
    if len(g)==0: return dict(n=0,centre_med=np.nan,shift_med=np.nan,diff_of_medians=np.nan,se_dom=np.nan,paired_diff_med=np.nan)
    return dict(n=int(len(g)),centre_med=float(g.centre.median()),shift_med=float(g.shiftmean.median()),diff_of_medians=float(g.centre.median()-g.shiftmean.median()),se_dom=boot(g.centre.to_numpy(),g.shiftmean.to_numpy()),paired_diff_med=float(g["diff"].median()))
lines=[]; S={}
def emit(s=""): lines.append(s); print(s)
emit("# Kepler tile 1087 persistence tables 2026-12-13 (frozen clipped-mean sky; bracket estimators)")
emit(f"targets {len(T)} measurements {len(M)} quads {T.quad_id.nunique()}")
emit("### bracket_lag1_by_sat_ABbin_clean")
bracket_rows={}
for sat in (True,False):
    for binn in ["<15","15-16","16-17","17-18","18-19","19-20","20-21"]:
        g=J[(J.sat==sat)&(J.ab_bin==binn)]; r=bracket(g); gs=g[g.symclean]; rs=bracket(gs)
        det=bool(r.get("diff_of_medians",-1)>0 and r.get("paired_diff_med",-1)>0 and r.get("diff_of_medians",0)>2*(r.get("se_dom") or np.inf) and rs.get("diff_of_medians",-1)>0)
        r["sym_n"]=rs.get("n",0); r["sym_diff_of_medians"]=rs.get("diff_of_medians",np.nan); r["detection"]=det
        r["kron_med"]=float(g.kron.median()) if len(g) else np.nan
        r["dom_frac"]=float(r["diff_of_medians"]/r["kron_med"]) if r["kron_med"] else np.nan
        bracket_rows[f"{sat}|{binn}"]=r
        if r["n"]: emit(f"sat={sat} {binn} n={r['n']} centre={r['centre_med']:.1f} shift={r['shift_med']:.1f} DOM={r['diff_of_medians']:.1f}+/-{r['se_dom']:.1f} paired_med={r['paired_diff_med']:.1f} symDOM={rs.get('diff_of_medians',np.nan):.1f}(n={rs.get('n',0)}) kron_med={r['kron_med']:.0f} DOMfrac={r['dom_frac']:.2e} DETECTION={det}")
        else: emit(f"sat={sat} {binn} n=0")
S["bracket"]=bracket_rows
det_groups=[k for k,v in bracket_rows.items() if v.get("detection")]
emit(f"detected groups: {det_groups}")
for lab,sel in [("satABlt19",J.sat&(J.ab<19)),("satAB16_19",J.sat&(J.ab>=16)&(J.ab<19)),("satABlt15",J.sat&(J.ab<15))]:
    r=bracket(J[sel]); rs=bracket(J[sel&J.symclean])
    det=bool(r.get("diff_of_medians",-1)>0 and r.get("paired_diff_med",-1)>0 and r.get("diff_of_medians",0)>2*(r.get("se_dom") or np.inf) and rs.get("diff_of_medians",-1)>0)
    r["sym_n"]=rs.get("n",0); r["sym_diff_of_medians"]=rs.get("diff_of_medians",np.nan); r["detection"]=det
    S[lab]=r; emit(f"pooled {lab}: {r}")
emit("### decay_centreDOM_by_lag")
decay={}
for lab,selT in [("satABlt19",T.sat&(T.ab<19)),("satAB16_19",T.sat&(T.ab>=16)&(T.ab<19)),("satABlt15",T.sat&(T.ab<15))]:
    gidx=T[selT].index
    shiftmed=float(J.loc[gidx,"shiftmean"].median()) if len(gidx) else np.nan
    row={}
    for lag in (1,2,3):
        d=D[(D["shift"]=="centre")&(D.lag==lag)&(D.target_row.isin(gidx))&(D.ndq==0)]
        cc={1:"contam1",2:"contam_mid1",3:"contam_mid2"}[lag]; d=d[~d[cc].astype(bool)]
        med=float(d.flux02.median()) if len(d) else np.nan
        row[f"lag{lag}_centre_med"]=med; row[f"lag{lag}_DOM"]=med-shiftmed; row[f"lag{lag}_n"]=int(len(d))
    if row.get("lag1_DOM"):
        row["ratio2_DOM"]=row["lag2_DOM"]/row["lag1_DOM"]; row["ratio3_DOM"]=row["lag3_DOM"]/row["lag1_DOM"]
    piv={}
    for lag in (1,2,3):
        d=D[(D["shift"]=="centre")&(D.lag==lag)&(D.target_row.isin(gidx))]
        d=d[clean(d,lag)]; piv[lag]=d.set_index("target_row").flux_corr
    both=pd.concat([piv[1],piv[2]],axis=1,join="inner").dropna(); both.columns=["f1","f2"]
    g30=both[both.f1>30]
    row["paired2_all"]=float(np.median(both.f2/both.f1)) if len(both) else np.nan
    row["paired2_f1gt30"]=float(np.median(g30.f2/g30.f1)) if len(g30) else np.nan
    row["n_paired2"]=int(len(both)); row["n_paired2_f1gt30"]=int(len(g30))
    decay[lab]=row; emit(f"decay {lab}: {row}")
S["decay"]=decay
emit("### dt_split_lag1_satABlt19")
for lab,sel in [("dt1_lt5",J.dt1_min<5),("dt1_ge5",J.dt1_min>=5)]:
    r=bracket(J[J.sat&(J.ab<19)&sel]); S[lab]=r; emit(f"{lab}: {r}")
emit("### per_detector_lag1")
for lab,selbase in [("sat16_19",J.sat&(J.ab>=16)&(J.ab<19)),("satlt19",J.sat&(J.ab<19))]:
    rowsd={}; emit(f"-- {lab}")
    for det in range(1,19):
        r=bracket(J[selbase&(J.det==det)]); rowsd[str(det)]=r
        if r["n"]: emit(f"wfi{det:02d} n={r['n']} DOM={r['diff_of_medians']:.1f}+/-{r['se_dom']:.1f} paired={r['paired_diff_med']:.1f} centre={r['centre_med']:.1f}")
        else: emit(f"wfi{det:02d} n=0")
    S[f"per_detector_{lab}"]=rowsd
emit("### shifted_controls_lag1_raw")
for shname in ("shiftA","shiftB"):
    d=D[(D["shift"]==shname)&(D.lag==1)&(D.ndq==0)]; f=meddesc(d.flux02); S[f"shift_{shname}"]=f; emit(f"{shname} n={f['n']} median={f['med']:.2f} p16={f['p16']:.2f} p84={f['p84']:.2f}")
emit("### positive_control")
d1=D[(D["shift"]=="centre")&(D.lag==1)].copy()
pos=d1[(d1.succ1_dist<1.5)&(d1.succ1_aper04>5*d1.succ1_aper04_err)&(d1.succ1_aper04<0.005*d1.kron)&(~d1.contam1.astype(bool))&(d1.ndq==0)&np.isfinite(d1.flux_corr)]
rec=(pos.flux_corr>3*pos.err_corr); ratio=pos.flux_corr/pos.succ1_aper02
PC=dict(n=int(len(pos)),n_rec=int(rec.sum()),frac=float(rec.mean()) if len(pos) else np.nan,med_ratio=float(np.nanmedian(ratio)) if len(pos) else np.nan)
S["poscontrol"]=PC; emit(f"catalogue candidates n={PC['n']} recovered>3sigma(corr) {PC['n_rec']} frac={PC['frac']} median corr/succ_aper02={PC['med_ratio']}")
emit("### raw_centre_medians_lag1")
for sat in (True,False):
    for b in ["<15","15-16","16-17","17-18","18-19","19-20","20-21"]:
        d=D[(D["shift"]=="centre")&(D.lag==1)&(D.sat==sat)&(D.ab_bin==b)]; d=d[clean(d,1)]; f=meddesc(d.flux02); emit(f"sat={sat} {b} n={f['n']} raw_median={f['med']:.2f}")
pf=W+"planted_proof.csv"
if os.path.exists(pf):
    P=pd.read_csv(pf); rr=P.measured_nJy/P.expected_nJy
    S["planted"]=dict(n=int(len(P)),med_ratio=float(np.median(rr)),p16=float(np.percentile(rr,16)),p84=float(np.percentile(rr,84)))
    emit(f"planted n={len(P)} median recovered/expected={S['planted']['med_ratio']:.3f} p16={S['planted']['p16']:.3f} p84={S['planted']['p84']:.3f}")
else:
    S["planted"]=dict(n=0,med_ratio=np.nan,p16=np.nan,p84=np.nan); emit("planted missing")
out=[]
for (sat,b),g in d1.groupby([d1.sat,d1.ab_bin]):
    gc=g[clean(g,1)]
    if len(gc)<50: continue
    medR=np.median(gc.R)
    sel=gc[(gc.flux_corr>5*gc.err_corr)&(gc.R>8*medR)]
    for r in sel.itertuples():
        out.append(dict(target_row=int(r.target_row),quad_id=r.quad_id,prog=r.prog,filt=r.filt,det=r.det,x=r.x,y=r.y,kron=r.kron,ab=r.ab,sat=bool(r.sat),flux02=r.flux_corr,err02=r.err_corr,R=r.R,group_median_R=float(medR),ratio_to_median=float(r.R/medR) if medR else np.nan,succ1_ra=r.succ1_ra,succ1_dec=r.succ1_dec,succ1_dist=r.succ1_dist,succ1_aper04=r.succ1_aper04))
O=pd.DataFrame(out); O.to_csv(W+"outliers_prelim.csv",index=False)
S["n_outliers_prelim"]=int(len(O)); emit(f"outliers prelim {len(O)}")
if len(O):
    JJ=J.reset_index().rename(columns={"index":"target_row"})
    m=O.merge(JJ[["target_row","dc","da","db","symclean"]],on="target_row",how="left")
    keep=m[m.symclean==True]; keep.to_csv(W+"outliers_amended.csv",index=False)
else:
    keep=O; O.to_csv(W+"outliers_amended.csv",index=False)
S["n_outliers_amended"]=int(len(keep)); emit(f"outliers amended (symclean) {len(keep)}")
if len(keep): emit(keep.to_string(index=False))
quads=pd.read_csv(W+"quads.csv",dtype={"prog":str})
S["counts"]=dict(n_targets=int(len(T)),n_measurements=int(len(M)),n_quads=int(T.quad_id.nunique()),n_lag1_clean=int(clean(d1,1).sum()))
S["quads"]=quads.to_dict("records")
emit(f"counts {S['counts']}")
open(W+"tables.txt","w").write("\n".join(lines)+"\n")
open(W+"bracket_tables.txt","w").write("\n".join(lines)+"\n")
json.dump(S,open(W+"summary_bracket.json","w"),indent=1,default=float)
json.dump(S,open(W+"summary.json","w"),indent=1,default=float)
print("WROTE tables")
