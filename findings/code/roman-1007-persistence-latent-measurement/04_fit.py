import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import json, numpy as np, pandas as pd
from scipy.spatial import cKDTree
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_1007persistence")+os.sep
rng=np.random.default_rng(20261213)
M=pd.read_csv(W+"measurements.csv",dtype={"succ_exp":str})
T=pd.read_csv(W+"targets.csv",dtype={"succ1_exp":str,"succ2_exp":str,"succ3_exp":str,"succ4_exp":str}); T["target_row"]=np.arange(len(T))
D=M.merge(T,on="target_row",suffixes=("","_t"),how="left")
assert D.kron.notna().all(), "merge failed"
# per-target lag1/lag2 shift means
def shiftmean_df(lag):
    s=D[(D.lag==lag)&(D["shift"]!="centre")].groupby("target_row").agg(
        **{f"shiftmean{lag}":("flux02","mean"), f"shifterr{lag}":("err02",lambda v: float(np.sqrt(np.sum(np.asarray(v,float)**2))/2.0))})
    return s
D=D.join(shiftmean_df(1),on="target_row").join(shiftmean_df(2),on="target_row")
D["flux_corr1"]=D.flux02-D.shiftmean1; D["err_corr1"]=np.sqrt(D.err02**2+D.shifterr1**2)
D["flux_corr2"]=D.flux02-D.shiftmean2; D["err_corr2"]=np.sqrt(D.err02**2+D.shifterr2**2)
D["R1"]=D.flux_corr1/D.kron
def clean_mask(d,lag):
    base=(d.ndq==0)&(d.edge==0)&np.isfinite(d.flux02)&np.isfinite(d.err02)&np.isfinite(d.shiftmean1)
    c=np.zeros(len(d),bool)
    if lag==1: bad=d.contam1_25.astype(bool)
    elif lag==2: bad=d.contam1_3.astype(bool)|d.contam2_25.astype(bool)
    elif lag==3: bad=d.contam1_3.astype(bool)|d.contam2_3.astype(bool)|d.contam3_25.astype(bool)
    else: bad=d.contam1_3.astype(bool)|d.contam2_3.astype(bool)|d.contam3_3.astype(bool)|d.contam4_25.astype(bool)
    return base&(~bad.fillna(False))
# lag1 paired frame with crowding covariates from succ1 catxy cache
L1=D[(D.lag==1)&(D["shift"]=="centre")].copy()
sh1=D[(D.lag==1)&(D["shift"]!="centre")]
pivA=sh1[sh1["shift"]=="shiftA"].set_index("target_row"); pivB=sh1[sh1["shift"]=="shiftB"].set_index("target_row")
L1=L1.set_index("target_row")
J=pd.DataFrame(index=L1.index)
J["centre"]=L1.flux02; J["centre_err"]=L1.err02; J["shiftmean"]=L1.shiftmean1; J["diff"]=L1.flux_corr1; J["diff_err"]=L1.err_corr1
J["ax"]=pivA.x.reindex(J.index); J["ay"]=pivA.y.reindex(J.index); J["bx"]=pivB.x.reindex(J.index); J["by"]=pivB.y.reindex(J.index)
J["cx"]=L1.x; J["cy"]=L1.y; J["ndq"]=L1.ndq; J["edge"]=L1.edge
for col in ["sample","quad_id","filt","pred_filt","det","sat","ab","ab_bin","kron","pred_pointing","pred_nneigh12","pred_nndist","succ1_exp","succ1_filt","succ1_dist","succ1_aper02","succ1_aper04","succ1_aper04_err","succ1_ra","succ1_dec","contam1_25","dt1_min"]:
    J[col]=L1[col]
J["R"]=J["diff"]/J.kron
# crowding: nearest succ1 source to centre/shifts, count within 16px of centre
dc=np.full(len(J),np.nan); da=np.full(len(J),np.nan); db=np.full(len(J),np.nan); cnt16=np.full(len(J),np.nan)
J=J.reset_index()
for (exp,filt),idx in J.groupby(["succ1_exp","succ1_filt"]).groups.items():
    for det,gidx in J.loc[idx].groupby("det").groups.items():
        f=f"{W}catxy/1007_{exp}_{filt}_wfi{int(det):02d}.npy"
        if not os.path.exists(f): continue
        tr=cKDTree(np.load(f)); g=J.loc[gidx]; pos=J.index.get_indexer(gidx)
        dc[pos]=tr.query(np.c_[g.cx,g.cy])[0]; da[pos]=tr.query(np.c_[g.ax,g.ay])[0]; db[pos]=tr.query(np.c_[g.bx,g.by])[0]
        cnt16[pos]=[len(v) for v in tr.query_ball_point(np.c_[g.cx,g.cy],16.0)]
J["dc"]=dc; J["da"]=da; J["db"]=db; J["succ_n16"]=cnt16
J["symclean"]=(J.dc>3)&(J.da>3)&(J.db>3)
J["clean1"]=[bool(x) for x in clean_mask(L1.reset_index(),1)] if len(L1)==len(J) else False
J.to_csv(W+"lag1_paired.csv",index=False)
def boot_dom(c,s,nrep=400):
    c=np.asarray(c,float); s=np.asarray(s,float); ok=np.isfinite(c)&np.isfinite(s); c=c[ok]; s=s[ok]; n=len(c)
    if n<10: return np.nan
    stats=[]
    for _ in range(nrep):
        ii=rng.integers(0,n,n); stats.append(np.median(c[ii])-np.median(s[ii]))
    return float(np.std(stats))
def bracket(g,centre="centre",shift="shiftmean"):
    g=g[(g.ndq==0)&(g.edge==0)&np.isfinite(g[centre])&np.isfinite(g[shift])]
    if len(g)==0: return dict(n=0)
    c=g[centre].to_numpy(float); s=g[shift].to_numpy(float)
    dom=float(np.median(c)-np.median(s)); se=boot_dom(c,s)
    return dict(n=int(len(g)),centre_med=float(np.median(c)),shift_med=float(np.median(s)),diff_of_medians=dom,se_dom=se,paired_diff_med=float(np.median(c-s)))
def bracket_dc(g):
    g=g[g.clean1.astype(bool)] if "clean1" in g else g
    r=bracket(g); gs=g[g.symclean] if "symclean" in g else g
    rs=bracket(gs)
    det=bool(r.get("diff_of_medians",-1)>0 and r.get("paired_diff_med",-1)>0 and r.get("diff_of_medians",0)>2*(r.get("se_dom") or np.inf) and rs.get("diff_of_medians",-1)>0)
    r["sym_n"]=rs.get("n",0); r["sym_diff_of_medians"]=rs.get("diff_of_medians",np.nan); r["detection"]=det
    return r
lines=[]; S={}
def emit(s=""): lines.append(str(s)); print(s,flush=True)
emit("# Program 1007 persistence tables (frozen RULES 2026-12-13; bracket estimators)")
emit(f"targets {len(T)} by sample {T.groupby('sample').size().to_dict()}; measurements {len(M)}")
emit("\n### bracket_lag1_by_sat_ABbin_clean (Sample A; C separate)")
br={}
for samp in ("A","C"):
    for sat in (True,False):
        for binn in ["<15","15-16","16-17","17-18","18-19","19-20","20-21"]:
            g=J[(J["sample"]==samp)&(J.sat==sat)&(J.ab_bin==binn)&(J.clean1.astype(bool))]
            r=bracket_dc(g); br[f"{samp}|{sat}|{binn}"]=r
            if r["n"]: emit(f"{samp} sat={sat} {binn} n={r['n']} centre={r['centre_med']:.1f} shift={r['shift_med']:.1f} DOM={r['diff_of_medians']:.1f}+/-{r['se_dom']:.1f} paired={r['paired_diff_med']:.1f} symDOM={r['sym_diff_of_medians']:.1f}(n={r['sym_n']}) DET={r['detection']}")
            else: emit(f"{samp} sat={sat} {binn} n=0")
S["bracket"]=br
emit("\n### pooled_groups_lag1 (Sample A clean)")
pooled={}
pools={"satABlt15":(J.sat&(J.ab<15)),"satAB16_19":(J.sat&(J.ab>=16)&(J.ab<19)),"satABlt19":(J.sat&(J.ab<19)),"unsatAB19_21":((~J.sat)&(J.ab>=19)&(J.ab<21))}
for name,m in pools.items():
    g=J[(J["sample"]=="A")&m&(J.clean1.astype(bool))]; r=bracket_dc(g); pooled[name]=r
    emit(f"{name} n={r.get('n',0)} DOM={r.get('diff_of_medians',np.nan):.1f}+/-{r.get('se_dom',np.nan):.1f} paired={r.get('paired_diff_med',np.nan):.1f} centre={r.get('centre_med',np.nan):.1f} shift={r.get('shift_med',np.nan):.1f} symDOM={r.get('sym_diff_of_medians',np.nan):.1f}(n={r.get('sym_n',0)}) DET={r.get('detection')}")
S["pooled"]=pooled
emit("\n### crowding_splits_lag1 (Sample A clean, saturated AB<19 pooled)")
crowd={}
base=J[(J["sample"]=="A")&(J.sat)&(J.ab<19)&(J.clean1.astype(bool))]
splits={}
splits["symclean"]=base[base.symclean]; splits["not_symclean"]=base[~base.symclean]
med16=float(base.succ_n16.median()) if len(base) else np.nan
splits[f"succ_n16<={med16:.0f}"]=base[base.succ_n16<=med16]; splits[f"succ_n16>{med16:.0f}"]=base[base.succ_n16>med16]
splits["pred_nneigh12==0"]=base[base.pred_nneigh12==0]; splits["pred_nneigh12>=1"]=base[base.pred_nneigh12>=1]
splits["dc>5"]=base[base.dc>5]; splits["dc 3-5"]=base[(base.dc>3)&(base.dc<=5)]; splits["dc<=3"]=base[base.dc<=3]
for name,g in splits.items():
    r=bracket_dc(g); crowd[name]=r
    emit(f"{name} n={r.get('n',0)} DOM={r.get('diff_of_medians',np.nan):.1f}+/-{r.get('se_dom',np.nan):.1f} paired={r.get('paired_diff_med',np.nan):.1f} centre={r.get('centre_med',np.nan):.1f} shift={r.get('shift_med',np.nan):.1f} DET={r.get('detection')}")
S["crowding_sat19"]=crowd; S["succ_n16_median"]=med16
emit("\n### per_detector_lag1_saturated_ABlt19_A_clean")
pdrows={}
for det in range(1,19):
    g=J[(J["sample"]=="A")&(J.sat)&(J.ab<19)&(J.det==det)&(J.clean1.astype(bool))]; r=bracket_dc(g); pdrows[str(det)]=r
    emit(f"wfi{det:02d} n={r.get('n',0)} DOM={r.get('diff_of_medians',np.nan):.1f}+/-{r.get('se_dom',np.nan):.1f} paired={r.get('paired_diff_med',np.nan):.1f}")
S["per_detector_sat19"]=pdrows
emit("\n### per_pointing_lag1_saturated_ABlt19_A_clean (pred_pointing = mosaic tile id)")
pfrows={}
for fld in sorted(J.pred_pointing.dropna().unique()):
    g=J[(J["sample"]=="A")&(J.sat)&(J.ab<19)&(J.pred_pointing==fld)&(J.clean1.astype(bool))]; r=bracket_dc(g); pfrows[str(fld)]=r
    emit(f"pointing{int(fld)} n={r.get('n',0)} DOM={r.get('diff_of_medians',np.nan):.1f}+/-{r.get('se_dom',np.nan):.1f} paired={r.get('paired_diff_med',np.nan):.1f}")
S["per_field_sat19"]=pfrows
emit("\n### per_filter_lag1_saturated_ABlt19_A_clean")
ffrows={}
for filt,g0 in J[(J["sample"]=="A")&(J.sat)&(J.ab<19)&(J.clean1.astype(bool))].groupby("filt"):
    r=bracket_dc(g0); ffrows[str(filt)]=r
    emit(f"{filt} n={r.get('n',0)} DOM={r.get('diff_of_medians',np.nan):.1f}+/-{r.get('se_dom',np.nan):.1f} paired={r.get('paired_diff_med',np.nan):.1f} centre={r.get('centre_med',np.nan):.1f}")
S["per_filter_sat19"]=ffrows
# decay: centre medians by lag minus lag1 shift median, for pooled groups + detected groups
emit("\n### decay_centre_medians_by_lag_minus_lag1shiftmedian")
seqs=pd.read_csv(W+"seqs.csv",dtype={"pred_exp":str,"succ1_exp":str,"succ2_exp":str,"succ3_exp":str,"succ4_exp":str})
emit(f"seq dt medians (min, start-to-start cumulative): dt1={seqs.dt1_min.median():.2f} dt2={seqs.dt2_min.median():.2f} dt3={seqs.dt3_min.median():.2f} dt4={seqs.dt4_min.median():.2f} (Sample A seqs)")
decay={}
def decay_for(name,mask):
    idx=J[(J["sample"]=="A")&mask&(J.clean1.astype(bool))].target_row
    shiftmed=float(J.loc[J.target_row.isin(idx),"shiftmean"].median()) if len(idx) else np.nan
    row={"lag1_shift_med":shiftmed}
    for lag in (1,2,3,4):
        d=D[(D["sample"]=="A")&(D["shift"]=="centre")&(D.lag==lag)&(D.target_row.isin(idx))]
        d=d[clean_mask(d,lag)]
        med=float(d.flux02.median()) if len(d) else np.nan
        row[f"lag{lag}"]=dict(n=int(len(d)),centre_med=med,minus_lag1shift=med-shiftmed)
        emit(f"{name} lag{lag} n={len(d)} centre_med={med:.1f} minus_lag1shiftmed({shiftmed:.1f})={med-shiftmed:.1f}")
    decay[name]=row
for name,m in pools.items(): decay_for(name,m)
S["decay"]=decay
# positive control catalogue-detected at pixel
emit("\n### positive_control_catalogue_detected_lag1")
def poscontrol(samp):
    d1=J[(J["sample"]==samp)&(J.clean1.astype(bool))].copy()
    pos=d1[(d1.succ1_dist<1.5)&(d1.succ1_aper04>5*d1.succ1_aper04_err)&(d1.succ1_aper04<0.005*d1.kron)]
    rec=pos[pos["diff"]>3*pos.diff_err]
    ratio=pos["diff"]/pos.succ1_aper02 if len(pos) else pd.Series([],dtype=float)
    return dict(n=int(len(pos)),n_rec=int(len(rec)),frac=float(len(rec)/len(pos)) if len(pos) else np.nan,med_ratio=float(np.nanmedian(ratio)) if len(pos) else np.nan)
for samp in ("A","C"):
    pc=poscontrol(samp); S[f"poscontrol_{samp}"]=pc
    emit(f"{samp} catalogue candidates n={pc['n']} recovered>3sigma {pc['n_rec']} frac={pc['frac']:.3f} median diff/succ_aper02={pc['med_ratio']:.3f}")
# shifted raw controls by lag
emit("\n### shifted_controls_raw_medians")
shrows={}
for lag in (1,2):
    for shname in ("shiftA","shiftB"):
        d=D[(D["sample"]=="A")&(D.lag==lag)&(D["shift"]==shname)&(D.ndq==0)]
        med=float(d.flux02.median()) if len(d) else np.nan
        shrows[f"lag{lag}_{shname}"]=dict(n=int(len(d)),med=med)
        emit(f"lag{lag} {shname} n={len(d)} median_raw={med:.1f}")
S["shifted_raw"]=shrows
# planted
emit("\n### planted_proof")
pf=W+"planted_proof.csv"
if os.path.exists(pf):
    P=pd.read_csv(pf); rr=P.measured_nJy/P.expected_nJy
    S["planted"]=dict(n=int(len(P)),med_ratio=float(np.median(rr)),p16=float(np.percentile(rr,16)),p84=float(np.percentile(rr,84)))
    emit(f"planted n={len(P)} median={S['planted']['med_ratio']:.3f} p16={S['planted']['p16']:.3f} p84={S['planted']['p84']:.3f}")
else: S["planted"]=dict(n=0); emit("planted missing")
# outliers prelim (frozen gates + symclean)
emit("\n### outliers_prelim_lag1_frozen_gates_plus_symclean")
out=[]
for (sat,binn),g in J[(J["sample"]=="A")&(J.clean1.astype(bool))].groupby([J.sat,J.ab_bin]):
    if len(g)<50: continue
    medR=float(g.R.median())
    sel=g[(g["diff"]>5*g.diff_err)&(g.R>8*medR)&(g.symclean)]
    for r in sel.itertuples():
        out.append(dict(target_row=int(r.target_row),quad_id=r.quad_id,filt=r.filt,det=int(r.det),x=r.cx,y=r.cy,kron=r.kron,ab=r.ab,sat=bool(r.sat),
                        flux02=r.diff,err02=r.diff_err,R=r.R,group_median_R=medR,ratio_to_median=float(r.R/medR) if medR!=0 else np.nan,
                        succ1_ra=r.succ1_ra,succ1_dec=r.succ1_dec,succ1_dist=r.succ1_dist,succ1_aper04=r.succ1_aper04,dc=r.dc,succ_n16=r.succ_n16,pred_pointing=r.pred_pointing))
O=pd.DataFrame(out); O.to_csv(W+"outliers_prelim.csv",index=False)
S["n_outliers_prelim_symclean"]=int(len(O))
emit(f"outliers passing frozen gates + symclean: {len(O)}")
if len(O): emit(O.to_string(index=False)[:8000])
S["counts"]=dict(n_targets=int(len(T)),n_A=int((T["sample"]=="A").sum()),n_C=int((T["sample"]=="C").sum()),n_measurements=int(len(M)),n_seqs=int(len(seqs)))
S["seqs"]=seqs.to_dict("records")
emit(f"\ncounts {S['counts']}")
open(W+"tables.txt","w").write("\n".join(lines)+"\n")
json.dump(S,open(W+"summary.json","w"),indent=1,default=float)
print("WROTE tables.txt summary.json")
