import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, math, csv
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catread import read_remote_parquet_columns
ROOT="the project root"; W=ROOT+"/work/muse_lmcpersistence/"; os.makedirs(W+"catxy", exist_ok=True)
rng=np.random.default_rng(20261213)
def load1():
    return open("/proc/loadavg").read().split()[0]
def gate():
    while float(load1())>=40.0:
        print("GATE WAIT load",load1(),flush=True); time.sleep(15)
# sizes for needed keys
SIZES={}
for line in open(ROOT+"/data/index/keys.tsv"):
    if (line.startswith("roman/public/1006/L4/r0100601") or line.startswith("roman/public/1018/L4/r01018")) and "_cat.parquet" in line and "_p_v" not in line:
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
# ---------- 1006 quadruples ----------
E=pd.read_csv(ROOT+"/work/transients/followup/CT1_third_roman_visits.csv")
E=E[E.prog.astype(str)=="1006"].sort_values("mjd_mid").reset_index(drop=True)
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
print("1006 qual quads",len(qual),flush=True)
def greedy(order,accepted,perfilter,total_target):
    last=-10; out=[]
    for i in order:
        f=str(E.filt[i])
        if perfiler_round_check(f,perfilter): continue
        if any(abs(i-a)<4 for a in accepted+out): continue
        out.append(i); perfilter[f]=perfilter.get(f,0)+1
        if len(accepted)+len(out)>=total_target: break
    return out
def perfiler_round_check(f,perfilter):
    return perfilter.get(f,0)>=2
accepted=[]; perf={}
# round 1: earliest per filter
for i in qual:
    f=str(E.filt[i])
    if f in perf: continue
    if any(abs(i-a)<4 for a in accepted): continue
    accepted.append(i); perf[f]=1
# round 2: second per filter in time order up to total 12
for i in qual:
    if len(accepted)>=12: break
    f=str(E.filt[i])
    if perf.get(f,0)>=2: continue
    if any(abs(i-a)<4 for a in accepted): continue
    accepted.append(i); perf[f]=perf.get(f,0)+1
accepted=sorted(accepted)
print("1006 accepted quad indices",accepted,"filters",[str(E.filt[i]) for i in accepted],flush=True)
targets=[]; quads=[]
for qi,i in enumerate(accepted):
    gate()
    dets=list(range(1,7)) if qi%3==0 else (list(range(7,13)) if qi%3==1 else list(range(13,19)))
    exps=[str(E.exp[i+k]) for k in range(4)]; filt=str(E.filt[i])
    dts=[float(E.dtprev[i+1]),float(E.dtprev[i+1]+E.dtprev[i+2]),float(E.dtprev[i+1]+E.dtprev[i+2]+E.dtprev[i+3])]
    quads.append(dict(sample="A",prog="1006",quad_id=f"A{qi}",filt=filt,pred_exp=exps[0],succ1_exp=exps[1],succ2_exp=exps[2],succ3_exp=exps[3],dets=",".join(map(str,dets)),dt1_min=dts[0],dt2_min=dts[1],dt3_min=dts[2],exptime=float(E.exptime[i]),date=str(E.start[i])[:10],start=str(E.start[i])))
    for det in dets:
        base=dict(quad_id=f"A{qi}")
        rows=select_targets("A","1006",f"A{qi}",filt,det,exps[0],exps[1:],dts,float(E.exptime[i]),10,base)
        targets+=rows
        print(f"A{qi} {filt} wfi{det:02d} targets {len(rows)} load {load1()}",flush=True)
# ---------- 1018 B samples ----------
E18=pd.read_csv(ROOT+"/data/index/exposures_1018.csv").sort_values("mjd_mid").reset_index(drop=True)
def find18(exp): return E18[E18.exp==exp].iloc[0]
b1p="r0101801003001001216_0001"; b1s="r0101801004001001001_0001"; b2s="r0101802001001001001_0001"
r=find18(b1p); rs=find18(b1s); r2=find18(b2s)
dt_b1=(rs.mjd_mid-r.mjd_mid)*1440; dt_b2=(r2.mjd_mid-rs.mjd_mid)*1440
quads.append(dict(sample="B1",prog="1018",quad_id="B1",filt="f146",pred_exp=b1p,succ1_exp=b1s,succ2_exp="",succ3_exp="",dets=",".join(map(str,range(1,19))),dt1_min=dt_b1,dt2_min=np.nan,dt3_min=np.nan,exptime=float(r.exptime),date=str(r.start)[:10],start=str(r.start)))
quads.append(dict(sample="B2",prog="1018",quad_id="B2",filt="f146",pred_exp=b1s,succ1_exp=b2s,succ2_exp="",succ3_exp="",dets=",".join(map(str,range(1,19))),dt1_min=dt_b2,dt2_min=np.nan,dt3_min=np.nan,exptime=float(rs.exptime),date=str(rs.start)[:10],start=str(rs.start)))
for det in range(1,19):
    gate()
    rows=select_targets("B1","1018","B1","f146",det,b1p,[b1s,"",""],[dt_b1,None,None],float(r.exptime),5,dict(quad_id="B1"))
    targets+=rows; print(f"B1 wfi{det:02d} targets {len(rows)} load {load1()}",flush=True)
for det in range(1,19):
    gate()
    rows=select_targets("B2","1018","B2","f146",det,b1s,[b2s,"",""],[dt_b2,None,None],float(rs.exptime),5,dict(quad_id="B2"))
    targets+=rows; print(f"B2 wfi{det:02d} targets {len(rows)} load {load1()}",flush=True)
pd.DataFrame(quads).to_csv(W+"quads.csv",index=False)
T=pd.DataFrame(targets); T.to_csv(W+"targets.csv",index=False)
print("TOTAL targets",len(T),flush=True)
# ---------- B3 drift ----------
seg=E18[E18.exp.str.startswith("r0101801003")].sort_values("mjd_mid").reset_index(drop=True)
idxs=[0,21,43,86,129,172,215]
drift=[]
for det in (1,9,18):
    gate()
    ref=readcat("1018",str(seg.exp[0]),"f146",det,PREDCOLS)
    ra0=ref["ra"].astype(float); dec0=ref["dec"].astype(float); kron0=ref["kron_flux"].astype(float)
    ok=np.isfinite(ra0)&np.isfinite(dec0)&np.isfinite(kron0)&(kron0>10**((31.4-20)/2.5))&np.isfinite(ref["x_psf"])&np.isfinite(ref["y_psf"])
    ii=np.where(ok)[0]
    cosd=math.cos(math.radians(float(np.median(dec0[ii]))))
    tree0=None
    for ix in idxs[1:]:
        e=readcat("1018",str(seg.exp[ix]),"f146",det,PREDCOLS)
        ra=e["ra"].astype(float); dec=e["dec"].astype(float)
        ok2=np.isfinite(ra)&np.isfinite(dec)&np.isfinite(e["x_psf"])&np.isfinite(e["y_psf"])
        jj=np.where(ok2)[0]
        tr=cKDTree(np.c_[ra[jj]*cosd,dec[jj]])
        d,j=tr.query(np.c_[ra0[ii]*cosd,dec0[ii]],distance_upper_bound=0.3/3600.0)
        hit=np.isfinite(d)
        dx=e["x_psf"][jj[j[hit]]].astype(float)-ref["x_psf"][ii[hit]].astype(float)
        dy=e["y_psf"][jj[j[hit]]].astype(float)-ref["y_psf"][ii[hit]].astype(float)
        lagmin=float((seg.mjd_mid[ix]-seg.mjd_mid[0])*1440)
        drift.append(dict(det=det,exp=str(seg.exp[ix]),lag_exp=int(ix),lag_min=lagmin,nmatch=int(hit.sum()),med_dx=float(np.median(dx)),med_dy=float(np.median(dy)),med_absdisp=float(np.median(np.hypot(dx,dy))),p84_absdisp=float(np.percentile(np.hypot(dx,dy),84))))
        print("B3",det,ix,hit.sum(),drift[-1]["med_absdisp"],flush=True)
pd.DataFrame(drift).to_csv(W+"drift1018.csv",index=False)
print("DONE select",flush=True)
