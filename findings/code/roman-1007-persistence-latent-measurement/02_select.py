import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, math
import numpy as np, pandas as pd, requests
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catread import read_remote_parquet_columns
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_1007persistence")+os.sep; os.makedirs(W+"catxy",exist_ok=True)
rng=np.random.default_rng(20261213)
def load1():
    try: return float(os.getloadavg()[0])
    except Exception: return 0.0
def gate():
    while load1()>=40.0:
        print("GATE WAIT load",load1(),flush=True); time.sleep(15)
    if load1()>=48.0: raise SystemExit("load>=48")
_sess=requests.Session(); _sess.headers.update({"User-Agent":"python-requests"})
_size={}
def cat_size(key):
    if key not in _size:
        r=_sess.head("https://stpubdata.s3.amazonaws.com/"+key,timeout=60); r.raise_for_status()
        _size[key]=int(r.headers["Content-Length"])
    return _size[key]
_cache={}
def readcat(prog,exp,filt,det,cols):
    key=f"roman/public/1007/L4/{exp}_wfi{det:02d}_{filt}_cat.parquet"
    ck=(key,tuple(cols))
    if ck not in _cache:
        out,meta,nb=read_remote_parquet_columns(key,cat_size(key),cols)
        _cache[ck]=out
    return _cache[ck]
PREDCOLS=["x_psf","y_psf","ra","dec","kron_flux","psf_flux","aper02_flux","aper04_flux","image_flags"]
SUCCCOLS=["x_psf","y_psf","ra","dec","aper02_flux","aper04_flux","aper04_flux_err"]
def savexy(prog,exp,filt,det,succ):
    x=succ["x_psf"]; y=succ["y_psf"]; ok=np.isfinite(x)&np.isfinite(y)
    np.save(f"{W}catxy/{prog}_{exp}_{filt}_wfi{det:02d}.npy", np.c_[x[ok],y[ok]].astype("f4"))
def nearest_info(px,py,kron,succ,rad):
    n=len(px); flag=np.zeros(n,bool)
    dist=np.full(n,np.nan); ap02=np.full(n,np.nan); ap04=np.full(n,np.nan); er=np.full(n,np.nan); ra=np.full(n,np.nan); dec=np.full(n,np.nan)
    x=succ["x_psf"].astype(float); y=succ["y_psf"].astype(float); ok=np.isfinite(x)&np.isfinite(y)
    if ok.sum():
        tree=cKDTree(np.c_[x[ok],y[ok]]); d,j=tree.query(np.c_[px,py],distance_upper_bound=rad); hit=np.isfinite(d)
        if hit.any():
            idx=np.where(ok)[0][j[hit]]
            dist[hit]=d[hit]; ap02[hit]=succ["aper02_flux"][idx]; ap04[hit]=succ["aper04_flux"][idx]; er[hit]=succ["aper04_flux_err"][idx]; ra[hit]=succ["ra"][idx]; dec[hit]=succ["dec"][idx]
            bad=(ap04[hit]>0.005*kron[hit])&(ap04[hit]>10*np.maximum(er[hit],0))
            ii=np.nonzero(hit)[0]; flag[ii[bad]]=True
    return flag,dict(dist=dist,aper02=ap02,aper04=ap04,err=er,ra=ra,dec=dec)
BINS=[(-99,15),(15,16),(16,17),(17,18),(18,19),(19,20),(20,21)]
# pred_pointing (mosaic tile id 0..16) is supplied per-sequence from visits.csv; no field centres here.
def select_targets(sample,quad_id,pred_exp,pred_filt,succ_list,det,cap,base):
    """succ_list: list of (exp,filt) for lags 1..4 (filt may be '' for absent)"""
    pred=readcat("1007",pred_exp,pred_filt,det,PREDCOLS)
    x=pred["x_psf"].astype(float); y=pred["y_psf"].astype(float); kron=pred["kron_flux"].astype(float)
    ok=np.isfinite(x)&np.isfinite(y)&np.isfinite(kron)&(kron>0)
    ab=np.where(ok,31.4-2.5*np.log10(np.maximum(kron,1e-30)),np.nan)
    cand=np.where(ok&(x>60)&(x<4030)&(y>60)&(y<4030)&(ab<21))[0]
    if len(cand)==0: return []
    allidx=np.where(ok)[0]; tree=cKDTree(np.c_[x[allidx],y[allidx]]); pos={v:i for i,v in enumerate(allidx)}
    neigh=tree.query_ball_point(np.c_[x[cand],y[cand]],12.0)
    iso=np.ones(len(cand),bool); nneigh=np.zeros(len(cand),int)
    for k,m in enumerate(neigh):
        tk=kron[cand[k]]; nneigh[k]=len(m)-1
        for j in m:
            if j!=pos[cand[k]] and kron[allidx[j]]>0.01*tk: iso[k]=False; break
    cand=cand[iso]; nneigh=nneigh[iso]
    if len(cand)==0: return []
    px,py,pk=x[cand],y[cand],kron[cand]
    succs=[]
    for se,sf in succ_list:
        if se:
            s=readcat("1007",se,sf,det,SUCCCOLS); savexy("1007",se,sf,det,s); succs.append(s)
        else: succs.append(None)
    infos=[]; flags25=[]; flags3=[]
    for si,s in enumerate(succs):
        if s is None: infos.append(None); flags25.append(np.zeros(len(cand),bool)); flags3.append(np.zeros(len(cand),bool)); continue
        f25,info=nearest_info(px,py,pk,s,2.5); f3,_=nearest_info(px,py,pk,s,3.0)
        infos.append(info); flags25.append(f25); flags3.append(f3)
    d12,j12=tree.query(np.c_[px,py],k=2) if len(px) else (np.array([]),np.array([]))
    nn01=d12[:,1] if len(px) else np.array([])
    rows=[]
    for lo,hi in BINS:
        sel=np.where((ab[cand]>=lo)&(ab[cand]<hi))[0]
        if not len(sel): continue
        sel=sel[rng.permutation(len(sel))[:cap]]
        for s in sel:
            ci=cand[s]
            r=dict(base); r.update(sample=sample,quad_id=quad_id,det=int(det),x=float(px[s]),y=float(py[s]),
                ra=float(pred["ra"][ci]),dec=float(pred["dec"][ci]),kron=float(pk[s]),psf_flux=float(pred["psf_flux"][ci]),
                pred_aper02=float(pred["aper02_flux"][ci]),pred_aper04=float(pred["aper04_flux"][ci]),ab=float(ab[ci]),
                ab_bin=f"{lo}-{hi}" if lo>-90 else "<15", sat=bool(int(pred["image_flags"][ci])&2), image_flags=int(pred["image_flags"][ci]),
                pred_nneigh12=int(nneigh[s]), pred_nndist=float(nn01[s]) if len(nn01) else np.nan)
            for L,(se,sf) in enumerate(succ_list,1):
                r[f"succ{L}_exp"]=se if se else ""; r[f"succ{L}_filt"]=sf if sf else ""
                r[f"contam{L}_25"]=bool(flags25[L-1][s]); r[f"contam{L}_3"]=bool(flags3[L-1][s])
            if infos[0] is not None:
                r.update(succ1_dist=float(infos[0]["dist"][s]),succ1_aper02=float(infos[0]["aper02"][s]),succ1_aper04=float(infos[0]["aper04"][s]),
                         succ1_aper04_err=float(infos[0]["err"][s]),succ1_ra=float(infos[0]["ra"][s]),succ1_dec=float(infos[0]["dec"][s]))
            rows.append(r)
    return rows
# ---------- 1007 sequences (frozen in RULES.md) ----------
E=pd.read_csv(W+"exposures_1007_full.csv").sort_values("mjd_mid").reset_index(drop=True)
E["date"]=E.start.astype(str).str[:10]
byexp={str(r.exp):i for i,r in enumerate(E.itertuples())}
PC=pd.read_csv(W+"primary_candidates.csv",dtype={"pred_exp":str,"pred_visit":str,"succ_visit":str})
PC=PC.sort_values("pred_exp",key=lambda s: s.map(lambda e: float(E.mjd_mid[byexp[e]]))).reset_index(drop=True)
print("primary candidates",len(PC),PC.groupby("pred_filt").size().to_dict(),flush=True)
# quotas: round 1 earliest per filter, round 2 second per filter, cap 16; predecessor global indices >=5 apart (non-overlapping 5-exposure windows)
accepted=[]; perf={}; acc_idx=[]
for rnd in (1,2):
    for _,r in PC.iterrows():
        if len(accepted)>=16: break
        f=str(r.pred_filt)
        if perf.get(f,0)>=rnd: continue
        i=byexp[str(r.pred_exp)]
        if any(abs(i-a)<5 for a in acc_idx): continue
        accepted.append(r); acc_idx.append(i); perf[f]=perf.get(f,0)+1
accepted=sorted(accepted,key=lambda r: byexp[str(r.pred_exp)])
print("accepted",len(accepted),[str(r.pred_exp) for r in accepted],flush=True)
targets=[]; seqs=[]
for qi,r in enumerate(accepted):
    gate()
    dets=list(range(1,7)) if qi%3==0 else (list(range(7,13)) if qi%3==1 else list(range(13,19)))
    pred_exp=str(r.pred_exp); filt=str(r.pred_filt); i=byexp[pred_exp]
    exps=[str(E.exp[i+k]) for k in range(5)]
    assert str(E.visit[i+1])==str(r.succ_visit) and str(E.visit[i+4])==str(r.succ_visit), (exps,r.succ_visit)
    dts=[float((E.mjd_mid[i+k]-E.mjd_mid[i])*1440.0) for k in (1,2,3,4)]
    seqs.append(dict(sample="A",quad_id=f"S{qi}",filt=filt,pred_exp=pred_exp,succ1_exp=exps[1],succ2_exp=exps[2],succ3_exp=exps[3],succ4_exp=exps[4],
        pred_filt=filt,succ_filt=filt,dets=",".join(map(str,dets)),exptime=float(r.exptime),dt1_min=dts[0],dt2_min=dts[1],dt3_min=dts[2],dt4_min=dts[3],
        date=str(E.date[i]),start=str(E.start[i]),pred_pointing=int(r.pred_pointing),succ_pointing=int(r.succ_pointing),
        shift1_as=float(r.shift_as),pred_quality=str(E.quality[i]) if "quality" in E else ""))
    for det in dets:
        gate()
        rows=select_targets("A",f"S{qi}",pred_exp,filt,[(exps[k],filt) for k in (1,2,3,4)],det,6,dict(quad_id=f"S{qi}"))
        for rr in rows: rr.update(pred_exp=pred_exp,pred_filt=filt,filt=filt,dt1_min=dts[0],dt2_min=dts[1],dt3_min=dts[2],dt4_min=dts[3],
                                pred_pointing=int(r.pred_pointing),exptime_pred=float(r.exptime),date=str(E.date[i]))
        targets+=rows
        print(f"S{qi} {filt} wfi{det:02d} targets {len(rows)} load {load1()}",flush=True)
# Sample C: all 7 cross-filter boundaries (repeat4 of last visit of a filter block -> repeat1 of next filter), lag1 only, det blocks rotate
XF=pd.read_csv(W+"crossfilter_candidates.csv",dtype={"pred_exp":str})
if len(XF):
    XF=XF.sort_values("pred_exp",key=lambda s: s.map(lambda e: float(E.mjd_mid[byexp[e]]))).reset_index(drop=True)
    for qi,r in XF.iterrows():
        gate()
        dets=list(range(1,7)) if qi%3==0 else (list(range(7,13)) if qi%3==1 else list(range(13,19)))
        pe=str(r.pred_exp); pf=str(r.pred_filt); sf=str(r.succ_filt); se=str(E.exp[byexp[pe]+1])
        dtc=float((E.mjd_mid[byexp[pe]+1]-E.mjd_mid[byexp[pe]])*1440.0)
        seqs.append(dict(sample="C",quad_id=f"C{qi}",filt=sf,pred_exp=pe,succ1_exp=se,succ2_exp="",succ3_exp="",succ4_exp="",
            pred_filt=pf,succ_filt=sf,dets=",".join(map(str,dets)),exptime=float(r.exptime),dt1_min=dtc,dt2_min=np.nan,dt3_min=np.nan,dt4_min=np.nan,
            date=str(E.date[byexp[pe]]),start=str(E.start[byexp[pe]]),pred_pointing=int(r.pred_pointing),succ_pointing=int(r.succ_pointing),
            shift1_as=float(r.shift_as),pred_quality=str(E.quality[byexp[pe]]) if "quality" in E else ""))
        for det in dets:
            gate()
            rows=select_targets("C",f"C{qi}",pe,pf,[(se,sf),("",""),("",""),("","")],det,5,dict(quad_id=f"C{qi}"))
            for rr in rows: rr.update(pred_exp=pe,pred_filt=pf,filt=sf,dt1_min=dtc,dt2_min=np.nan,dt3_min=np.nan,dt4_min=np.nan,
                                    pred_pointing=int(r.pred_pointing),exptime_pred=float(r.exptime),date=str(E.date[byexp[pe]]))
            targets+=rows; print(f"C{qi} wfi{det:02d} targets {len(rows)} load {load1()}",flush=True)
pd.DataFrame(seqs).to_csv(W+"seqs.csv",index=False)
T=pd.DataFrame(targets); T.to_csv(W+"targets.csv",index=False)
print("TOTAL targets",len(T), T.groupby("sample").size().to_dict() if len(T) else "none",flush=True)
print("DONE select",flush=True)
