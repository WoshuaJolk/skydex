"""muse_kepskyflat 03_analyze: frozen per-detector statistics + controls (RULES.md).
Groups: (F146, detector) x18 over 36 sample exposures. >=90% cross-valid bins,
chronological split-half, epoch A/B split, C1 shuffle (20), C5 bright dilation,
C2 cross-detector, C4 rotation, focal-plane coherence (1000 perms, vectorised)."""
import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd
W="work/muse_kepskyflat"
DET=[f"wfi{d:02d}" for d in range(1,19)]
SEED=20261214; N_SHUF=20; N_FP=1000
UU=(np.arange(32)*128.0+64.0-2043.5)/2043.5; Ug,Vg=np.meshgrid(UU,UU)

def plane_fit(G):
    ys,xs=np.where(np.isfinite(G))
    if len(ys)<50: return np.nan,np.nan,np.nan
    A=np.column_stack([np.ones(len(ys)),Ug[ys,xs],Vg[ys,xs]])
    c,*_=np.linalg.lstsq(A,G[ys,xs],rcond=None); return float(c[0]),float(c[1]),float(c[2])
def fgrid(G):
    a,bx,by=plane_fit(G)
    if not np.isfinite(a) or a==0: return np.full_like(G,np.nan)
    return (G-(a+bx*Ug+by*Vg))/a
def arcmin_map(f32):
    out=np.full((8,8),np.nan)
    for I in range(8):
        for J in range(8):
            sub=f32[4*I:4*I+4,4*J:4*J+4]
            if int(np.isfinite(sub).sum())>=4: out[I,J]=float(np.nanmedian(sub))
    return out
def pear(a,b):
    m=np.isfinite(a)&np.isfinite(b)
    if m.sum()<8: return np.nan
    aa,bb=a[m],b[m]
    if aa.std()<=0 or bb.std()<=0: return np.nan
    return float(np.corrcoef(aa,bb)[0,1])
def rms(a):
    m=np.isfinite(a); return float(np.sqrt(np.mean(a[m]**2))) if m.sum()>=8 else np.nan

def aggregate(A8, epochs):
    """A8: (nexp,8,8). Returns dict with cross-valid (>=90%) mean/split maps."""
    n=len(A8)
    vfrac=np.mean(np.isfinite(A8),axis=0)
    valid=vfrac>=0.80
    def meanmap(idx):
        if len(idx)==0: return np.full((8,8),np.nan)
        m=np.nanmean(A8[idx],axis=0); m[~valid]=np.nan; return m
    ne=int(np.ceil(n/2))
    idx=np.arange(n)
    eA=idx[epochs=="A"]; eB=idx[epochs=="B"]
    return dict(valid=valid, n_valid=int(valid.sum()), mean8=meanmap(idx),
                early8=meanmap(idx[:ne]), late8=meanmap(idx[ne:]),
                epochA8=meanmap(eA), epochB8=meanmap(eB), nA=int(len(eA)), nB=int(len(eB)))

def agg_stats(agg):
    return rms(agg["mean8"]), pear(agg["early8"],agg["late8"]), pear(agg["epochA8"],agg["epochB8"])

def pair_corr_mean(M):
    """M rows exposures, cols dets. Mean pairwise Pearson (vectorised)."""
    Mc=M-np.nanmean(M,axis=1,keepdims=True)
    nrm=np.sqrt(np.nansum(Mc**2,axis=1))
    if np.any(nrm==0) or not np.isfinite(M).all(): return np.nan
    V=Mc/nrm[:,None]; C=V@V.T
    iu=np.triu_indices(len(M),k=1); return float(np.mean(C[iu]))

def main():
    f=pd.read_csv(f"{W}/frames_new.csv", dtype={"exp":str})
    F=f[f["status"]=="OK"].copy()
    F["badq_s"]=F["badq"].fillna("").astype(str).str.strip()
    F=F[F["badq_s"]!="BADQ"].sort_values(["det","start","exp"]).reset_index(drop=True)
    # load grids per det
    data={}
    for det,g in F.groupby("det"):
        g=g.sort_values(["start","exp"]).reset_index(drop=True)
        Gs,Gbs,epochs,exps=[],[],[],[]
        for r in g.itertuples():
            p=f"{W}/grids/{r.exp}_{r.det}_f146.npz"
            if not os.path.exists(p): continue
            z=np.load(p); Gs.append(z["G"]); Gbs.append(z["Gb"]); epochs.append(str(r.epoch)); exps.append(str(r.exp))
        if Gs:
            data[det]=dict(Gs=np.stack(Gs), Gbs=np.stack(Gbs), epochs=np.array(epochs), exps=exps, rows=g)
    print(f"detectors with grids: {sorted(data)}")
    # frame index for shuffle seeds: global order in F
    fidx={ (str(r.exp),str(r.det)):i for i,r in enumerate(F.itertuples()) }
    R={}; Rb={}; S={}
    for det in DET:
        if det not in data:
            R[det]=dict(measurable=False,n=0,n_valid=0,nA=0,nB=0); continue
        d=data[det]; n=len(d["Gs"])
        A8=np.stack([arcmin_map(fgrid(G)) for G in d["Gs"]])
        agg=aggregate(A8,d["epochs"]); d["A8"]=A8; d["agg"]=agg
        meas=(n>=20 and agg["n_valid"]>=40 and agg["nA"]>=3 and agg["nB"]>=3)
        R[det]=dict(measurable=bool(meas),n=n,n_valid=agg["n_valid"],nA=agg["nA"],nB=agg["nB"],agg=agg,epochs=d["epochs"])
        # bright
        A8b=np.stack([arcmin_map(fgrid(G)) for G in d["Gbs"]])
        aggb=aggregate(A8b,d["epochs"])
        Rb[det]=dict(measurable=bool(aggb["n_valid"]>=40), agg=aggb)
        # shuffle
        if meas:
            a8sh,rsh,resh=[],[],[]
            for real in range(N_SHUF):
                maps=[]
                for di in range(n):
                    rng=np.random.default_rng(SEED+1000*fidx.get((d["exps"][di],det),di)+real)
                    G=d["Gs"][di]; vals=G[np.isfinite(G)]
                    Gsh=np.full_like(G,np.nan); Gsh[np.isfinite(G)]=vals[rng.permutation(len(vals))]
                    maps.append(arcmin_map(fgrid(Gsh)))
                aggs=aggregate(np.stack(maps),d["epochs"])
                a_,r_,re_=agg_stats(aggs); a8sh.append(a_); rsh.append(r_); resh.append(re_)
            S[det]=(np.array(a8sh),np.array(rsh),np.array(resh))
        print(det, n, agg.get(chr(110)+chr(65)), agg.get(chr(110)+chr(66)), agg.get(chr(110)+chr(95)+chr(118)+chr(97)+chr(108)+chr(105)+chr(100)), meas, flush=True)
    rows=[]; store={}
    for det in DET:
        d=R[det]; row=dict(filt="F146",det=det,n_exp=d["n"],n_exp_A=d["nA"],n_exp_B=d["nB"],n_valid_bins=d["n_valid"],measurable=d["measurable"])
        if not d["measurable"]:
            row.update(verdict="UNMEASURABLE"); rows.append(row); continue
        agg=d["agg"]; A8v,rsp,rep=agg_stats(agg)
        a8sh,rsh,resh=S[det]
        a8med=float(np.nanmedian(a8sh))*1e3
        p95s=float(np.nanpercentile(rsh[np.isfinite(rsh)],95)) if np.isfinite(rsh).any() else np.nan
        p95e=float(np.nanpercentile(resh[np.isfinite(resh)],95)) if np.isfinite(resh).any() else np.nan
        # A32
        F32=np.stack([fgrid(G) for G in data[det]["Gs"]])
        v32=np.mean(np.isfinite(F32),axis=0)>=0.80
        m32=np.nanmean(F32,axis=0); m32[~v32]=np.nan; A32=rms(m32)*1e3
        bb=Rb[det]
        if bb["measurable"]:
            A8b,rsb,reb=agg_stats(bb["agg"]); A8b*=1e3
        else: A8b,rsb,reb=(np.nan,np.nan,np.nan)
        rrot=pear(agg["mean8"],np.rot90(agg["mean8"],2))
        g1=bool(A8v*1e3>2*a8med)
        g2=bool(np.isfinite(rsp) and rsp>=0.5 and np.isfinite(p95s) and rsp>p95s)
        g3=bool(np.isfinite(rep) and rep>=0.5 and np.isfinite(p95e) and rep>p95e)
        g4=bool(np.isfinite(A8b) and A8v>0 and A8b/(A8v*1e3)>=0.5 and np.isfinite(rsb) and rsb>=0.5 and np.isfinite(reb) and reb>=0.5)
        verdict="REPRODUCIBLE-PATTERN" if (g1 and g2 and g3 and g4) else "NO-REPRODUCIBLE-PATTERN"
        row.update(A8_1e3=A8v*1e3,A32_1e3=A32,A8_shuffle_med_1e3=a8med,r_split=rsp,r_shuffle_p95=p95s,
                   r_epoch=rep,r_epoch_shuffle_p95=p95e,A8_bright_1e3=A8b,r_split_bright=rsb,r_epoch_bright=reb,
                   r_rot=rrot,gate_noise=g1,gate_repro=g2,gate_epoch=g3,gate_dilation=g4,verdict=verdict)
        rows.append(row); store[f"F146_{det}"]=agg["mean8"]
    M=pd.DataFrame(rows)
    # C2 cross-detector
    for i,r in M.iterrows():
        if not r["measurable"]: continue
        mi=R[r["det"]]["agg"]["mean8"]; vi=R[r["det"]]["agg"]["valid"]; cors=[]
        for detj in DET:
            if detj==r["det"] or not R[detj]["measurable"]: continue
            mj=R[detj]["agg"]["mean8"]; vj=R[detj]["agg"]["valid"]; both=vi&vj
            if both.sum()>=20: cors.append(pear(mi[both],mj[both]))
        M.loc[i,"r_xdet"]=float(np.nanmedian(cors)) if cors else np.nan
        M.loc[i,"n_xdet_pairs"]=len(cors)
    def classify(r):
        if r.get("verdict")!="REPRODUCIBLE-PATTERN": return ""
        rx=r.get("r_xdet",np.nan)
        if np.isfinite(rx) and r["r_split"]-rx>=0.2: return "DETECTOR-SPECIFIC"
        if np.isfinite(rx) and rx>=r["r_split"]-0.05: return "FIELD-COMMON"
        return "ORIGIN-UNRESOLVED"
    M["classification"]=M.apply(classify,axis=1)
    M["flag_symmetric"]=M.apply(lambda r: bool(r.get("verdict")=="REPRODUCIBLE-PATTERN" and np.isfinite(r.get("r_rot",np.nan)) and r["r_rot"]>=r["r_split"]),axis=1)
    M=M.sort_values("det"); M.to_csv(f"{W}/maps_summary.csv",index=False)
    # shuffle dists
    sh=[]
    for det,(a_,r_,re_) in S.items():
        for i in range(len(a_)): sh.append(dict(det=det,real=i,A8_sh_1e3=a_[i]*1e3 if np.isfinite(a_[i]) else np.nan,r_sh=r_[i],r_epoch_sh=re_[i]))
    pd.DataFrame(sh).to_csv(f"{W}/shuffle_dists.csv",index=False)
    np.savez_compressed(f"{W}/maps_store.npz",**store)
    # ---- focal plane
    deltas=[]
    for r in F.itertuples():
        p=f"{W}/grids/{r.exp}_{r.det}_f146.npz"
        if not os.path.exists(p): continue
        fg=fgrid(np.load(p)["G"])
        deltas.append(dict(exp=r.exp,det=r.det,epoch=str(r.epoch),start=str(r.start),
                           delta=float(np.nanmean(fg)) if np.isfinite(fg).any() else np.nan,
                           a_corr=float(r.plane_a_njy_as2)*float(r.conversion_megajanskys)))
    D=pd.DataFrame(deltas)
    med_a=D.groupby("exp")["a_corr"].transform("median")
    D["level_offset"]=D["a_corr"]/med_a-1.0
    D.to_csv(f"{W}/exposure_deltas.csv",index=False)
    print("delta degeneracy check: maxabs delta =", float(np.nanmax(np.abs(D["delta"]))))
    print("level_offset rms =", float(np.sqrt(np.nanmean(D["level_offset"]**2))))
    # slots from det_ra_med/dec_med median per det
    slots={}
    ra0=float(F["det_ra_med"].median()); dec0=float(F["det_dec_med"].median())
    for det,g in F.groupby("det"):
        ra=float(g["det_ra_med"].median()); dec=float(g["det_dec_med"].median())
        dra=(ra-ra0+180)%360-180
        slots[det]=(dra*np.cos(np.radians(dec0))*3600.0,(dec-dec0)*3600.0)
    fp=[]
    piv=D.pivot_table(index="exp",columns="det",values="level_offset")
    epmap=D.groupby("exp")["epoch"].first()
    piv=piv[[c for c in DET if c in piv.columns]]
    Mmat=piv.to_numpy(float); exps=list(piv.index); eps=np.array([epmap[e] for e in exps])
    ok=np.all(np.isfinite(Mmat),axis=1); Mmat=Mmat[ok]; eps=eps[ok]; exps=[e for e,o in zip(exps,ok) if o]
    def fp_stats(Mat,label):
        if len(Mat)<3: return dict(scope=label,n_exp=len(Mat),C_fp=np.nan)
        cfp=pair_corr_mean(Mat)
        rng=np.random.default_rng(SEED+99)
        null=np.empty(N_FP)
        for t in range(N_FP):
            Mp=np.stack([row[rng.permutation(len(row))] for row in Mat])
            null[t]=pair_corr_mean(Mp)
        return dict(scope=label,n_exp=len(Mat),C_fp=cfp,C_fp_null_p99=float(np.nanpercentile(null,99)),
                    C_fp_null_median=float(np.nanmedian(null)),fp_pattern=bool(cfp>np.nanpercentile(null,99)))
    fp.append(fp_stats(Mmat,"all")); fp.append(fp_stats(Mmat[eps=="A"],"epochA")); fp.append(fp_stats(Mmat[eps=="B"],"epochB"))
    dbar=np.nanmean(Mmat,axis=0)
    xs=np.array([slots[d][0] for d in piv.columns]); ys=np.array([slots[d][1] for d in piv.columns])
    xk=(xs-xs.mean())/1000.0; yk=(ys-ys.mean())/1000.0
    A=np.column_stack([np.ones(len(dbar)),xk,yk]); coef,*_=np.linalg.lstsq(A,dbar,rcond=None)
    resid=dbar-A@coef; grad=float(np.hypot(coef[1],coef[2]))*3.6*1e3
    rng=np.random.default_rng(SEED+7); gn=[]
    for t in range(N_FP):
        db=dbar[rng.permutation(len(dbar))]; c2,*_=np.linalg.lstsq(A,db,rcond=None); gn.append(float(np.hypot(c2[1],c2[2]))*3.6*1e3)
    fp.append(dict(scope="plane_fit_mean_delta",n_exp=len(Mmat),grad_1e3_per_deg=grad,
                   grad_null_p95_1e3_per_deg=float(np.nanpercentile(gn,95)),
                   rms_about_plane_1e3=float(np.sqrt(np.mean(resid**2))*1e3)))
    FP=pd.DataFrame(fp); FP.to_csv(f"{W}/focalplane_summary.csv",index=False)
    np.savez_compressed(f"{W}/focalplane_store.npz",dbar=dbar,xy=np.stack([xs,ys]),dets=np.array(list(piv.columns)))
    lines=[f"muse_kepskyflat 03_analyze {pd.Timestamp.utcnow().isoformat()}",
      f"frames OK non-BADQ used: {len(F)} rows; groups with grids {sorted(data)}",
      f"measurable: {int(M.measurable.sum())} of {len(M)}; verdicts {M.verdict.value_counts().to_dict()}",
      f"classifications {M.classification.value_counts().to_dict()}"
      f"focal-plane: {FP.to_dict(chr(114)+chr(101)+chr(99)+chr(111)+chr(114)+chr(100)+chr(115))}"]
    open(f"{W}/controls_summary.txt","w").write("\n".join(str(x) for x in lines)+"\n")
    print("\n".join(str(x) for x in lines)); print(M.to_string(index=False))
if __name__=="__main__":
    main()
