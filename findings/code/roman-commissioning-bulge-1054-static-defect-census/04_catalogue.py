import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_bulgehotpixels")+os.sep
sys.path.insert(0, os.path.join(ROOT,"code")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s3util import get
def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])
def gate():
    while load1()>=40.0:
        if load1()>=48.0: raise SystemExit("GATE load>=48 exit 3")
        print("GATE WAIT",round(load1(),1),flush=True); time.sleep(30)
def main():
    S=pd.read_csv(W+"sample.csv")
    os.makedirs(W+"cat",exist_ok=True)
    # static maps per detector
    static={}
    for d in range(1,19):
        z=np.load(W+f"static_det{d:02d}.npz"); static[d]=(z["ss"]>=3)
    rows=[]; logs=[]
    import pyarrow.parquet as pq
    for _,r in S.iterrows():
        exp=str(r["exp"]); sf=int(r["sf"])
        for d in range(1,19):
            out=W+f"chunks/{exp}_wfi{d:02d}.npz"
            if not os.path.exists(out): logs.append(f"MISS chunk {exp} wfi{d:02d}"); continue
            cz=np.load(out)
            ss=set(zip(cz["sharpseed_y"].tolist(),cz["sharpseed_x"].tolist()))
            st=static[d]
            fence=[]
            # dilate static by 1 px for the within-1px test via shifts
            dil=st.copy()
            dil[1:,:]|=st[:-1,:]; dil[:-1,:]|=st[1:,:]; dil[:,1:]|=st[:,:-1]; dil[:,:-1]|=st[:,1:]
            key=f"roman/public/1054/L4/{exp}_wfi{d:02d}_f146_cat.parquet"
            dest=W+f"cat/{exp}_wfi{d:02d}.parquet"
            gate()
            try:
                if not os.path.exists(dest): get(key,dest)
                t=pq.read_table(dest,columns=["x_psf","y_psf","psf_flux","psf_flux_err"])
                df=t.to_pandas(); os.remove(dest)
            except Exception as e:
                logs.append(f"FAIL cat {exp} wfi{d:02d} {type(e).__name__} {str(e)[:120]}")
                if os.path.exists(dest): os.remove(dest)
                continue
            with np.errstate(divide="ignore",invalid="ignore"):
                snr=df["psf_flux"]/df["psf_flux_err"]; mag=31.4-2.5*np.log10(df["psf_flux"])
            m=(df["psf_flux"]>0)&(snr>50)&(mag>=17.5)&(mag<=21.0)&(df["x_psf"]>=20)&(df["x_psf"]<=4060)&(df["y_psf"]>=20)&(df["y_psf"]<=4060)
            q=df[m]; n=len(q)
            if n:
                xi=np.rint(q["x_psf"].to_numpy()).astype(int); yi=np.rint(q["y_psf"].to_numpy()).astype(int)
                near_ss=sum(1 for yy,xx in zip(yi,xi) if any((yy+dy,xx+dx) in ss for dy in(-1,0,1) for dx in(-1,0,1)))
                at_static=int(dil[yi,xi].sum())
            else: near_ss=0; at_static=0
            rows.append(dict(exp=exp,sf=sf,det=d,n_rows_total=int(len(df)),n_cat=n,n_near_sharpseed_1px=int(near_ss),n_near_static_1px=int(at_static)))
            logs.append(f"ok {exp} wfi{d:02d} rows={len(df)} cat={n} nearss={near_ss} nearstatic={at_static}")
            print(logs[-1],flush=True)
    C=pd.DataFrame(rows); C.to_csv(W+"catalogue_control.csv",index=False)
    open(W+"catalogue_log.txt","w").write("\n".join(logs)+"\n")
    if len(C):
        g=C.groupby("sf").sum(numeric_only=True)
        lines=["CATALOGUE CONTROL pooled: rows_cat={} near_sharpseed={} ({:.4f}) near_static={} ({:.5f})".format(int(C.n_cat.sum()),int(C.n_near_sharpseed_1px.sum()),C.n_near_sharpseed_1px.sum()/max(C.n_cat.sum(),1),int(C.n_near_static_1px.sum()),C.n_near_static_1px.sum()/max(C.n_cat.sum(),1))]
        for sf_,r in g.iterrows(): lines.append(f"sf{int(sf_)} cat={int(r.n_cat)} nearss={int(r.n_near_sharpseed_1px)} frac={r.n_near_sharpseed_1px/max(r.n_cat,1):.4f} nearstatic={int(r.n_near_static_1px)} frac={r.n_near_static_1px/max(r.n_cat,1):.5f}")
        open(W+"catalogue_summary.txt","w").write("\n".join(lines)+"\n"); print("\n".join(lines),flush=True)
    print("CATALOGUE DONE",len(C),flush=True)
if __name__=="__main__": main()
