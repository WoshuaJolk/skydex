import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_bulgehotpixels")+os.sep
sys.path.insert(0, os.path.join(ROOT,"code")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import detect_fast as dm
from calio import read_cal
def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])
def gate_before_file():
    # RULES: wait while load>=40; never start a detector-exposure at >=48
    # (exit 3 resumable; chunks already saved are skipped on rerun).
    while True:
        L=load1()
        if L>=48.0: raise SystemExit(f"GATE load>=48 ({L:.1f}): exit 3 resumable")
        if L<40.0: return
        print("GATE WAIT load",round(L,1),flush=True); time.sleep(30)
def pack(cl):
    if not cl: return dict(y=np.array([],int),x=np.array([],int),npix=np.array([],int),sigN=np.array([]),sigB=np.array([]),nmr=np.array([]),s3=np.array([]),s5=np.array([]),dq_peak=np.array([],int),dq_any_jump=np.array([],int),pix_y=np.array([],int),pix_x=np.array([],int),pix_start=np.array([0],int))
    ys=[];xs=[];starts=[0]
    for c in cl: ys+=c["ys"]; xs+=c["xs"]; starts.append(len(ys))
    return dict(y=np.array([c["y"] for c in cl]),x=np.array([c["x"] for c in cl]),npix=np.array([c["npix"] for c in cl]),
      sigN=np.array([c["sigN"] for c in cl]),sigB=np.array([c["sigB"] for c in cl]),nmr=np.array([c["neigh_max_ratio"] for c in cl]),
      s3=np.array([c["sum3_ratio"] for c in cl]),s5=np.array([c["sum5_ratio"] for c in cl]),dq_peak=np.array([c["dq_peak"] for c in cl]),
      dq_any_jump=np.array([c["dq_any_jump"] for c in cl]),pix_y=np.array(ys,int),pix_x=np.array(xs,int),pix_start=np.array(starts,int))
def main():
    S=pd.read_csv(W+"sample.csv")
    os.makedirs(W+"chunks",exist_ok=True)
    ndone=0; ntot=0; nnew=0; batch=int(os.environ.get("CENSUS_BATCH","0"))
    for d in range(1,19):
        if batch and nnew>=batch: break
        for _,r in S.iterrows():
            exp=str(r["exp"]); sf=int(r["sf"]); ntot+=1
            out=f"{W}chunks/{exp}_wfi{d:02d}.npz"
            if os.path.exists(out): print("skip",out,flush=True); ndone+=1; continue
            gate_before_file()
            key=f"roman/public/1054/L2/{exp}_wfi{d:02d}_f146_cal.asdf"
            t0=time.time(); arr,meta=read_cal(key,names=("data","dq","err")); tdl=time.time()-t0
            sci=np.asarray(arr["data"],dtype=np.float32); err=np.asarray(arr["err"],dtype=np.float32); dq=np.asarray(arr["dq"])
            t1=time.time(); both=dm.detect_both(sci,err,dq); tp=time.time()-t1
            dq64=dq.astype(np.uint64)
            def pos(mask):
                yy,xx=np.nonzero(mask & np.isfinite(sci) & np.isfinite(err)); return yy.astype(np.int32),xx.astype(np.int32)
            hw_y,hw_x=pos((dq64&(2048|4096))!=0)          # HOT|WARM
            dn_y,dn_x=pos((dq64&1)!=0)                     # DO_NOT_USE
            jm_y,jm_x=pos((dq64&4)!=0)                     # JUMP_DET
            data=dict(prog="1054",exp=exp,det=d,sf=sf,filt="f146",date=str(r["start"])[:10],start=str(r["start"]),
                      exptime=float(r["exptime"]),detector_meta=str(meta.get("detector","")),valid_count=both["valid_count"],
                      n_real=len(both["real"]),n_inv=len(both["inv"]),dl_sec=tdl,parse_sec=tp,
                      seed_y=both["seed_y"],seed_x=both["seed_x"],
                      sharpseed_y=both["sharpseed_y"],sharpseed_x=both["sharpseed_x"],
                      invsharpseed_y=both["invsharpseed_y"],invsharpseed_x=both["invsharpseed_x"],
                      hw_y=hw_y,hw_x=hw_x,dn_y=dn_y,dn_x=dn_x,jm_y=jm_y,jm_x=jm_x)
            del sci,err,dq,dq64,arr
            for pre_,cl in [("r",both["real"]),("i",both["inv"])]:
                pk=pack(cl)
                for k,v in pk.items(): data[pre_+"_"+k]=v
            np.savez_compressed(out,**data); ndone+=1
            print(f"done {ndone}/{ntot} {exp} wfi{d:02d} sf{sf} real={data['n_real']} inv={data['n_inv']} sharpseed={len(data['sharpseed_y'])} fetch={tdl:.0f}s detect={tp:.0f}s load={load1():.1f}",flush=True)
            del both,data; nnew+=1
            if batch and nnew>=batch: print("BATCH LIMIT reached, resumable",flush=True); break
    print("CENSUS COMPLETE",ndone,flush=True)
if __name__=="__main__": main()
