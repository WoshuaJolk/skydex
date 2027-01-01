import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import json, numpy as np, pandas as pd
from scipy.spatial import cKDTree
ROOT="the project root"; W=ROOT+"/work/muse_m13persistence/"
rng=np.random.default_rng(20261213)
T=pd.read_csv(W+"targets.csv",dtype={"prog":str}); T["target_row"]=np.arange(len(T))
M=pd.read_csv(W+"measurements.csv",dtype={"prog":str,"succ_exp":str})
def paired(lag):
    d=M[M.lag==lag]
    c=d[d["shift"]=="centre"].set_index("target_row")
    a=d[d["shift"]=="shiftA"].set_index("target_row"); b=d[d["shift"]=="shiftB"].set_index("target_row")
    df=pd.DataFrame(dict(centre=c.flux02,centre_err=c.err02.values,
                         shiftA=a.flux02.reindex(c.index),shiftB=b.flux02.reindex(c.index),
                         cx=c.x,cy=c.y,ax=a.x.reindex(c.index),ay=a.y.reindex(c.index),bx=b.x.reindex(c.index),by=b.y.reindex(c.index),
                         succ_exp=c.succ_exp.values,ndq=c.ndq.values,edge=c.edge.values))
    df["shiftmean"]=(df.shiftA+df.shiftB)/2; df["diff"]=df.centre-df.shiftmean
    df=df.join(T.set_index("target_row")[["sample","block","pred_id","filt","det","sat","ab","ab_bin","kron","psf_flux","pred_aper02","contam1","contam_mid1","contam_mid2","succ1_exp","succ2_exp","succ3_exp","sep1_arcsec","sep2_arcsec","sep3_arcsec"]])
    return df
def lagclean(df,lag):
    base=(df.ndq==0)&(df.edge==0)&np.isfinite(df.centre)&np.isfinite(df.shiftmean)
    if lag==1: return base&(~df.contam1.astype(bool))
    if lag==2: return base&(~df.contam_mid1.astype(bool))
    return base&(~(df.contam_mid1.astype(bool)|df.contam_mid2.astype(bool)))
P={lag:paired(lag) for lag in (1,2,3)}
J=P[1].copy()
# symmetric-clean at lag1 from cached successor catalogue positions
def mindists(sub):
    out_c=np.full(len(sub),np.nan); out_a=np.full(len(sub),np.nan); out_b=np.full(len(sub),np.nan)
    for (exp,det),idx in sub.groupby(["succ_exp","det"]).groups.items():
        f=f"{W}catxy/1055_{exp}_f146_wfi{int(det):02d}.npy"
        if not os.path.exists(f): continue
        tr=cKDTree(np.load(f)); g=sub.loc[idx]; pos=sub.index.get_indexer(idx)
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
    g=g[np.isfinite(g.centre)&np.isfinite(g.shiftmean)]
    if len(g)==0: return dict(n=0)
    return dict(n=int(len(g)),centre_med=float(g.centre.median()),shift_med=float(g.shiftmean.median()),
                diff_of_medians=float(g.centre.median()-g.shiftmean.median()),
                se_dom=boot(g.centre.to_numpy(float),g.shiftmean.to_numpy(float)),
                paired_diff_med=float(g["diff"].median()))
def cleanA(df,lag,sym=False):
    g=df[(df["sample"]=="A")&lagclean(df,lag)]
    if sym and lag==1: g=g[g.symclean]
    return g
lines=[]; S={}
def emit(s=""): lines.append(s); print(s)
emit("# Bracket tables (frozen rules): diff-of-medians and paired-diff median with bootstrap SE")
BINS=["<15","15-16","16-17","17-18","18-19","19-20","20-21"]
bracket_rows={}
emit("\n### lag1_bracket_pooled_blocks_SampleA_clean")
for sat in (True,False):
    for binn in BINS:
        g=cleanA(J,1); g=g[(g.sat==sat)&(g.ab_bin==binn)]
        # lag-1 separation gate (sep1>10arcsec) for headline rows
        g=g[g.sep1_arcsec>10]
        r=bracket(g); rs=bracket(g[g.symclean])
        det=bool(r.get("diff_of_medians",-1)>0 and r.get("paired_diff_med",-1)>0 and r.get("diff_of_medians",0)>2*(r.get("se_dom") or np.inf) and rs.get("diff_of_medians",-1)>0)
        r["sym_n"]=rs.get("n",0); r["sym_diff_of_medians"]=rs.get("diff_of_medians",np.nan); r["detection"]=det
        bracket_rows[f"A|{sat}|{binn}"]=r
        emit(f"A sat={sat} {binn} n={r['n']} centre={r.get('centre_med',np.nan):.1f} shift={r.get('shift_med',np.nan):.1f} DOM={r.get('diff_of_medians',np.nan):.1f}+/-{r.get('se_dom',np.nan):.1f} paired_med={r.get('paired_diff_med',np.nan):.1f} symDOM={r['sym_diff_of_medians']:.1f}(n={r['sym_n']}) DETECTION={det}")
S["bracket"]=bracket_rows
emit("\n### lag1_bracket_by_block_SampleA_clean")
bb={}
for block in ("oct","nov"):
    for sat in (True,False):
        for binn in BINS:
            g=cleanA(J,1); g=g[(g.block==block)&(g.sat==sat)&(g.ab_bin==binn)&(g.sep1_arcsec>10)]
            r=bracket(g); rs=bracket(g[g.symclean])
            det=bool(r.get("diff_of_medians",-1)>0 and r.get("paired_diff_med",-1)>0 and r.get("diff_of_medians",0)>2*(r.get("se_dom") or np.inf) and rs.get("diff_of_medians",-1)>0)
            r["sym_n"]=rs.get("n",0); r["sym_diff_of_medians"]=rs.get("diff_of_medians",np.nan); r["detection"]=det
            bb[f"{block}|{sat}|{binn}"]=r
            if r["n"]: emit(f"{block} sat={sat} {binn} n={r['n']} DOM={r['diff_of_medians']:.1f}+/-{r['se_dom']:.1f} paired={r['paired_diff_med']:.1f} symDOM={r['sym_diff_of_medians']:.1f}(n={r['sym_n']}) DETECTION={det}")
S["bracket_by_block"]=bb
emit("\n### per_detector_lag1_DOM")
pd_rows={}
for det in range(1,19):
    g=cleanA(J,1); g19=g[(g.sat)&(g.ab<19)&(g.det==det)&(g.sep1_arcsec>10)]
    g17=g[(g.ab<17)&(g.det==det)&(g.sep1_arcsec>10)]
    r19=bracket(g19); r17=bracket(g17)
    pd_rows[str(det)]=dict(sat19=r19,all17=r17)
    emit(f"wfi{det:02d} sat19 n={r19.get('n',0)} DOM={r19.get('diff_of_medians',np.nan):.1f}+/-{r19.get('se_dom',np.nan):.1f} paired={r19.get('paired_diff_med',np.nan):.1f} | all17 n={r17.get('n',0)} DOM={r17.get('diff_of_medians',np.nan):.1f}+/-{r17.get('se_dom',np.nan):.1f} paired={r17.get('paired_diff_med',np.nan):.1f}")
S["per_detector"]=pd_rows
emit("\n### decay_DOM_by_lag")
def dom_lags(maskfn,label):
    out={}
    for lag in (1,2,3):
        df=P[lag]; g=df[(df["sample"]=="A")&lagclean(df,lag)&maskfn(df)]
        sepcol=f"sep{lag}_arcsec"; g=g[g[sepcol]>10]
        r=bracket(g); out[f"lag{lag}"]=r
        emit(f"{label} lag{lag} n={r.get('n',0)} centre={r.get('centre_med',np.nan):.1f} shift={r.get('shift_med',np.nan):.1f} DOM={r.get('diff_of_medians',np.nan):.1f}+/-{r.get('se_dom',np.nan):.1f} paired={r.get('paired_diff_med',np.nan):.1f}")
    d1=out["lag1"].get("diff_of_medians",np.nan)
    out["DOM2_DOM1"]=float(out["lag2"].get("diff_of_medians",np.nan)/d1) if d1 else np.nan
    out["DOM3_DOM1"]=float(out["lag3"].get("diff_of_medians",np.nan)/d1) if d1 else np.nan
    emit(f"{label} DOM2/DOM1={out['DOM2_DOM1']:.3f} DOM3/DOM1={out['DOM3_DOM1']:.3f}")
    return out
S["decay_sat1619"]=dom_lags(lambda d: d.sat&(d.ab>=16)&(d.ab<19),"satAB16-19")
S["decay_satlt17"]=dom_lags(lambda d: d.sat&(d.ab<17),"satAB<17")
S["decay_alllt17"]=dom_lags(lambda d: (d.ab<17),"allAB<17")
det_groups=[k for k,v in bracket_rows.items() if v.get("detection")]
emit(f"\ndetected lag1 groups: {det_groups}")
S["detected_groups"]=det_groups
dec_det={}
for k in det_groups:
    _,sat,binn=k.split("|"); sat=sat=="True"
    dec_det[k]=dom_lags(lambda d,sat=sat,binn=binn: (d.sat==sat)&(d.ab_bin==binn),f"detected {k}")
S["decay_detected"]=dec_det
# --- Supplementary diagnostics (post-fit, dated amendment in RULES.md; headline kron grouping unchanged) ---
emit("\n### supplementary_psfAB_lag1_bracket (diagnostic only)")
J["ab_psf"]=31.4-2.5*np.log10(np.maximum(J.psf_flux.to_numpy(float),1e-30))
psf_rows={}
for sat in (True,False):
    for lo,hi,lab in [(-99,15,"<15"),(15,16,"15-16"),(16,17,"16-17"),(17,18,"17-18"),(18,19,"18-19"),(19,20,"19-20"),(20,21,"20-21")]:
        g=cleanA(J,1); g=g[(g.sat==sat)&(g.ab_psf>=lo)&(g.ab_psf<hi)&(g.sep1_arcsec>10)]
        r=bracket(g); rs=bracket(g[g.symclean])
        r["sym_n"]=rs.get("n",0); r["sym_diff_of_medians"]=rs.get("diff_of_medians",np.nan)
        psf_rows[f"{sat}|{lab}"]=r
        emit(f"psfAB sat={sat} {lab} n={r['n']} DOM={r.get('diff_of_medians',np.nan):.1f}+/-{r.get('se_dom',np.nan):.1f} paired={r.get('paired_diff_med',np.nan):.1f} centre_med={r.get('centre_med',np.nan):.1f} symDOM={r['sym_diff_of_medians']:.1f}(n={r['sym_n']})")
S["bracket_psfAB"]=psf_rows
emit("\n### supplementary_kronABlt15_diagnostic")
bk=cleanA(J,1); bk=bk[(bk.sat)&(bk.ab<15)&(bk.sep1_arcsec>10)]
S["kronlt15_diag"]=dict(n=int(len(bk)),
                        psfAB_med=float(bk.ab_psf.median()) if len(bk) else np.nan,
                        aper02_over_kron_med=float((bk.pred_aper02/bk.kron).median()) if len(bk) else np.nan,
                        centre_p50=float(bk.centre.median()) if len(bk) else np.nan,
                        centre_p84=float(bk.centre.quantile(0.84)) if len(bk) else np.nan)
emit(f"kronAB<15 sat clean n={len(bk)} median psfAB={S['kronlt15_diag']['psfAB_med']:.2f} median aper02/kron={S['kronlt15_diag']['aper02_over_kron_med']:.3f} centre p50={S['kronlt15_diag']['centre_p50']:.1f} p84={S['kronlt15_diag']['centre_p84']:.1f}")
for lo,hi,lab in [(-99,16,"psf<16"),(17,18,"psf17-18"),(18,19,"psf18-19"),(19,99,"psf>=19")]:
    g=bk[(bk.ab_psf>=lo)&(bk.ab_psf<hi)]; r=bracket(g)
    emit(f"kronAB<15 & {lab} n={r['n']} DOM={r.get('diff_of_medians',np.nan):.1f} paired={r.get('paired_diff_med',np.nan):.1f}")
emit("\n### supplementary_per_detector_sat1517_DOM")
pd1517={}
for det in range(1,19):
    g=cleanA(J,1); g=g[(g.sat)&(g.ab>=15)&(g.ab<17)&(g.det==det)&(g.sep1_arcsec>10)]
    r=bracket(g); pd1517[str(det)]=r
    emit(f"wfi{det:02d} sat1517 n={r['n']} DOM={r.get('diff_of_medians',np.nan):.1f}+/-{r.get('se_dom',np.nan):.1f} paired={r.get('paired_diff_med',np.nan):.1f} median_psf_flux={float(g.psf_flux.median()) if len(g) else np.nan:.3e}")
S["per_detector_sat1517"]=pd1517
# outliers amended: prelim list + symmetric-clean
try:
    O=pd.read_csv(W+"outliers_prelim.csv",dtype={"prog":str})
    JJ=J.reset_index().rename(columns={"index":"target_row"})
    m=O.merge(JJ[["target_row","dc","da","db","symclean"]],on="target_row",how="left")
    keep=m[m.symclean==True]
    keep.to_csv(W+"outliers_amended.csv",index=False)
    S["outliers_part1_count"]=int(len(O)); S["outliers_amended_count"]=int(len(keep))
    emit(f"outliers part1 {len(O)}; amended (+symmetric-clean) {len(keep)}")
except Exception as e:
    emit(f"outlier amended failed {e}")
open(W+"bracket_tables.txt","w").write("\n".join(lines)+"\n")
json.dump(S,open(W+"summary_bracket.json","w"),indent=1,default=float)
print("WROTE bracket_tables.txt summary_bracket.json")
