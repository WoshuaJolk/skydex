import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, warnings, csv; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_bulgehotpixels")+os.sep
sys.path.insert(0, os.path.join(ROOT,"code")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import detect_fast as dm
from calio import read_cal
def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])
def gate():
    while load1()>=40.0:
        if load1()>=48.0: raise SystemExit("GATE load>=48 exit 3")
        print("GATE WAIT",load1(),flush=True); time.sleep(30)
def moffat_stamp(amp):
    yy,xx=np.mgrid[-3:4,-3:4]; fwhm=1.7; alpha=fwhm/2.3548/np.sqrt(2**(1/2.5)-1)
    s=(1+(yy**2+xx**2)/alpha**2)**(-2.5); return amp*s/s.max()
def main():
    S=pd.read_csv(W+"sample.csv").sort_values("sf")
    det=1; rng=np.random.default_rng(20261214)
    gate()
    # substrate: the 6 primary wfi01 images (refetched by range reads)
    imgs=[]
    for _,r in S.iterrows():
        key=f"roman/public/1054/L2/{r['exp']}_wfi{det:02d}_f146_cal.asdf"
        arr,meta=read_cal(key,names=("data","dq","err"))
        imgs.append((np.asarray(arr["data"],dtype=np.float64),np.asarray(arr["err"],dtype=np.float64),np.asarray(arr["dq"])))
        print("substrate",r["exp"],"load",round(load1(),1),flush=True)
    # Amendment A2 (2026-12-13, kurn rerun): positions must be quiet in ALL
    # 6 substrate exposures, including their 5x5 neighbourhoods. V1 chose
    # positions quiet only on the sf2 substrate; a diagnostic on that
    # substrate showed neighbour-max ratios >0.35 at most sig40 plants
    # (neighbouring star pixels brighter than the planted spike in bulge
    # images), so v1 recovery was ~0 and is kept as planted_v1.csv.
    # Amendment A4 (2026-12-13, kurn): A2's all-6 quiet+5x5 criteria found
    # 0 positions in 4M random tries (assert failed, chain stopped).
    # V3: vectorized neighbour-excess score across all 6 substrates --
    # no 3x3 neighbour brighter than centre+3*ERR in any exposure, centre
    # below median+20*ERR in every exposure, no HOT/WARM at centre in any
    # exposure, 7x7 finite. Candidates ordered by score, seeded shuffle
    # within the pool, greedy >14 px separation.
    score=np.full((4088,4088),1e9); okm=np.ones((4088,4088),bool)
    for (s,e,q) in imgs:
        md=np.nanmedian(s)
        mx=np.full_like(s,-1e30)
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                if dy==0 and dx==0: continue
                sh=np.roll(np.roll(s,dy,axis=0),dx,axis=1); mx=np.maximum(mx,sh)
        with np.errstate(invalid="ignore",divide="ignore"):
            ex=(mx-s)/e
        score=np.minimum(score,np.where(np.isfinite(ex),ex,1e9)) if False else np.maximum(score if score.max()<1e8 else np.full_like(score,-1e9), np.where(np.isfinite(ex),ex,-1e9))
        okm &= np.isfinite(s)&np.isfinite(e)&(e>0)&((q.astype(np.uint64)&(2048|4096))==0)
    okm[:7,:]=False; okm[-7:,:]=False; okm[:,:7]=False; okm[:,-7:]=False
    # Amendment A5 (2026-12-13, kurn): v3 (centre < median+20*ERR in all 6,
    # score<=3, separation >14) found only 127 candidate pixels in total
    # and 29 separated positions. V4 drops the centre-brightness cut (the
    # neighbour-excess score already controls the 3x3 neighbourhood),
    # uses separation >6 px (PSF stamps are 7x7, so >6 avoids overlap),
    # and adaptively takes the smallest score threshold in [3,5,8] that
    # yields 80 separated positions. Chosen threshold/max score logged.
    def pick(thr):
        pool=np.argwhere(okm&(score<=thr)); rng2=np.random.default_rng(20261214); rng2.shuffle(pool)
        occ=np.zeros((4088,4088),bool); out=[]
        for y,x in pool:
            if occ[max(0,y-6):y+7,max(0,x-6):x+7].any(): continue
            out.append((int(y),int(x))); occ[max(0,y-6):y+7,max(0,x-6):x+7]=True
            if len(out)>=80: break
        return out
    pos=[]
    for thr in (3.0,5.0,8.0):
        pos=pick(thr)
        print("planted v4 thr",thr,"pool",int((okm&(score<=thr)).sum()),"separated",len(pos),flush=True)
        if len(pos)>=80: break
    print("planted positions",len(pos),"max score among chosen",float(max(score[y,x] for y,x in pos)) if pos else None,flush=True)
    assert len(pos)==80, len(pos)
    # Amendment A6 (2026-12-13, kurn): ERR-scaled sig12/20/40 plants are
    # only ~4-16 counts in bulge images (ERR ~0.3-0.5 counts) and mostly
    # fail the 128-px block-background significance in crowded blocks
    # (diagnostic in chain log / RULES). Added static cells at sig100 and
    # sig300 (headline-like absolute excesses) on the same position sets;
    # original cells retained and reported unchanged.
    cells={"A_static_sig12":(pos[0:20],12,"static"),"A_static_sig20":(pos[20:40],20,"static"),"A_static_sig40":(pos[40:60],40,"static"),
           "B_single_sig20":(pos[20:40],20,"single"),"C_psf_static_sig20":(pos[60:80],20,"psf"),
           "E_static_sig100":(pos[20:40],100,"static"),"F_static_sig300":(pos[40:60],300,"static")}
    rows=[]
    # detect per cell on all 6 exposures; record sharp-seed hit per position
    hits={k:[] for k in cells}
    for (sci_b,err_b,dq_b) in imgs:
        pass
    for name,(ps,sig,kind) in cells.items():
        per_pos=np.zeros((6,len(ps)),bool)
        for ei,(sci0,err0,dq0) in enumerate(imgs):
            gate()
            sci=sci0.copy()
            for (y,x) in ps:
                a=sig*err0[y,x]
                if kind=="psf": sci[y-3:y+4,x-3:x+4]+=moffat_stamp(a)
                elif kind=="single":
                    if ei==0: sci[y,x]+=a
                else: sci[y,x]+=a
            out=dm.detect_both(sci.astype(np.float32),err0.astype(np.float32),dq0)
            ss=set(zip(out["sharpseed_y"].tolist(),out["sharpseed_x"].tolist()))
            cl=out["real"]
            for pi,(y,x) in enumerate(ps):
                hit=((y,x) in ss) or any(abs(c["y"]-y)<=1 and abs(c["x"]-x)<=1 for c in cl) if kind=="psf" else ((y,x) in ss)
                # for PSF arm count only exact sharp-seed logic below; recompute strictly:
                if kind=="psf": hit=any((yy,xx) in ss for yy in range(y-1,y+2) for xx in range(x-1,x+2))
                per_pos[ei,pi]=hit
            del sci,out
            print(name,"exp",ei,"hits",int(per_pos[ei].sum()),"/",len(ps),flush=True)
        nhit_exp=per_pos.sum(axis=0)
        n_static=int((nhit_exp>=3).sum()) if kind!="single" else int((nhit_exp>=3).sum())
        n_exact6=int((nhit_exp==6).sum())
        rows.append(dict(cell=name,kind=kind,sig=sig,n=len(ps),hits_per_exp=";".join(str(int(v)) for v in per_pos.sum(axis=1)),n_ge3of6=n_static,n_6of6=n_exact6))
        print(rows[-1],flush=True)
    # D pair arm separately (positions 0:20 are used by A12; use 20:40 with pair shape, distinct images)
    ps=pos[20:40]; per_pos=np.zeros((6,len(ps)),bool)
    for ei,(sci0,err0,dq0) in enumerate(imgs):
        gate(); sci=sci0.copy()
        for (y,x) in ps:
            a=20*err0[y,x]; sci[y,x]+=a; sci[y,x+1]+=0.8*a
        out=dm.detect_both(sci.astype(np.float32),err0.astype(np.float32),dq0)
        ss=set(zip(out["sharpseed_y"].tolist(),out["sharpseed_x"].tolist()))
        for pi,(y,x) in enumerate(ps): per_pos[ei,pi]=((y,x) in ss) or ((y,x+1) in ss)
        del sci,out; print("D_pair_h_static_sig20 exp",ei,int(per_pos[ei].sum()),flush=True)
    nhit_exp=per_pos.sum(axis=0)
    rows.append(dict(cell="D_pair_h_static_sig20",kind="pair",sig=20,n=len(ps),hits_per_exp=";".join(str(int(v)) for v in per_pos.sum(axis=1)),n_ge3of6=int((nhit_exp>=3).sum()),n_6of6=int((nhit_exp==6).sum())))
    with open(W+"planted.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print("PLANTED DONE",rows,flush=True)
if __name__=="__main__": main()
