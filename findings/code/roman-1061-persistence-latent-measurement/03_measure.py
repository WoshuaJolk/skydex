import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
from scipy.spatial import cKDTree
ROOT="the project root"; W=ROOT+"/work/muse_1061persistence/"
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
    # Amendment A1 (2026-12-13): clipped MEAN sky (median sky is biased low
    # in dense fields because the annulus median rejects faint background
    # light that the aperture sum includes; see RULES.md).
    sky=float(np.mean(vals)); nann=len(vals)
    out={}
    for lab,r in (("02",1.818),("04",3.636)):
        m=np.hypot(xs-x,ys-y)<=r
        s=np.nansum((data[iy-16:iy+17,ix-16:ix+17][m]-sky))
        npix=int(m.sum()); err=sig*np.sqrt(npix+npix*npix/max(nann,1))
        out["flux"+lab]=float(s*njy); out["err"+lab]=float(err*njy); out["npix"+lab]=npix
    m2=np.hypot(xs-x,ys-y)<=1.818
    out["ndq"]=int((dq[iy-16:iy+17,ix-16:ix+17][m2]!=0).sum()); out["edge"]=0; out["sky"]=sky*njy; out["nsig_pix"]=float(sig*njy)
    return out
jobs={}
def add(key,row): jobs.setdefault(key,[]).append(row)
for tid,r in TARG.iterrows():
    for lag in (1,2,3):
        exp=r[f"succ{lag}_exp"]; sfilt=str(r[f"succ{lag}_filt"]).lower()
        if pd.isna(exp) or exp=="": continue
        shifts=[("centre",(0,0))]
        if lag==1: shifts+=[("shiftA",(37,-29)),("shiftB",(-29,41))]
        for lab,(dx,dy) in shifts:
            add((str(r.prog),str(exp),sfilt,int(r.det)),dict(sample=str(r["sample"]),quad_id=str(r.quad_id),pred_filt=str(r.pred_filt),target_row=int(tid),lag=lag,shift=lab,x=float(r.x+dx),y=float(r.y+dy)))
done=set()
if os.path.exists(OUT):
    d=pd.read_csv(OUT,usecols=["prog","succ_exp","det"])
    done=set(zip(d.prog.astype(str),d.succ_exp.astype(str),d.det.astype(int)))
    print("resume: %d images already done"%len(done),flush=True)
keys=sorted([k for k in jobs if (k[0],k[1],k[3]) not in done])
print("images todo",len(keys),"measurements todo",sum(len(jobs[k]) for k in keys),flush=True)
planted_done=os.path.exists(W+"planted_proof.csv")
planted=[]
for ik,key in enumerate(keys):
    gate()
    prog,exp,filt,det=key
    lkey="roman/public/%s/L2/%s_wfi%02d_%s_cal.asdf"%(prog,exp,det,filt)
    t0=time.time()
    try:
        arr,meta=read_cal(lkey,names=("data","dq"),nchunk=3)
    except Exception as e:
        print("FAILED",key,repr(e)[:160],flush=True); continue
    data=arr["data"].astype(float); dq=arr["dq"]; njy=float(meta["njy_per_pix"])
    cxy=catxy(prog,exp,filt,det); tree=cKDTree(cxy) if len(cxy) else None
    if ik==0 and not planted_done:
        rng=np.random.default_rng(7)
        if len(cxy):
            cand=cxy[(cxy[:,0]>100)&(cxy[:,0]<3988)&(cxy[:,1]>100)&(cxy[:,1]<3988)]
            dd,_=tree.query(cand,k=2); cand=cand[dd[:,1]>25]
            if len(cand):
                cx,cy=cand[0]; ix,iy=int(round(cx)),int(round(cy))
                stamp=data[iy-10:iy+11,ix-10:ix+11].copy()
                if np.isfinite(stamp).all():
                    stamp-=np.median(stamp)
                    yy,xx=np.mgrid[iy-10:iy+11,ix-10:ix+11]; m=np.hypot(xx-cx,yy-cy)<=1.818
                    base_ap=float(np.sum(stamp[m])*njy)
                    tries=0
                    while len(planted)<12 and tries<800:
                        tries+=1; px,py=rng.uniform(60,4028,2)
                        if tree.query([px,py],k=1)[0]<30: continue
                        scale=rng.uniform(0.2,2.0); inj=data.copy()
                        jx,jy=int(round(px)),int(round(py))
                        inj[jy-10:jy+11,jx-10:jx+11]+=stamp*scale
                        mm=measure(inj,dq,float(px),float(py),njy,tree)
                        planted.append(dict(x=float(px),y=float(py),expected_nJy=float(base_ap*scale),measured_nJy=float(mm["flux02"]),err_nJy=float(mm["err02"])))
                    pd.DataFrame(planted).to_csv(W+"planted_proof.csv",index=False)
                    print("planted proof done",len(planted),flush=True)
    rows=[]
    for r in jobs[key]:
        mm=measure(data,dq,r["x"],r["y"],njy,tree)
        rows.append(dict(prog=prog,succ_exp=exp,filt=filt,pred_filt=r["pred_filt"],det=det,sample=r["sample"],quad_id=r["quad_id"],target_row=r["target_row"],lag=r["lag"],shift=r["shift"],x=r["x"],y=r["y"],njy_per_pix=njy,**mm))
    pd.DataFrame(rows).to_csv(OUT,mode="a",header=not os.path.exists(OUT),index=False)
    print("%d/%d %s wfi%02d n=%d %.1fs load=%s"%(ik+1,len(keys),exp,det,len(rows),time.time()-t0,load1()),flush=True)
    del data,dq,arr
print("DONE measure",flush=True)
