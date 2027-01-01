import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, math
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catread import read_remote_parquet_columns
ROOT="the project root"; W=ROOT+"/work/muse_m13persistence/"; os.makedirs(W+"catxy", exist_ok=True)
rng=np.random.default_rng(20261213)
def load1(): return float(open("/proc/loadavg").read().split()[0])
def gate():
    while load1()>=40.0:
        print("GATE WAIT load",load1(),flush=True); time.sleep(15)
SIZES={}
for line in open(ROOT+"/data/index/keys.tsv"):
    if line.startswith("roman/public/1055/L4/r01055") and "_cat.parquet" in line and "_p_v" not in line:
        p=line.rstrip("\n").split("\t"); SIZES[p[0]]=int(p[2])
print("1055 L4 cat keys",len(SIZES),flush=True)
PREDCOLS=["x_psf","y_psf","ra","dec","kron_flux","psf_flux","aper02_flux","aper04_flux","image_flags"]
SUCCCOLS=["x_psf","y_psf","ra","dec","aper02_flux","aper04_flux","aper04_flux_err"]
_cache={}
def readcat(exp,det,cols):
    key=f"roman/public/1055/L4/{exp}_wfi{det:02d}_f146_cat.parquet"
    ck=(key,tuple(cols))
    if ck in _cache: return _cache[ck]
    out,meta,nb=read_remote_parquet_columns(key,SIZES[key],cols)
    _cache[ck]=out
    return out
def savexy(exp,det,succ):
    x=succ["x_psf"]; y=succ["y_psf"]; ok=np.isfinite(x)&np.isfinite(y)
    np.save(f"{W}catxy/1055_{exp}_f146_wfi{det:02d}.npy", np.c_[x[ok],y[ok]].astype("f4"))
def contam_flags(px,py,kron,succ,rad):
    """flag + nearest-source info within rad px of each target pixel."""
    n=len(px); flag=np.zeros(n,bool)
    info=dict(dist=np.full(n,np.nan),aper02=np.full(n,np.nan),aper04=np.full(n,np.nan),err=np.full(n,np.nan),ra=np.full(n,np.nan),dec=np.full(n,np.nan))
    if succ is None: return flag,info
    x=succ["x_psf"]; y=succ["y_psf"]; ok=np.isfinite(x)&np.isfinite(y)
    if ok.sum()==0: return flag,info
    tree=cKDTree(np.c_[x[ok],y[ok]])
    d,j=tree.query(np.c_[px,py],distance_upper_bound=rad)
    hit=np.isfinite(d)
    if hit.any():
        idx=np.where(ok)[0][j[hit]]
        info["dist"][hit]=d[hit]; info["aper02"][hit]=succ["aper02_flux"][idx]; info["aper04"][hit]=succ["aper04_flux"][idx]
        info["err"][hit]=succ["aper04_flux_err"][idx]; info["ra"][hit]=succ["ra"][idx]; info["dec"][hit]=succ["dec"][idx]
        ap=succ["aper04_flux"][idx]; er=succ["aper04_flux_err"][idx]
        bad=(ap>0.005*kron[hit])&(ap>10*np.maximum(er,0))
        ii=np.nonzero(hit)[0]; flag[ii[bad]]=True
    return flag,info
BINS=[(-99,15),(15,16),(16,17),(17,18),(18,19),(19,20),(20,21)]
def select_targets(sample,block,pred_id,det,pred_exp,succ_exps,dts,exptime_pred,cap,sep_arcsec):
    pred=readcat(pred_exp,det,PREDCOLS)
    x=pred["x_psf"].astype(float); y=pred["y_psf"].astype(float); kron=pred["kron_flux"].astype(float)
    ok=np.isfinite(x)&np.isfinite(y)&np.isfinite(kron)&(kron>0)
    ab=np.where(ok,31.4-2.5*np.log10(np.maximum(kron,1e-30)),np.nan)
    cand=np.where(ok&(x>25)&(x<4063)&(y>25)&(y<4063)&(ab<21))[0]
    if len(cand)==0: return []
    allidx=np.where(ok)[0]
    tree=cKDTree(np.c_[x[allidx],y[allidx]]); pos={v:i for i,v in enumerate(allidx)}
    neigh=tree.query_ball_point(np.c_[x[cand],y[cand]],12.0)
    iso=np.ones(len(cand),bool)
    for k,m in enumerate(neigh):
        tk=kron[cand[k]]
        for j in m:
            if j!=pos[cand[k]] and kron[allidx[j]]>0.01*tk: iso[k]=False; break
    cand=cand[iso]
    if len(cand)==0: return []
    px,py,pk=x[cand],y[cand],kron[cand]
    succs=[]
    for se in succ_exps:
        s=readcat(se,det,SUCCCOLS); savexy(se,det,s); succs.append(s)
    c1,info1=contam_flags(px,py,pk,succs[0],2.5)
    cm1,_=contam_flags(px,py,pk,succs[0],3.0)
    cm2,_=contam_flags(px,py,pk,succs[1],3.0)
    rows=[]
    for lo,hi in BINS:
        sel=np.where((ab[cand]>=lo)&(ab[cand]<hi))[0]
        if not len(sel): continue
        sel=sel[rng.permutation(len(sel))[:cap]]
        for s in sel:
            ci=cand[s]
            r=dict(sample=sample,block=block,pred_id=pred_id,prog="1055",filt="f146",det=det,int_det=int(det),
                   x=float(px[s]),y=float(py[s]),ra=float(pred["ra"][ci]),dec=float(pred["dec"][ci]),
                   kron=float(pk[s]),psf_flux=float(pred["psf_flux"][ci]),
                   pred_aper02=float(pred["aper02_flux"][ci]),pred_aper04=float(pred["aper04_flux"][ci]),
                   ab=float(ab[ci]),ab_bin=f"{lo}-{hi}" if lo>-90 else "<15",
                   sat=bool(int(pred["image_flags"][ci])&2),image_flags=int(pred["image_flags"][ci]),
                   contam1=bool(c1[s]),contam_mid1=bool(cm1[s]),contam_mid2=bool(cm2[s]),exptime_pred=float(exptime_pred))
            for L,se in enumerate(succ_exps,1): r[f"succ{L}_exp"]=se
            for L,dt in enumerate(dts,1): r[f"dt{L}_s"]=float(dt)
            for L,sp in enumerate(sep_arcsec,1): r[f"sep{L}_arcsec"]=float(sp)
            r.update(succ1_dist=float(info1["dist"][s]),succ1_aper02=float(info1["aper02"][s]),
                     succ1_aper04=float(info1["aper04"][s]),succ1_aper04_err=float(info1["err"][s]),
                     succ1_ra=float(info1["ra"][s]),succ1_dec=float(info1["dec"][s]))
            rows.append(r)
    return rows
# ---------- Sample A ----------
P=pd.read_csv(W+"pairs.csv",dtype={"pred_exp":str,"succ1_exp":str,"succ2_exp":str,"succ3_exp":str})
F=pd.read_csv(ROOT+"/data/index/exposures_1055.csv",parse_dates=["start"]).sort_values("mjd_mid").reset_index(drop=True)
F=F[F.filt=="F146"].copy(); F["block"]=np.where(F.start>="2026-11-01","nov","oct"); F=F.reset_index(drop=True)
blocks={b:g.reset_index(drop=True) for b,g in F.groupby("block")}
targets=[]
for r in P.itertuples():
    gate()
    succs=[str(r.succ1_exp),str(r.succ2_exp),str(r.succ3_exp)]
    dts=[float(r.dt1_s),float(r.dt2_s),float(r.dt3_s)]
    seps=[float(r.sep1_arcsec),float(r.sep2_arcsec),float(r.sep3_arcsec)]
    n=0
    for det in range(1,19):
        rows=select_targets("A",str(r.block),str(r.pred_id),det,str(r.pred_exp),succs,dts,float(r.exptime),5,seps)
        targets+=rows; n+=len(rows)
    print(f"{r.pred_id} {r.block} pred_idx{r.pred_idx} targets {n} load {load1()}",flush=True)
# ---------- Sample C ----------
for block,refidx in (("oct",100),("nov",300)):
    gate()
    g=blocks[block]
    pred_exp=str(g.exp.iloc[refidx]); succs=[str(g.exp.iloc[refidx+k]) for k in (1,2,3)]
    starts=pd.to_datetime(g.start)
    dts=[float((starts.iloc[refidx+k]-starts.iloc[refidx]).total_seconds()) for k in (1,2,3)]
    pid=f"C_{block}"
    n=0
    for det in (1,9,18):
        rows=select_targets("C",block,pid,det,pred_exp,succs,dts,66.41188,4,[0.0,0.0,0.0])
        targets+=rows; n+=len(rows)
    print(f"{pid} refidx{refidx} targets {n} load {load1()}",flush=True)
T=pd.DataFrame(targets); T.to_csv(W+"targets.csv",index=False)
print("TOTAL targets",len(T),"(A",int((T['sample']=='A').sum()),"C",int((T['sample']=='C').sum()),")",flush=True)
print("sat fraction by AB bin (Sample A):", T[T['sample']=='A'].groupby("ab_bin",observed=True)["sat"].agg(["mean","count"]).round(3).to_dict("index"),flush=True)
# ---------- Sample B drift ----------
drift=[]
for block,refidx in (("oct",100),("nov",300)):
    g=blocks[block]
    for det in (1,9,18):
        gate()
        ref=readcat(str(g.exp.iloc[refidx]),det,PREDCOLS)
        ra0=ref["ra"].astype(float); dec0=ref["dec"].astype(float); kron0=ref["kron_flux"].astype(float)
        ok=np.isfinite(ra0)&np.isfinite(dec0)&np.isfinite(kron0)&(kron0>10**((31.4-20)/2.5))&np.isfinite(ref["x_psf"])&np.isfinite(ref["y_psf"])
        ii=np.where(ok)[0]
        cosd=math.cos(math.radians(float(np.median(dec0[ii]))))
        for lag in (1,2,3,5,10,21,43,86):
            e=readcat(str(g.exp.iloc[refidx+lag]),det,PREDCOLS)
            ra=e["ra"].astype(float); dec=e["dec"].astype(float)
            ok2=np.isfinite(ra)&np.isfinite(dec)&np.isfinite(e["x_psf"])&np.isfinite(e["y_psf"])
            jj=np.where(ok2)[0]
            tr=cKDTree(np.c_[ra[jj]*cosd,dec[jj]])
            d,j=tr.query(np.c_[ra0[ii]*cosd,dec0[ii]],distance_upper_bound=0.3/3600.0)
            hit=np.isfinite(d)
            dx=e["x_psf"][jj[j[hit]]].astype(float)-ref["x_psf"][ii[hit]].astype(float)
            dy=e["y_psf"][jj[j[hit]]].astype(float)-ref["y_psf"][ii[hit]].astype(float)
            dd=np.hypot(dx,dy)
            drift.append(dict(block=block,det=det,ref_exp=str(g.exp.iloc[refidx]),exp=str(g.exp.iloc[refidx+lag]),lag_exp=int(lag),
                              lag_s=float(lag*82.063),nmatch=int(hit.sum()),med_dx=float(np.median(dx)),med_dy=float(np.median(dy)),
                              med_absdisp=float(np.median(dd)),p84_absdisp=float(np.percentile(dd,84))))
            print("drift",block,det,lag,int(hit.sum()),round(float(np.median(dd)),3),flush=True)
pd.DataFrame(drift).to_csv(W+"drift1055.csv",index=False)
print("DONE select",flush=True)
