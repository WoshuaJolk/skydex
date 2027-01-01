import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import sys, time, csv, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import ndimage
from calio import read_cal

OUT="work/muse_edfhotpixels"
EXPS=[  # frozen RULES E1..E6 (program 1062 EDFS, F158 306.75962 s)
 ("E1","1062","F158","2026-09-29","r0106201001001005001_0001"),
 ("E2","1062","F158","2026-09-29","r0106201001001005002_0001"),
 ("E3","1062","F158","2026-09-29","r0106201002001005001_0001"),
 ("E4","1062","F158","2026-10-11","r0106202001001005001_0001"),
 ("E5","1062","F158","2026-10-11","r0106202001001005002_0001"),
 ("E6","1062","F158","2026-10-11","r0106202002001005001_0001"),
]
SECFILT=[("1062","F062","r0106201001001001001_0001")]
SECD=[1,4,7,10,13,16]
BITS=[1,4,32,128,2048,4096]

def gate():
    waits=0
    while True:
        load=float(open("/proc/loadavg").read().split()[0])
        if load<27: return waits,load
        waits+=1; time.sleep(20)

def neigh_max(d):
    p=np.pad(d,1,mode="edge")
    return np.maximum.reduce([p[:-2,:-2],p[:-2,1:-1],p[:-2,2:],p[1:-1,:-2],p[1:-1,2:],p[2:,:-2],p[2:,1:-1],p[2:,2:]])

def seed_list(data,err,sigmin=5.0):
    # Inherited A2 fix: scipy filters propagate NaN; fill non-finite data/err with finite medians for filter arithmetic only.
    # Candidate valid mask below still uses ORIGINAL finite data/err, so filled pixels are never seeds themselves.
    _valid0=np.isfinite(data)&np.isfinite(err)&(err>0)
    fin=np.isfinite(data); data=np.where(fin,data,float(np.nanmedian(data)) if fin.any() else 0.0).astype(np.float32)
    efin=np.isfinite(err)&(err>0); err=np.where(efin,err,float(np.nanmedian(err[efin])) if efin.any() else 1.0).astype(np.float32)
    med=ndimage.median_filter(data,size=3,mode="nearest")
    exc=data-med
    with np.errstate(divide="ignore",invalid="ignore"):
        sig=np.where(err>0,exc/np.where(err>0,err,1),0).astype(np.float32)
    mx=ndimage.maximum_filter(data,size=3,mode="nearest")
    nmax=neigh_max(data)
    s3=ndimage.uniform_filter(exc,size=3,mode="nearest")*9.0
    valid=_valid0
    mask=valid&(data>=mx)&(sig>=sigmin)&(exc>0)&(((nmax-med)/np.where(exc>0,exc,1))<=0.35)&((s3/np.where(exc>0,exc,1))<=1.90)
    mask[:2,:]=False; mask[-2:,:]=False; mask[:,:2]=False; mask[:,-2:]=False
    y,x=np.nonzero(mask)
    return y.astype(np.int32),x.astype(np.int32),sig[y,x].astype(np.float32),exc[y,x].astype(np.float32),int(valid[2:-2,2:-2].sum())

def planted_proof(data,err):
    _d=np.where(np.isfinite(data),data,float(np.nanmedian(data))).astype(np.float32)
    _e=np.where(np.isfinite(err)&(err>0),err,float(np.nanmedian(err[np.isfinite(err)&(err>0)]))).astype(np.float32)
    med=ndimage.median_filter(_d,size=3,mode="nearest"); exc=_d-med
    sig=np.where(_e>0,exc/np.where(_e>0,_e,1),0)
    cand=[]
    for yy in range(200,3800,300):
        for xx in range(200,3800,300):
            if abs(sig[yy,xx])<2 and np.max(np.abs(exc[yy-3:yy+4,xx-3:xx+4]))<3*np.median(_e[yy-3:yy+4,xx-3:xx+4]):
                cand.append((yy,xx))
    cand=cand[:30]
    rows=[]
    mod=data.copy()
    kinds=[]
    for i,(yy,xx) in enumerate(cand):
        s=[12,20,40][i%3]; mod[yy,xx]+=s*float(_e[yy,xx]); kinds.append(("single",s,yy,xx))
    for j,(yy,xx) in enumerate(cand[:10]):
        s=20; pat=np.array([[0.25,0.5,0.25],[0.5,1.0,0.5],[0.25,0.5,0.25]],dtype=np.float32)
        yy2=min(yy+1000,4080); xx2=min(xx+1000,4080)
        mod[yy2-1:yy2+2,xx2-1:xx2+2]+=pat*s*float(_e[yy2,xx2]); kinds.append(("psf3x3",s,yy2,xx2))
    y,x,sg,ex,_=seed_list(mod,err,sigmin=10.0)
    got=set(zip(y.tolist(),x.tolist()))
    for kind,s,yy,xx in kinds: rows.append(dict(kind=kind,sig_in=s,y=int(yy),x=int(xx),recovered=bool((yy,xx) in got)))
    with open(f"{OUT}/planted.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print("planted:",rows,flush=True)
    return rows

def main():
    os.makedirs(f"{OUT}/seeds",exist_ok=True); os.makedirs(f"{OUT}/dq",exist_ok=True)
    done_log=f"{OUT}/census_log.csv"
    jobs=[]
    for det in range(1,19):
        for eid,prog,filt,date,exp in EXPS: jobs.append((eid,prog,filt,exp,det))
    for prog,filt,exp in SECFILT:
        for det in SECD: jobs.append(("SF",prog,filt,exp,det))
    planted_done=False
    dq_counts={}; cur_det=None
    logf=open(done_log,"a",newline=""); w=csv.writer(logf)
    if logf.tell()==0: w.writerow(["tag","prog","filt","exp","det","nloose","nseed10","ninv10","nvalid","dq_counts_json","gate_waits","load_at_launch","seconds"])
    for tag,prog,filt,exp,det in jobs:
        if det!=cur_det:
            if cur_det is not None and cur_det in dq_counts:
                b=dq_counts.pop(cur_det)
                np.savez_compressed(f"{OUT}/dq/dqstatic_wfi{cur_det:02d}.npz",static_dnu=b[1]>=5,static_hot=b[2048]>=5,static_warm=b[4096]>=5,cnt_dnu=b[1],cnt_hot=b[2048],cnt_warm=b[4096])
            cur_det=det
            _f=f"{OUT}/dq/dqstatic_wfi{det:02d}.npz"
            if os.path.exists(_f):
                _z=np.load(_f); dq_counts[det]={1:_z["cnt_dnu"].astype(np.uint8),2048:_z["cnt_hot"].astype(np.uint8),4096:_z["cnt_warm"].astype(np.uint8)}
            else:
                dq_counts[det]={b:np.zeros((4088,4088),dtype=np.uint8) for b in (1,2048,4096)}
        out=f"{OUT}/seeds/{tag}_{exp}_wfi{det:02d}.npz"
        if os.path.exists(out):
            print("skip",out,flush=True); continue
        waits,load=gate(); t0=time.time()
        key=f"roman/public/{prog}/L2/{exp}_wfi{det:02d}_{filt.lower()}_cal.asdf"
        a,meta=read_cal(key,names=("data","dq","err"),nchunk=3)
        assert meta["detector"]==f"WFI{det:02d}" and meta["element"]==filt, (key,meta["detector"],meta["element"])
        data=np.asarray(a["data"],dtype=np.float32); err=np.asarray(a["err"],dtype=np.float32); dq=np.asarray(a["dq"])
        if not planted_done:
            planted_proof(data,err); planted_done=True
        y,x,sg,ex,nvalid=seed_list(data,err,sigmin=5.0)
        yi,xi,sgi,exi,_=seed_list(-data,err,sigmin=5.0)
        dq_at=dq[y,x].astype(np.uint32)
        np.savez_compressed(out,y=y,x=x,sig=sg,exc=ex,dq=dq_at,yi=yi,xi=xi,sigi=sgi,exci=exi,dqi=dq[yi,xi].astype(np.uint32) if len(yi) else np.zeros(0,dtype=np.uint32))
        if tag!="SF":
            for b in dq_counts[det]: dq_counts[det][b]+=(dq&b)!=0
            _b=dq_counts[det]; np.savez_compressed(f"{OUT}/dq/dqstatic_wfi{det:02d}.npz",static_dnu=_b[1]>=5,static_hot=_b[2048]>=5,static_warm=_b[4096]>=5,cnt_dnu=_b[1],cnt_hot=_b[2048],cnt_warm=_b[4096])
            if tag in ("E1","E6"):
                np.savez_compressed(f"{OUT}/dq/mask_{tag}_wfi{det:02d}.npz",hot=(dq&2048)!=0,warm=(dq&4096)!=0,dnu=(dq&1)!=0)
        counts={str(b):int(((dq&b)!=0).sum()) for b in BITS}; counts["any"]=int((dq!=0).sum()); counts["nuniq"]=-1
        w.writerow([tag,prog,filt,exp,det,len(y),int((sg>=10).sum()),int((sgi>=10).sum()),nvalid,json.dumps(counts),waits,load,round(time.time()-t0,1)]); logf.flush()
        print(tag,exp,det,len(y),int((sg>=10).sum()),"load",load,"wait",waits,"s",round(time.time()-t0,1),flush=True)
        del a,data,err,dq
    if cur_det is not None and cur_det in dq_counts:
        b=dq_counts[cur_det]
        np.savez_compressed(f"{OUT}/dq/dqstatic_wfi{cur_det:02d}.npz",static_dnu=b[1]>=5,static_hot=b[2048]>=5,static_warm=b[4096]>=5,cnt_dnu=b[1],cnt_hot=b[2048],cnt_warm=b[4096])
    logf.close()
if __name__=="__main__": main()
