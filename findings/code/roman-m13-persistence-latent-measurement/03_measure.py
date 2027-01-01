import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
from scipy.spatial import cKDTree
ROOT="the project root"; W=ROOT+"/work/muse_m13persistence/"
TARG=pd.read_csv(W+"targets.csv",dtype={"prog":str,"succ1_exp":str,"succ2_exp":str,"succ3_exp":str})
OUT=W+"measurements.csv"
def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return 0.0
def gate():
    while load1()>=40.0:
        print("GATE WAIT load",load1(),flush=True); time.sleep(15)
def catxy(prog,exp,filt,det):
    f="%scatxy/%s_%s_%s_wfi%02d.npy"%(W,prog,exp,filt,det)
    if not os.path.exists(f): return np.empty((0,2))
    return np.load(f).astype(float)
def measure(data,dq,x,y,njy,cat_tree):
    H,Wd=data.shape
    if not (16<x<Wd-17 and 16<y<H-17): return dict(flux02=np.nan,err02=np.nan,flux04=np.nan,err04=np.nan,ndq=-1,edge=1,sky=np.nan,nsig_pix=np.nan,npix02=0,npix04=0)
    ix,iy=int(round(x)),int(round(y))
    ys,xs=np.mgrid[iy-16:iy+17,ix-16:ix+17]
    rr=np.hypot(xs-ix,ys-iy); ann=(rr>=10)&(rr<16)
    excl=np.zeros(ann.shape,bool)
    if cat_tree is not None and len(cat_tree.data):
        near=cat_tree.query_ball_point([x,y],19.0)
        for j in near:
            cx,cy=cat_tree.data[j]; excl |= np.hypot(xs-cx,ys-cy)<3.0
    vals=data[iy-16:iy+17,ix-16:ix+17][ann&~excl].astype(float); vals=vals[np.isfinite(vals)]
    if len(vals)<50: return dict(flux02=np.nan,err02=np.nan,flux04=np.nan,err04=np.nan,ndq=-1,edge=0,sky=np.nan,nsig_pix=np.nan,npix02=0,npix04=0)
    med=np.median(vals)
    for _ in range(2):
        mad=np.median(np.abs(vals-med)); keep=np.abs(vals-med)<3*max(1.4826*mad,1e-9); vals=vals[keep]; med=np.median(vals)
    sig=1.4826*np.median(np.abs(vals-med))
    # Frozen sky estimator (RULES.md): clipped MEAN of the sky annulus
    # (median sky is biased low in dense fields; see the LMC measurement).
    sky=float(np.mean(vals)); nann=len(vals)
    out={}
    stamp=data[iy-16:iy+17,ix-16:ix+17]
    for lab,r in (("02",1.818),("04",3.636)):
        m=np.hypot(xs-x,ys-y)<=r
        s=np.nansum((stamp[m]-sky))
        npix=int(m.sum()); err=sig*np.sqrt(npix+npix*npix/max(nann,1))
        out["flux"+lab]=float(s*njy); out["err"+lab]=float(err*njy); out["npix"+lab]=npix
    m2=np.hypot(xs-x,ys-y)<=1.818
    out["ndq"]=int((dq[iy-16:iy+17,ix-16:ix+17][m2]!=0).sum()); out["edge"]=0; out["sky"]=sky*njy; out["nsig_pix"]=float(sig*njy)
    return out
jobs={}
def add(key,row): jobs.setdefault(key,[]).append(row)
for tid,r in TARG.iterrows():
    for lag,col in [(1,"succ1_exp"),(2,"succ2_exp"),(3,"succ3_exp")]:
        exp=r[col]
        if pd.isna(exp) or exp=="": continue
        for lab,(dx,dy) in [("centre",(0,0)),("shiftA",(37,-29)),("shiftB",(-29,41))]:
            add((str(exp),int(r.det)),dict(sample=str(r["sample"]),pred_id=str(r.pred_id),target_row=int(tid),lag=lag,shift=lab,x=float(r.x+dx),y=float(r.y+dy)))
done=set()
if os.path.exists(OUT):
    d=pd.read_csv(OUT,usecols=["succ_exp","det"])
    done=set(zip(d.succ_exp.astype(str),d.det.astype(int)))
    print("resume: %d images already done"%len(done),flush=True)
keys=sorted([k for k in jobs if k not in done])
print("images todo",len(keys),"measurements todo",sum(len(jobs[k]) for k in keys),flush=True)
for ik,(exp,det) in enumerate(keys):
    gate()
    lkey="roman/public/1055/L2/%s_wfi%02d_f146_cal.asdf"%(exp,det)
    t0=time.time()
    try:
        arr,meta=read_cal(lkey,names=("data","dq"),nchunk=3)
    except Exception as e:
        print("FAILED",exp,det,repr(e)[:160],flush=True); continue
    data=arr["data"].astype(float); dq=arr["dq"]; njy=float(meta["njy_per_pix"])
    cxy=catxy("1055",exp,"f146",det); tree=cKDTree(cxy) if len(cxy) else None
    rows=[]
    for r in jobs[(exp,det)]:
        mm=measure(data,dq,r["x"],r["y"],njy,tree)
        rows.append(dict(prog="1055",succ_exp=exp,filt="f146",det=det,sample=r["sample"],pred_id=r["pred_id"],target_row=r["target_row"],lag=r["lag"],shift=r["shift"],x=r["x"],y=r["y"],njy_per_pix=njy,**mm))
    pd.DataFrame(rows).to_csv(OUT,mode="a",header=not os.path.exists(OUT),index=False)
    print("%d/%d %s wfi%02d n=%d %.1fs load=%s"%(ik+1,len(keys),exp,det,len(rows),time.time()-t0,load1()),flush=True)
    del data,dq,arr
print("DONE measure",flush=True)
