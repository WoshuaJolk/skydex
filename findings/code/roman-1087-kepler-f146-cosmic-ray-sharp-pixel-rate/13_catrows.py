import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, glob, io, numpy as np, pandas as pd, requests, pyarrow.parquet as pq
from scipy.spatial import cKDTree
B="https://stpubdata.s3.amazonaws.com/"
def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception:
        import subprocess; return float(subprocess.check_output(["sysctl","-n","vm.loadavg"]).decode().split()[1])
files=sorted(glob.glob("work/muse_kepcosmic/chunks/*.npz"))
seedcnt={d:np.zeros((4088,4088),dtype=np.uint8) for d in range(1,19)}
dnucnt={d:np.zeros((4088,4088),dtype=np.uint8) for d in range(1,19)}
hwa={d:set() for d in range(1,19)}; data={}
for f in files:
    z=np.load(f); d=int(z["det"]); data[f]=z
    s=np.zeros((4088,4088),bool); s[z["seed_y"],z["seed_x"]]=True; seedcnt[d]+=s.astype(np.uint8)
    t=np.zeros((4088,4088),bool); t[z["dn_y"],z["dn_x"]]=True; dnucnt[d]+=t.astype(np.uint8)
    hwa[d].update(zip(z["hw_y"].tolist(),z["hw_x"].tolist()))
hotunion={}
for d in range(1,19):
    m=(seedcnt[d]>=3)|(dnucnt[d]>=3)
    if hwa[d]:
        yy=np.array([p[0] for p in hwa[d]]); xx=np.array([p[1] for p in hwa[d]]); m[yy,xx]=True
    hotunion[d]=m
def kept(z):
    d=int(z["det"]); hu=hotunion[d]; starts=z["r_pix_start"]; py=z["r_pix_y"]; px=z["r_pix_x"]; keep=np.ones(len(z["r_y"]),bool)
    for i in range(len(keep)):
        a,b=int(starts[i]),int(starts[i+1])
        if hu[py[a:b],px[a:b]].any(): keep[i]=False
    return z["r_y"][keep],z["r_x"][keep]
print("detexps",len(files),flush=True)
out="work/muse_kepcosmic/catrows_partial.csv"; rows=[]; done=set()
if os.path.exists(out):
    prev=pd.read_csv(out); rows=prev.to_dict("records"); done=set(zip(prev.exp.astype(str),prev.det.astype(int)))
for f in files:
    z=data[f]; exp=str(z["exp"]); d=int(z["det"])
    if (exp,d) in done: print("skip",exp,d,flush=True); continue
    L=load1()
    if L>=40: print("GATE load>=40",L,flush=True); sys.exit(3)
    key=f"roman/public/1087/L4/{exp}_wfi{d:02d}_f146_cat.parquet"
    r=requests.get(B+key,timeout=180); r.raise_for_status()
    cat=pq.read_table(io.BytesIO(r.content)).to_pandas(); del r
    ys,xs=kept(z)
    xy=cat[["x_psf","y_psf"]].values.astype(float); ok=np.isfinite(xy).all(axis=1); xy=xy[ok]
    res=dict(exp=exp,date=str(z["date"]),det=d,nrows=len(cat),nrows_xy=int(ok.sum()),nkept=len(ys))
    if len(ys):
        tree=cKDTree(np.column_stack([xs,ys])); dist,_=tree.query(xy,k=1)
        res["rows_le2"]=int((dist<=2).sum()); res["rows_le5"]=int((dist<=5).sum()); res["rows_le1"]=int((dist<=1).sum())
        dist2,_=tree.query(xy+50.0,k=1)
        res["rows_le2_shift"]=int((dist2<=2).sum()); res["rows_le5_shift"]=int((dist2<=5).sum())
        tree2=cKDTree(xy); dc,_=tree2.query(np.column_stack([xs,ys]),k=1); res["clusters_le1_of_rows"]=int((dc<=1).sum())
    else:
        res.update(rows_le2=0,rows_le5=0,rows_le1=0,rows_le2_shift=0,rows_le5_shift=0,clusters_le1_of_rows=0)
    rows.append(res); pd.DataFrame(rows).to_csv(out,index=False)
    print(res,flush=True)
df=pd.DataFrame(rows); df.to_csv("work/muse_kepcosmic/catrows.csv",index=False)
print("ALL rows",int(df.nrows_xy.sum()),"le2 frac",float(df.rows_le2.sum()/df.nrows_xy.sum()),"le5",float(df.rows_le5.sum()/df.nrows_xy.sum()),"le2shift",float(df.rows_le2_shift.sum()/df.nrows_xy.sum()))
for dt,g in df.groupby("date"):
    print(dt,"rows",int(g.nrows_xy.sum()),"le2 frac",float(g.rows_le2.sum()/g.nrows_xy.sum()),"le2shift",float(g.rows_le2_shift.sum()/g.nrows_xy.sum()))
