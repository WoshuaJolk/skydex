import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import json, numpy as np, pandas as pd
from scipy.spatial import cKDTree
ROOT="the project root"; W=ROOT+"/work/muse_1061persistence/"
rng=np.random.default_rng(20261213)
M=pd.read_csv(W+"measurements.csv",dtype={"prog":str})
T=pd.read_csv(W+"targets.csv",dtype={"prog":str}); T["target_row"]=np.arange(len(T))
assert "pred_filt" in T.columns
Td=T.drop(columns=["filt"],errors="ignore")
D=M.merge(Td,on=["target_row","prog"],suffixes=("","_t"),how="left")
assert D.kron.notna().all(), "merge failed"
sh=D[(D.lag==1)&(D["shift"]!="centre")].groupby("target_row").agg(shiftmean=("flux02","mean"),shifterr=("err02",lambda s: float(np.sqrt(np.sum(np.asarray(s,float)**2))/2.0)))
D=D.join(sh,on="target_row")
D["flux_corr"]=D.flux02-D.shiftmean
D["err_corr"]=np.sqrt(D.err02**2+D.shifterr**2)
D["R"]=D.flux_corr/D.kron
D["R_raw"]=D.flux02/D.kron
def clean(d,lag):
    base=(d.ndq==0)&(d.edge==0)&np.isfinite(d.flux02)&np.isfinite(d.err02)&np.isfinite(d.shiftmean)&(d[f"shift{lag}_arcsec"]>60)
    cc={1:"contam1",2:"contam_mid1",3:"contam_mid2"}[lag]
    return base&(~d[cc].astype(bool))
def meddesc(x):
    x=np.asarray(x,float); x=x[np.isfinite(x)]
    if len(x)==0: return dict(n=0,med=np.nan,p16=np.nan,p84=np.nan)
    return dict(n=int(len(x)),med=float(np.median(x)),p16=float(np.percentile(x,16)),p84=float(np.percentile(x,84)))
L1=M[M.lag==1]
c=L1[L1["shift"]=="centre"].set_index("target_row")
a=L1[L1["shift"]=="shiftA"].set_index("target_row"); b=L1[L1["shift"]=="shiftB"].set_index("target_row")
J=pd.DataFrame(dict(centre=c.flux02,centre_err=c.err02.values,shiftA=a.flux02.reindex(c.index),shiftB=b.flux02.reindex(c.index),cx=c.x,cy=c.y,ax=a.x.reindex(c.index),ay=a.y.reindex(c.index),bx=b.x.reindex(c.index),by=b.y.reindex(c.index),ndq=c.ndq.values,edge=c.edge.values))
J["shiftmean"]=(J.shiftA+J.shiftB)/2; J["diff"]=J.centre-J.shiftmean
J=J.join(T.set_index("target_row")[["sample","prog","quad_id","pred_filt","succ1_filt","det","sat","ab","ab_bin","kron","contam1","succ1_exp","dt1_min","shift1_arcsec"]])
J["succ1_filt_low"]=J.succ1_filt.astype(str).str.lower()
def mindists(sub):
    out_c=np.full(len(sub),np.nan); out_a=np.full(len(sub),np.nan); out_b=np.full(len(sub),np.nan)
    for (prog,exp,filt),idx in sub.groupby(["prog","succ1_exp","succ1_filt_low"]).groups.items():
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
    g=g[(g.ndq==0)&(g.edge==0)&np.isfinite(g.centre)&np.isfinite(g.shiftmean)&(~g.contam1.astype(bool))&(g.shift1_arcsec>60)]
    if len(g)==0: return dict(n=0,centre_med=np.nan,shift_med=np.nan,diff_of_medians=np.nan,se_dom=np.nan,paired_diff_med=np.nan)
    return dict(n=int(len(g)),centre_med=float(g.centre.median()),shift_med=float(g.shiftmean.median()),diff_of_medians=float(g.centre.median()-g.shiftmean.median()),se_dom=boot(g.centre.to_numpy(),g.shiftmean.to_numpy()),paired_diff_med=float(g["diff"].median()))
def gate_det(r,rs):
    return bool((r.get("diff_of_medians") or -1)>0 and (r.get("paired_diff_med") or -1)>0 and (r.get("diff_of_medians") or 0)>2*(r.get("se_dom") or np.inf) and (rs.get("diff_of_medians") or -1)>0)
lines=[]; S={}
def emit(s=""): lines.append(s); print(s)
emit("# Program 1061 persistence tables 2026-12-13 (frozen clipped-mean sky; bracket estimators; separated successors only)")
emit(f"targets {len(T)} measurements {len(M)} quads {T.quad_id.nunique()} (A {(T["sample"]=="A").sum()} targets, B {(T["sample"]=="B").sum()} targets)")
emit("### bracket_lag1_by_sample_sat_ABbin_clean")
bracket_rows={}
for sample in ("A","B"):
    for sat in (True,False):
        for binn in ["<15","15-16","16-17","17-18","18-19","19-20","20-21"]:
            g=J[(J["sample"]==sample)&(J.sat==sat)&(J.ab_bin==binn)]; r=bracket(g); gs=g[g.symclean]; rs=bracket(gs)
            det=gate_det(r,rs)
            r["sym_n"]=rs.get("n",0); r["sym_diff_of_medians"]=rs.get("diff_of_medians",np.nan); r["detection"]=det
            r["kron_med"]=float(g.kron.median()) if len(g) else np.nan
            r["dom_frac"]=float(r["diff_of_medians"]/r["kron_med"]) if r["kron_med"] else np.nan
            r["paired_frac"]=float(r["paired_diff_med"]/r["kron_med"]) if r["kron_med"] else np.nan
            bracket_rows[f"{sample}|{sat}|{binn}"]=r
            if r["n"]: emit(f"sample={sample} sat={sat} {binn} n={r["n"]} centre={r["centre_med"]:.1f} shift={r["shift_med"]:.1f} DOM={r["diff_of_medians"]:.1f}+/-{r["se_dom"]:.1f} paired_med={r["paired_diff_med"]:.1f} symDOM={rs.get("diff_of_medians",np.nan):.1f}(n={rs.get("n",0)}) kron_med={r["kron_med"]:.0f} DOMfrac={r["dom_frac"]:.2e} DETECTION={det}")
            else: emit(f"sample={sample} sat={sat} {binn} n=0")
S["bracket"]=bracket_rows
det_groups=[k for k,v in bracket_rows.items() if v.get("detection")]
emit(f"detected groups: {det_groups}")
S["pooled"]={}
for sample in ("A","B"):
    Js=J[J["sample"]==sample]
    for lab,sel in [("satABlt19",Js.sat&(Js.ab<19)),("satAB16_19",Js.sat&(Js.ab>=16)&(Js.ab<19)),("satABlt15",Js.sat&(Js.ab<15)),("satAB15_19",Js.sat&(Js.ab>=15)&(Js.ab<19))]:
        r=bracket(Js[sel]); rs=bracket(Js[sel&Js.symclean])
        det=gate_det(r,rs); r["sym_n"]=rs.get("n",0); r["sym_diff_of_medians"]=rs.get("diff_of_medians",np.nan); r["detection"]=det
        r["kron_med"]=float(Js[sel].kron.median()) if sel.sum() else np.nan
        r["dom_frac"]=float(r["diff_of_medians"]/r["kron_med"]) if r["kron_med"] else np.nan
        S["pooled"][f"{sample}_{lab}"]=r; emit(f"pooled {sample} {lab}: {r}")
emit("### decay_centreDOM_by_lag_separated")
decay={}
for sample in ("A","B"):
    Ts=T[T["sample"]==sample]
    for lab,selT in [("satABlt19",Ts.sat&(Ts.ab<19)),("satAB16_19",Ts.sat&(Ts.ab>=16)&(Ts.ab<19)),("satABlt15",Ts.sat&(Ts.ab<15))]:
        gidx=Ts[selT].index
        shiftmed=float(J.loc[gidx,"shiftmean"].median()) if len(gidx) else np.nan
        row={}
        for lag in (1,2,3):
            d=D[(D["shift"]=="centre")&(D.lag==lag)&(D.target_row.isin(gidx))]
            d=d[clean(d,lag)]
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
        decay[f"{sample}_{lab}"]=row; emit(f"decay {sample} {lab}: {row}")
S["decay"]=decay
emit("### per_detector_lag1")
S["per_detector"]={}
for sample in ("A","B"):
    Js=J[J["sample"]==sample]
    for lab,selbase in [("satlt19",Js.sat&(Js.ab<19)),("sat16_19",Js.sat&(Js.ab>=16)&(Js.ab<19))]:
        rowsd={}; emit(f"-- sample {sample} {lab}")
        for det in range(1,19):
            r=bracket(Js[selbase&(Js.det==det)]); rowsd[str(det)]=r
            if r["n"]: emit(f"{sample} wfi{det:02d} n={r["n"]} DOM={r["diff_of_medians"]:.1f}+/-{r["se_dom"]:.1f} paired={r["paired_diff_med"]:.1f} centre={r["centre_med"]:.1f}")
            else: emit(f"{sample} wfi{det:02d} n=0")
        S["per_detector"][f"{sample}_{lab}"]=rowsd
emit("### per_predfilter_A_satlt19")
S["per_predfilter_A"]={}
Js=J[J["sample"]=="A"]
for pf,g in Js[Js.sat&(Js.ab<19)].groupby("pred_filt"):
    r=bracket(g); rs=bracket(g[g.symclean]); r["sym_diff_of_medians"]=rs.get("diff_of_medians",np.nan); r["detection"]=gate_det(r,rs)
    S["per_predfilter_A"][str(pf)]=r; emit(f"A pred={pf} {r}")
emit("### per_transition_B")
S["per_transition_B"]={}
Jb=J[J["sample"]=="B"]
for qid,g0 in Jb.groupby("quad_id"):
    lab=f"{g0.pred_filt.iloc[0]}->{g0.succ1_filt.iloc[0]}"
    entry={}
    for glab,sel in [("satlt19",g0.sat&(g0.ab<19)),("satlt15",g0.sat&(g0.ab<15)),("sat16_19",g0.sat&(g0.ab>=16)&(g0.ab<19))]:
        r=bracket(g0[sel]); rs=bracket(g0[sel&g0.symclean]); r["sym_diff_of_medians"]=rs.get("diff_of_medians",np.nan); r["sym_n"]=rs.get("n",0); r["detection"]=gate_det(r,rs)
        r["kron_med"]=float(g0[sel].kron.median()) if sel.sum() else np.nan
        r["dom_frac"]=float(r["diff_of_medians"]/r["kron_med"]) if r["kron_med"] else np.nan
        entry[glab]=r; emit(f"B {qid} {lab} {glab}: {r}")
    entry["transition"]=lab; S["per_transition_B"][f"{qid}_{lab}"]=entry
emit("### shifted_controls_lag1_raw")
S["shifted"]={}
for sample in ("A","B"):
    for shname in ("shiftA","shiftB"):
        d=D[(D["shift"]==shname)&(D.lag==1)&(D.ndq==0)&(D["sample"]==sample)]; f=meddesc(d.flux02); S["shifted"][f"{sample}_{shname}"]=f; emit(f"{sample} {shname} n={f["n"]} median={f["med"]:.2f} p16={f["p16"]:.2f} p84={f["p84"]:.2f}")
emit("### positive_control")
d1=D[(D["shift"]=="centre")&(D.lag==1)].copy()
def poscontrol(dd):
    pos=dd[(dd.succ1_dist<1.5)&(dd.succ1_aper04>5*dd.succ1_aper04_err)&(dd.succ1_aper04<0.005*dd.kron)&(~dd.contam1.astype(bool))&(dd.ndq==0)&np.isfinite(dd.flux_corr)]
    rec=(pos.flux_corr>3*pos.err_corr); ratio=pos.flux_corr/pos.succ1_aper02
    return dict(n=int(len(pos)),n_rec=int(rec.sum()),frac=float(rec.mean()) if len(pos) else np.nan,med_ratio=float(np.nanmedian(ratio)) if len(pos) else np.nan)
PC=poscontrol(d1); S["poscontrol"]=PC; emit(f"all catalogue candidates n={PC["n"]} recovered>3sigma(corr) {PC["n_rec"]} frac={PC["frac"]} median corr/succ_aper02={PC["med_ratio"]}")
for sample in ("A","B"):
    p=poscontrol(d1[d1["sample"]==sample]); S[f"poscontrol_{sample}"]=p; emit(f"sample {sample}: {p}")
emit("### raw_centre_medians_lag1_separated_clean")
for sample in ("A","B"):
    for sat in (True,False):
        for b in ["<15","15-16","16-17","17-18","18-19","19-20","20-21"]:
            d=D[(D["shift"]=="centre")&(D.lag==1)&(D.sat==sat)&(D.ab_bin==b)&(D["sample"]==sample)]; d=d[clean(d,1)]; f=meddesc(d.flux02); emit(f"sample={sample} sat={sat} {b} n={f["n"]} raw_median={f["med"]:.2f}")
def planted_stats(fn):
    if os.path.exists(W+fn):
        P=pd.read_csv(W+fn); rr=P.measured_nJy/P.expected_nJy
        return dict(n=int(len(P)),med_ratio=float(np.median(rr)),p16=float(np.percentile(rr,16)),p84=float(np.percentile(rr,84)))
    return dict(n=0,med_ratio=np.nan,p16=np.nan,p84=np.nan)
pb=planted_stats("planted_proof.csv"); pc=planted_stats("planted_proof2.csv")
S["planted_bright"]=pb; S["planted"]=pc if pc["n"]>=8 else pb
emit(f"planted bright-stamp (03b) n={pb['n']} median recovered/expected={pb['med_ratio']:.3f} p16={pb['p16']:.3f} p84={pb['p84']:.3f}")
emit(f"planted compact-stamp (03c, governing) n={pc['n']} median recovered/expected={pc['med_ratio']:.3f} p16={pc['p16']:.3f} p84={pc['p84']:.3f}")
out=[]
for (sample,sat,b),g in d1.groupby([d1["sample"],d1.sat,d1.ab_bin]):
    gc=g[clean(g,1)]
    if len(gc)<50: continue
    medR=np.median(gc.R)
    sel=gc[(gc.flux_corr>5*gc.err_corr)&(gc.R>8*medR)]
    for r in sel.itertuples():
        out.append(dict(target_row=int(r.target_row),sample=str(r.sample),quad_id=r.quad_id,prog=r.prog,pred_filt=r.pred_filt,succ1_filt=r.succ1_filt,filt=r.filt,det=r.det,x=r.x,y=r.y,kron=r.kron,ab=r.ab,sat=bool(r.sat),flux02=r.flux_corr,err02=r.err_corr,R=r.R,group_median_R=float(medR),ratio_to_median=float(r.R/medR) if medR else np.nan,succ1_ra=r.succ1_ra,succ1_dec=r.succ1_dec,succ1_dist=r.succ1_dist,succ1_aper04=r.succ1_aper04))
O=pd.DataFrame(out); O.to_csv(W+"outliers_prelim.csv",index=False)
S["n_outliers_prelim"]=int(len(O)); emit(f"outliers prelim {len(O)}")
if len(O):
    JJ=J.reset_index().rename(columns={"index":"target_row"})
    m=O.merge(JJ[["target_row","dc","da","db","symclean"]],on="target_row",how="left")
    keep=m[m.symclean==True]
else:
    keep=O
keep.to_csv(W+"outliers_amended.csv",index=False)
S["n_outliers_amended"]=int(len(keep)); emit(f"outliers amended (symclean) {len(keep)}")
if len(keep): emit(keep.to_string(index=False))
quads=pd.read_csv(W+"quads.csv",dtype={"prog":str})
S["counts"]=dict(n_targets=int(len(T)),n_measurements=int(len(M)),n_quads=int(T.quad_id.nunique()),n_A=int((T["sample"]=="A").sum()),n_B=int((T["sample"]=="B").sum()),n_lag1_clean=int(clean(d1,1).sum()))
S["quads"]=quads.to_dict("records")
emit(f"counts {S["counts"]}")
open(W+"tables.txt","w").write("\n".join(lines)+"\n")
open(W+"bracket_tables.txt","w").write("\n".join(lines)+"\n")
json.dump(S,open(W+"summary_bracket.json","w"),indent=1,default=float)
json.dump(S,open(W+"summary.json","w"),indent=1,default=float)
print("WROTE tables")
