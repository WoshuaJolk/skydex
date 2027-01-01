import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, csv, warnings; warnings.filterwarnings("ignore")
import numpy as np, asdf
sys.path.insert(0,"code"); sys.path.insert(0,"code/muse_kepcosmic")
from s3util import get
import detect_fast as dm
def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception:
        import subprocess; return float(subprocess.check_output(["sysctl","-n","vm.loadavg"]).decode().split()[1])
def pack(cl):
    if not cl: return dict(y=np.array([],int),x=np.array([],int),npix=np.array([],int),sigN=np.array([]),sigB=np.array([]),nmr=np.array([]),s3=np.array([]),s5=np.array([]),dq_peak=np.array([],int),dq_any_jump=np.array([],int),pix_y=np.array([],int),pix_x=np.array([],int),pix_start=np.array([0],int))
    ys=[];xs=[];starts=[0]
    for c in cl: ys+=c["ys"]; xs+=c["xs"]; starts.append(len(ys))
    return dict(y=np.array([c["y"] for c in cl]),x=np.array([c["x"] for c in cl]),npix=np.array([c["npix"] for c in cl]),
      sigN=np.array([c["sigN"] for c in cl]),sigB=np.array([c["sigB"] for c in cl]),nmr=np.array([c["neigh_max_ratio"] for c in cl]),
      s3=np.array([c["sum3_ratio"] for c in cl]),s5=np.array([c["sum5_ratio"] for c in cl]),dq_peak=np.array([c["dq_peak"] for c in cl]),
      dq_any_jump=np.array([c["dq_any_jump"] for c in cl]),pix_y=np.array(ys,int),pix_x=np.array(xs,int),pix_start=np.array(starts,int))
def fetch(exp,d):
    key=f"roman/public/1087/L2/{exp}_wfi{d:02d}_f146_cal.asdf"
    url="https://stpubdata.s3.amazonaws.com/"+key
    try:
        with asdf.open(url) as af:
            r=af.tree["roman"]; sci=np.asarray(r["data"],dtype=np.float32); err=np.asarray(r["err"],dtype=np.float32); dq=np.asarray(r["dq"])
            exptime=float(r["meta"]["exposure"]["effective_exposure_time"])
        return sci,err,dq,exptime,"remote"
    except Exception as e:
        print("remote failed",key,type(e).__name__,str(e)[:200],"fallback full download",flush=True)
        dest="work/muse_kepcosmic/cal/tmp.asdf"
        if os.path.exists(dest): os.remove(dest)
        get(key,dest)
        with asdf.open(dest,memmap=True) as af:
            r=af.tree["roman"]; sci=np.asarray(r["data"],dtype=np.float32); err=np.asarray(r["err"],dtype=np.float32); dq=np.asarray(r["dq"])
            exptime=float(r["meta"]["exposure"]["effective_exposure_time"])
        os.remove(dest); return sci,err,dq,exptime,"full"
def main():
    rows=list(csv.DictReader(open("work/muse_kepcosmic/main_sample.csv")))
    todo=[]
    for r in rows:
        for d in range(1,19): todo.append((r["exp"],d,r["start"][:10],r["exptime"]))
    sel=sys.argv[1] if len(sys.argv)>1 else "all"
    for (exp,d,date,exptime_csv) in todo:
        out=f"work/muse_kepcosmic/chunks/{exp}_wfi{d:02d}.npz"
        if os.path.exists(out): print("skip",out,flush=True); continue
        L=load1()
        if L>=40: print("GATE load>=40",L,"exit3",flush=True); sys.exit(3)
        t0=time.time(); sci,err,dq,exptime,mode=fetch(exp,d); tdl=time.time()-t0
        t1=time.time(); both=dm.detect_both(sci,err,dq); tp=time.time()-t1
        hw_y,hw_x=np.nonzero(((dq.astype(np.uint64)&(2048|4096))!=0)&np.isfinite(sci)&np.isfinite(err))
        dn_y,dn_x=np.nonzero(((dq.astype(np.uint64)&1)!=0)&np.isfinite(sci)&np.isfinite(err))
        data=dict(prog="1087",exp=exp,det=d,filt="F146",date=date,exptime=exptime,valid_count=both["valid_count"],mode=mode,
          n_real=len(both["real"]),n_inv=len(both["inv"]),dl_sec=tdl,parse_sec=tp,
          seed_y=both["seed_y"],seed_x=both["seed_x"],hw_y=hw_y.astype(np.int32),hw_x=hw_x.astype(np.int32),
          dn_y=dn_y.astype(np.int32),dn_x=dn_x.astype(np.int32))
        del sci,err,dq
        for pre,cl in [("r",both["real"]),("i",both["inv"])]:
            pk=pack(cl)
            for k,v in pk.items(): data[pre+"_"+k]=v
        np.savez_compressed(out,**data)
        print(f"done {exp} wfi{d:02d} real={data['n_real']} inv={data['n_inv']} fetch={tdl:.0f}s({mode}) detect={tp:.0f}s load={load1():.1f}",flush=True)
    print("CENSUS COMPLETE",flush=True)
if __name__=="__main__": main()
