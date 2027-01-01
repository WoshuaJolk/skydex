import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, math
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catread import read_remote_parquet_columns
ROOT="the project root"; W=ROOT+"/work/muse_1061persistence/"; os.makedirs(W+"catxy", exist_ok=True)
rng=np.random.default_rng(20261213)
def load1(): return open("/proc/loadavg").read().split()[0]
def gate():
    while float(load1())>=40.0:
        print("GATE WAIT load",load1(),flush=True); time.sleep(15)
SIZES={}
for line in open(ROOT+"/data/index/keys.tsv"):
    if line.startswith("roman/public/1061/L4/") and "_cat.parquet" in line and "_p_v" not in line:
        p=line.rstrip("\n").split("\t"); SIZES[p[0]]=int(p[2])
print("sizes",len(SIZES),flush=True)
PREDCOLS=["x_psf","y_psf","ra","dec","kron_flux","psf_flux","aper02_flux","aper04_flux","image_flags"]
SUCCCOLS=["x_psf","y_psf","ra","dec","aper02_flux","aper04_flux","aper04_flux_err"]
_cache={}
def readcat(prog,exp,filt_low,det,cols):
    key=f"roman/public/{prog}/L4/{exp}_wfi{det:02d}_{filt_low}_cat.parquet"
    ck=(key,tuple(cols))
    if ck in _cache: return _cache[ck]
    out,meta,nb=read_remote_parquet_columns(key,SIZES[key],cols)
    _cache[ck]=out; return out
def savexy(prog,exp,filt_low,det,succ):
    x=succ["x_psf"]; y=succ["y_psf"]; ok=np.isfinite(x)&np.isfinite(y)
    np.save(f"{W}catxy/{prog}_{exp}_{filt_low}_wfi{det:02d}.npy", np.c_[x[ok],y[ok]].astype("f4"))
def contam_flags(px,py,kron,succ,rad):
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
def select_targets(sample,quad_id,pred_filtU,det,pred_exp,succ_list,dts,shifts,exptime_pred,cap):
    # succ_list: list of (exp, filtU) x3
    filt_low=pred_filtU.lower()
    pred=readcat("1061",pred_exp,filt_low,det,PREDCOLS)
    x=pred["x_psf"].astype(float); y=pred["y_psf"].astype(float); kron=pred["kron_flux"].astype(float)
    ok=np.isfinite(x)&np.isfinite(y)&np.isfinite(kron)&(kron>0)
    ab=np.where(ok,31.4-2.5*np.log10(np.maximum(kron,1e-30)),np.nan)
    cand=np.where(ok&(x>25)&(x<4063)&(y>25)&(y<4063)&(ab<21))[0]
    if len(cand)==0: return []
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
    for se,sf in succ_list:
        s=readcat("1061",se,sf.lower(),det,SUCCCOLS); savexy("1061",se,sf.lower(),det,s); succs.append(s)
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
            r=dict(sample=sample,prog="1061",quad_id=quad_id,pred_filt=pred_filtU,filt=pred_filtU,det=det,x=float(px[s]),y=float(py[s]),
                ra=float(pred["ra"][ci]),dec=float(pred["dec"][ci]),kron=float(pk[s]),psf_flux=float(pred["psf_flux"][ci]),
                pred_aper02=float(pred["aper02_flux"][ci]),pred_aper04=float(pred["aper04_flux"][ci]),ab=float(ab[ci]),ab_bin=f"{lo}-{hi}" if lo>-90 else "<15",
                sat=bool(int(pred["image_flags"][ci])&2),image_flags=int(pred["image_flags"][ci]),
                contam1=bool(c1[s]),contam_mid1=bool(cm1[s]),contam_mid2=bool(cm2[s]),exptime_pred=float(exptime_pred))
            for L,(se,sf) in enumerate(succ_list,1):
                r[f"succ{L}_exp"]=se; r[f"succ{L}_filt"]=sf; r[f"dt{L}_min"]=float(dts[L-1]); r[f"shift{L}_arcsec"]=float(shifts[L-1])
            r.update(succ1_dist=float(info1["dist"][s]),succ1_aper02=float(info1["aper02"][s]),succ1_aper04=float(info1["aper04"][s]),succ1_aper04_err=float(info1["err"][s]),succ1_ra=float(info1["ra"][s]),succ1_dec=float(info1["dec"][s]))
            rows.append(r)
    return rows
# ---------- 1061 exposure list ----------
E=pd.read_csv(ROOT+"/data/index/exposures_1061.csv")
E=E.sort_values("mjd_mid").reset_index(drop=True)
def hdr_shift(i,j):
    return float(np.hypot((E.ra_ref[j]-E.ra_ref[i])*np.cos(np.radians(E.dec_ref[i])),(E.dec_ref[j]-E.dec_ref[i]))*3600)
E["dtprev_min"]=(E.mjd_mid.diff()*1440)
E["dcprev"]=[0.0]+[hdr_shift(i-1,i) for i in range(1,len(E))]
IMAGING=["F213","F062","F106","F158","F146"]
def quad_row(sample,qid,i,dets):
    exps=[str(E.exp[i+k]) for k in range(4)]; filts=[str(E.filt[i+k]) for k in range(4)]
    dts=[float((E.mjd_mid[i+k]-E.mjd_mid[i])*1440) for k in (1,265,3)] if False else [float((E.mjd_mid[i+k]-E.mjd_mid[i])*1440) for k in (1,2,3)]
    shs=[hdr_shift(i,i+k) for k in (1,2,3)]
    return dict(sample=sample,prog="1061",quad_id=qid,pred_filt=filts[0],filt=filts[0],pred_exp=exps[0],succ1_exp=exps[1],succ2_exp=exps[2],succ3_exp=exps[3],
        succ1_filt=filts[1],succ2_filt=filts[2],succ3_filt=filts[3],dets=",".join(map(str,dets)),
        dt1_min=dts[0],dt2_min=dts[1],dt3_min=dts[2],shift1_arcsec=shs[0],shift2_arcsec=shs[1],shift3_arcsec=shs[2],
        exptime_pred=float(E.exptime[i]),exptime_succ1=float(E.exptime[i+1]),date=str(E.start[i])[:10],start=str(E.start[i]))
targets=[]; quads=[]
# Sample A
A_accepted=[]
for filt in IMAGING:
    qual=[]
    for i in range(len(E)-3):
        if not (str(E.filt[i])==filt and str(E.filt[i+1])==filt and str(E.filt[i+2])==filt and str(E.filt[i+3])==filt): continue
        if max(abs(E.exptime[i+k]-E.exptime[i]) for k in (1,2,3))>0.02*E.exptime[i]: continue
        if not all(0<E.dtprev_min[i+k]<15 for k in (1,2,3)): continue
        if not (hdr_shift(i,i+1)>60): continue
        qual.append(i)
    greedy=[]; last=-10
    for i in qual:
        if i>=last+4: greedy.append(i); last=i
    picks=sorted(set([greedy[0],greedy[-1]])) if greedy else []
    print(f"SampleA {filt} qual={len(qual)} greedy={len(greedy)} picks={picks}",flush=True)
    A_accepted += [(filt,i) for i in picks]
for qi,(filt,i) in enumerate(A_accepted):
    gate()
    dets=list(range(1,7)) if qi%3==0 else (list(range(7,13)) if qi%3==1 else list(range(13,19)))
    qid=f"A{qi}"; qr=quad_row("A",qid,i,dets); quads.append(qr)
    succ_list=[(qr["succ1_exp"],qr["succ1_filt"]),(qr["succ2_exp"],qr["succ2_filt"]),(qr["succ3_exp"],qr["succ3_filt"])]
    dts=[qr["dt1_min"],qr["dt2_min"],qr["dt3_min"]]; shs=[qr["shift1_arcsec"],qr["shift2_arcsec"],qr["shift3_arcsec"]]
    for det in dets:
        rows=select_targets("A",qid,filt,det,qr["pred_exp"],succ_list,dts,shs,float(E.exptime[i]),10)
        targets+=rows
        print(f"{qid} {filt} wfi{det:02d} targets {len(rows)} load {load1()}",flush=True)
# Sample B
B_idx=[]
for i in range(len(E)-3):
    if str(E.filt[i])==str(E.filt[i+1]): continue
    if str(E.filt[i]) not in IMAGING or str(E.filt[i+1]) not in IMAGING: continue
    if not (str(E.filt[i+2])==str(E.filt[i+1]) and str(E.filt[i+3])==str(E.filt[i+1])): continue
    if not (0<E.dtprev_min[i+1]<15): continue
    if not (hdr_shift(i,i+1)>60): continue
    B_idx.append(i)
print("SampleB transitions idx",B_idx,[(str(E.filt[i]),str(E.filt[i+1])) for i in B_idx],flush=True)
for bi,i in enumerate(B_idx):
    gate()
    dets=list(range(1,19)); qid=f"B{bi}"; qr=quad_row("B",qid,i,dets); quads.append(qr)
    succ_list=[(qr["succ1_exp"],qr["succ1_filt"]),(qr["succ2_exp"],qr["succ2_filt"]),(qr["succ3_exp"],qr["succ3_filt"])]
    dts=[qr["dt1_min"],qr["dt2_min"],qr["dt3_min"]]; shs=[qr["shift1_arcsec"],qr["shift2_arcsec"],qr["shift3_arcsec"]]
    for det in dets:
        rows=select_targets("B",qid,str(E.filt[i]),det,qr["pred_exp"],succ_list,dts,shs,float(E.exptime[i]),5)
        targets+=rows
        print(f"{qid} {E.filt[i]}->{E.filt[i+1]} wfi{det:02d} targets {len(rows)} load {load1()}",flush=True)
pd.DataFrame(quads).to_csv(W+"quads.csv",index=False)
T=pd.DataFrame(targets); T.to_csv(W+"targets.csv",index=False)
print("TOTAL targets",len(T),flush=True)
print(T.groupby(["sample","pred_filt"]).size().to_string() if len(T) else "none",flush=True)
print("DONE select",flush=True)
