import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, math, csv
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catread import read_remote_parquet_columns
ROOT="the project root"; W=ROOT+"/work/muse_keppersistence/"; os.makedirs(W+"catxy", exist_ok=True)
rng=np.random.default_rng(20261213)
def load1():
    return open("/proc/loadavg").read().split()[0]
def gate():
    while float(load1())>=40.0:
        print("GATE WAIT load",load1(),flush=True); time.sleep(15)
# sizes for needed keys
SIZES={}
for line in open(ROOT+"/data/index/keys.tsv"):
    if line.startswith("roman/public/1087/L4/") and "_cat.parquet" in line and "_p_v" not in line:
        p=line.rstrip("\n").split("\t"); SIZES[p[0]]=int(p[2])
print("sizes",len(SIZES),flush=True)
PREDCOLS=["x_psf","y_psf","ra","dec","kron_flux","psf_flux","aper02_flux","aper04_flux","image_flags"]
SUCCCOLS=["x_psf","y_psf","ra","dec","aper02_flux","aper04_flux","aper04_flux_err"]
_cache={}
def readcat(prog,exp,filt,det,cols):
    key=f"roman/public/{prog}/L4/{exp}_wfi{det:02d}_{filt}_cat.parquet"
    ck=(key,tuple(cols))
    if ck in _cache: return _cache[ck]
    out,meta,nb=read_remote_parquet_columns(key,SIZES[key],cols)
    _cache[ck]=out
    return out
def savexy(prog,exp,filt,det,succ):
    x=succ["x_psf"]; y=succ["y_psf"]; ok=np.isfinite(x)&np.isfinite(y)
    np.save(f"{W}catxy/{prog}_{exp}_{filt}_wfi{det:02d}.npy", np.c_[x[ok],y[ok]].astype("f4"))
def contam_flags(px,py,kron,succ,rad):
    """returns (flag bool array, nearest info dict arrays) for target pixels vs succ cat."""
    n=len(px); flag=np.zeros(n,bool)
    info=dict(dist=np.full(n,np.nan),aper02=np.full(n,np.nan),aper04=np.full(n,np.nan),err=np.full(n,np.nan),ra=np.full(n,np.nan),dec=np.full(n,np.nan))
    x=succ["x_psf"]; y=succ["y_psf"]; ok=np.isfinite(x)&np.isfinite(y)
    if ok.sum()==0: return flag,info
    tree=cKDTree(np.c_[x[ok],y[ok]]); xy=np.c_[x[ok],y[ok]]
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
def select_targets(sample,prog,quad_id,filt,det,pred_exp,succ_exps,dts,exptime_pred,cap,base):
    pred=readcat(prog,pred_exp,filt,det,PREDCOLS)
    x=pred["x_psf"].astype(float); y=pred["y_psf"].astype(float); kron=pred["kron_flux"].astype(float)
    ok=np.isfinite(x)&np.isfinite(y)&np.isfinite(kron)&(kron>0)
    ab=np.where(ok,31.4-2.5*np.log10(np.maximum(kron,1e-30)),np.nan)
    cand=np.where(ok&(x>25)&(x<4063)&(y>25)&(y<4063)&(ab<21))[0]
    if len(cand)==0: return []
    # isolation: no other source >1% of target kron within 12px (tree over all finite sources)
    allidx=np.where(ok)[0]
    tree=cKDTree(np.c_[x[allidx],y[allidx]])
    pos={v:i for i,v in enumerate(allidx)}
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
        if se:
            s=readcat(prog,se,filt,det,SUCCCOLS); savexy(prog,se,filt,det,s); succs.append(s)
        else: succs.append(None)
    c1,info1=contam_flags(px,py,pk,succs[0],2.5) if succs[0] else (np.zeros(len(cand),bool),None)
    cm1,_=contam_flags(px,py,pk,succs[0],3.0) if len(succs)>1 and succs[0] else (np.zeros(len(cand),bool),None)
    cm2,_=contam_flags(px,py,pk,succs[1],3.0) if len(succs)>2 and succs[1] else (np.zeros(len(cand),bool),None)
    rows=[]
    for lo,hi in BINS:
        sel=np.where((ab[cand]>=lo)&(ab[cand]<hi))[0]
        if not len(sel): continue
        sel=sel[rng.permutation(len(sel))[:cap]]
        for s in sel:
            ci=cand[s]
            r=dict(base); r.update(sample=sample,prog=prog,quad_id=quad_id,filt=filt,det=det,x=float(px[s]),y=float(py[s]),
                ra=float(pred["ra"][ci]),dec=float(pred["dec"][ci]),kron=float(pk[s]),psf_flux=float(pred["psf_flux"][ci]),
                pred_aper02=float(pred["aper02_flux"][ci]),pred_aper04=float(pred["aper04_flux"][ci]),ab=float(ab[ci]),ab_bin=f"{lo}-{hi}" if lo>-90 else "<15",
                sat=bool(int(pred["image_flags"][ci])&2),image_flags=int(pred["image_flags"][ci]),
                contam1=bool(c1[s]),contam_mid1=bool(cm1[s]),contam_mid2=bool(cm2[s]),exptime_pred=float(exptime_pred))
            for L,se in enumerate(succ_exps,1): r[f"succ{L}_exp"]=se if se else ""
            for L,dt in enumerate(dts,1): r[f"dt{L}_min"]=float(dt) if dt is not None else np.nan
            if info1 is not None:
                r.update(succ1_dist=float(info1["dist"][s]),succ1_aper02=float(info1["aper02"][s]),succ1_aper04=float(info1["aper04"][s]),succ1_aper04_err=float(info1["err"][s]),succ1_ra=float(info1["ra"][s]),succ1_dec=float(info1["dec"][s]))
            rows.append(r)
    return rows

# ---------- 1087 quadruples (program 1087 only, F146, 28.46223 s) ----------
E=pd.read_csv(ROOT+"/work/transients/followup/CT1_third_roman_visits.csv")
E=E[E.prog.astype(str)=="1087"].sort_values("mjd_mid").reset_index(drop=True)
dc=np.hypot(E.ra_ref.diff()*np.cos(np.radians(E.dec_ref)),E.dec_ref.diff())*3600
dtprev=pd.to_datetime(E.start).diff().dt.total_seconds()/60.0
E["dc"]=dc; E["dtprev"]=dtprev
qual=[]
for i in range(len(E)-3):
    if not (E.filt[i]==E.filt[i+1]==E.filt[i+2]==E.filt[i+3]): continue
    if max(abs(E.exptime[i+k]-E.exptime[i]) for k in (1,2,3))>0.02*E.exptime[i]: continue
    if not all(0<E.dtprev[i+k]<15 for k in (1,2,3)): continue
    if not all(E.dc[i+k]>60 for k in (1,2,3)): continue
    qual.append(i)
print("1087 qual quads",len(qual),"of",len(E)-3,flush=True)
greedy=[]; last=-10
for i in qual:
    if i>=last+4:
        greedy.append(i); last=i
N=len(greedy)
picks=sorted(set(int(round(k*(N-1)/15.0)) for k in range(16)))
accepted=[greedy[p] for p in picks]
print("greedy",N,"picks",picks,"accepted idx",accepted,flush=True)
print("accepted filters",[str(E.filt[i]) for i in accepted],"dates",[str(E.start[i])[:10] for i in accepted],flush=True)
targets=[]; quads=[]
for qi,i in enumerate(accepted):
    gate()
    dets=list(range(1,7)) if qi%3==0 else (list(range(7,13)) if qi%3==1 else list(range(13,19)))
    exps=[str(E.exp[i+k]) for k in range(4)]; filt=str(E.filt[i])
    dts=[float(E.dtprev[i+1]),float(E.dtprev[i+1]+E.dtprev[i+2]),float(E.dtprev[i+1]+E.dtprev[i+2]+E.dtprev[i+3])]
    quads.append(dict(sample="A",prog="1087",quad_id=f"A{qi}",filt=filt,pred_exp=exps[0],succ1_exp=exps[1],succ2_exp=exps[2],succ3_exp=exps[3],dets=",".join(map(str,dets)),dt1_min=dts[0],dt2_min=dts[1],dt3_min=dts[2],exptime=float(E.exptime[i]),date=str(E.start[i])[:10],start=str(E.start[i])))
    for det in dets:
        rows=select_targets("A","1087",f"A{qi}",filt,det,exps[0],exps[1:],dts,float(E.exptime[i]),10,dict(quad_id=f"A{qi}"))
        targets+=rows
        print(f"A{qi} {filt} wfi{det:02d} targets {len(rows)} load {load1()}",flush=True)
pd.DataFrame(quads).to_csv(W+"quads.csv",index=False)
T=pd.DataFrame(targets); T.to_csv(W+"targets.csv",index=False)
print("TOTAL targets",len(T),flush=True)
print("DONE select",flush=True)
