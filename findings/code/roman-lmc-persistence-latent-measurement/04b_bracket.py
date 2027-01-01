import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import json, numpy as np, pandas as pd
from scipy.spatial import cKDTree
ROOT="the project root"; W=ROOT+"/work/muse_lmcpersistence/"
rng=np.random.default_rng(20261213)
M=pd.read_csv(W+"measurements.csv",dtype={"prog":str})
T=pd.read_csv(W+"targets.csv",dtype={"prog":str}); T["target_row"]=np.arange(len(T))
# lag1 pivot
L1=M[M.lag==1]
c=L1[L1["shift"]=="centre"].set_index("target_row")
a=L1[L1["shift"]=="shiftA"].set_index("target_row"); b=L1[L1["shift"]=="shiftB"].set_index("target_row")
df=pd.DataFrame(dict(centre=c.flux02,centre_err=c.err02.values,shiftA=a.flux02.reindex(c.index),shiftB=b.flux02.reindex(c.index),
                       cx=c.x,cy=c.y,ax=a.x.reindex(c.index),ay=a.y.reindex(c.index),bx=b.x.reindex(c.index),by=b.y.reindex(c.index),
                       ndq=c.ndq.values,edge=c.edge.values))
df["shiftmean"]=(df.shiftA+df.shiftB)/2; df["diff"]=df.centre-df.shiftmean
J=df.join(T.set_index("target_row")[[ "sample","prog","quad_id","filt","det","sat","ab","ab_bin","kron","contam1","succ1_exp"]])
# symmetric-clean: nearest successor catalogue source >3px from centre/shiftA/shiftB (catxy cache)
trees={}
def mindists(sub):
    out_c=np.full(len(sub),np.nan); out_a=np.full(len(sub),np.nan); out_b=np.full(len(sub),np.nan)
    for (prog,exp,filt),idx in sub.groupby(["prog","succ1_exp","filt"]).groups.items():
        detvals=sub.loc[idx,"det"]
        for det,gidx in detvals.groupby(detvals).groups.items():
            f=f"{W}catxy/{prog}_{exp}_{filt}_wfi{int(det):02d}.npy"
            if not os.path.exists(f): continue
            tr=cKDTree(np.load(f))
            g=sub.loc[gidx]
            pos=sub.index.get_indexer(gidx)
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
        ii=rng.integers(0,n,n)
        stats.append(np.median(vals_c[ii])-np.median(vals_s[ii]))
    return float(np.std(stats))
def bracket(g):
    g=g[(g.ndq==0)&(g.edge==0)&np.isfinite(g.centre)&np.isfinite(g.shiftmean)]
    if len(g)==0: return dict(n=0)
    dom=float(g.centre.median()-g.shiftmean.median()); se=boot(g.centre.to_numpy(),g.shiftmean.to_numpy())
    pdm=float(g["diff"].median())
    return dict(n=int(len(g)),centre_med=float(g.centre.median()),shift_med=float(g.shiftmean.median()),diff_of_medians=dom,se_dom=se,paired_diff_med=pdm)
lines=[]; S={}
def emit(s=""): lines.append(s); print(s)
emit("# Bracket tables (Amendment A2): diff-of-medians and paired-diff median with bootstrap SE")
bracket_rows={}
for samp in ("A","B1","B2"):
    emit(f"\n### bracket_{samp}_clean_contam1excl (A) / allclean (B)")
    for sat in (True,False):
        for binn in ["<15","15-16","16-17","17-18","18-19","19-20","20-21"]:
            g=J[(J["sample"]==samp)&(J.sat==sat)&(J.ab_bin==binn)]
            if samp=="A": g=g[~g.contam1.astype(bool)]
            r=bracket(g)
            gs=g[g.symclean]; rs=bracket(gs)
            det = bool(r.get("diff_of_medians",-1)>0 and r.get("paired_diff_med",-1)>0 and r.get("diff_of_medians",0)>2*(r.get("se_dom") or np.inf) and rs.get("diff_of_medians",-1)>0)
            r["sym_n"]=rs.get("n",0); r["sym_diff_of_medians"]=rs.get("diff_of_medians",np.nan); r["detection"]=det
            bracket_rows[f"{samp}|{sat}|{binn}"]=r
            if r["n"]: emit(f"{samp} sat={sat} {binn} n={r['n']} centre={r['centre_med']:.1f} shift={r['shift_med']:.1f} DOM={r['diff_of_medians']:.1f}+/-{r['se_dom']:.1f} paired_med={r['paired_diff_med']:.1f} symDOM={rs.get('diff_of_medians',np.nan):.1f}(n={rs.get('n',0)}) DETECTION={det}")
            else: emit(f"{samp} sat={sat} {binn} n=0")
S["bracket"]=bracket_rows
# decay for detected groups in A (centre medians by lag minus lag1 shift median of group)
det_groups=[k for k,v in bracket_rows.items() if k.startswith("A|") and v.get("detection")]
emit(f"\ndetected A groups: {det_groups}")
decay={}
M2=M.merge(T,on=["target_row","prog","filt","det"],suffixes=("","_t"))
for k in det_groups:
    _,sat,binn=k.split("|"); sat=sat=="True"
    gidx=J[(J["sample"]=="A")&(J.sat==sat)&(J.ab_bin==binn)&(~J.contam1.astype(bool))].index
    shiftmed=float(J.loc[gidx,"shiftmean"].median())
    row={}
    for lag in (1,2,3):
        d=M2[(M2["shift"]=="centre")&(M2.lag==lag)&(M2.target_row.isin(gidx))&(M2.ndq==0)]
        med=float(d.flux02.median()) if len(d) else np.nan
        row[f"lag{lag}_centre_med"]=med; row[f"lag{lag}_DOM"]=med-shiftmed; row[f"lag{lag}_n"]=int(len(d))
    decay[k]=row; emit(f"decay {k}: {row}")
S["decay_detected"]=decay
# per-detector and per-filter DOM for AB<15 saturated A (detected group context) and for saturated AB<19
emit("\n### per_detector_DOM_saturated_ABlt15_A")
pd_rows={}
for det in range(1,19):
    g=J[(J["sample"]=="A")&(J.sat)&(J.ab<15)&(J.det==det)&(~J.contam1.astype(bool))]
    r=bracket(g); pd_rows[str(det)]=r
    if r["n"]: emit(f"wfi{det:02d} n={r['n']} DOM={r['diff_of_medians']:.1f}+/-{r['se_dom']:.1f} paired={r['paired_diff_med']:.1f} centre={r['centre_med']:.1f}")
    else: emit(f"wfi{det:02d} n=0")
S["per_detector_ABlt15sat"]=pd_rows
emit("\n### per_filter_DOM_saturated_ABlt15_A")
pf_rows={}
for filt in ["f213","f062","f106","f129","f158","f184","f146","f087"]:
    g=J[(J["sample"]=="A")&(J.sat)&(J.ab<15)&(J.filt==filt)&(~J.contam1.astype(bool))]
    r=bracket(g); pf_rows[filt]=r
    if r["n"]: emit(f"{filt} n={r['n']} DOM={r['diff_of_medians']:.1f}+/-{r['se_dom']:.1f} paired={r['paired_diff_med']:.1f} centre={r['centre_med']:.1f}")
    else: emit(f"{filt} n=0")
S["per_filter_ABlt15sat"]=pf_rows
# B pooled saturated AB<19 bracket
emit("\n### B_pooled_saturated_ABlt19")
for samp in ("B1","B2"):
    g=J[(J["sample"]==samp)&(J.sat)&(J.ab<19)&(~J.contam1.astype(bool))]
    r=bracket(g); S[f"{samp}_sat19"]=r; emit(f"{samp} {r}")
# outliers amended: prelim list already in outliers_prelim.csv (A1 gates on corr flux); apply symmetric-clean + centre-source-free
try:
    O=pd.read_csv(W+"outliers_prelim.csv",dtype={"prog":str})
    JJ=J.reset_index().rename(columns={"index":"target_row"})
    m=O.merge(JJ[["target_row","dc","da","db","symclean"]],on="target_row",how="left")
    keep=m[(m.symclean==True)]
    keep.to_csv(W+"outliers_amended.csv",index=False)
    S["outliers_A1_count"]=int(len(O)); S["outliers_amended_count"]=int(len(keep))
    emit(f"outliers A1 gates {len(O)}; amended (+symmetric-clean) {len(keep)}")
except Exception as e:
    emit(f"outlier amended failed {e}")
open(W+"bracket_tables.txt","w").write("\n".join(lines)+"\n")
json.dump(S,open(W+"summary_bracket.json","w"),indent=1,default=float)
print("WROTE bracket_tables.txt summary_bracket.json")
