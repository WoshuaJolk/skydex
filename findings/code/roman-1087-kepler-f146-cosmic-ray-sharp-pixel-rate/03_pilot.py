import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import warnings; warnings.filterwarnings("ignore")
import sys, numpy as np, asdf, time
sys.path.insert(0,"code"); sys.path.insert(0,"code/muse_kepcosmic")
from s3util import get
import detect_fast as dm
import pyarrow.parquet as pq
exp="r0108701001001001001_0001"; det=1
# L4 cat
ckey=f"roman/public/1087/L4/{exp}_wfi{det:02d}_f146_cat.parquet"
cdest="work/muse_kepcosmic/cal/pilot_cat.parquet"; get(ckey,cdest)
t=pq.read_table(cdest); print("cat cols",t.column_names); print("cat rows",t.num_rows)
import pandas as pd
df=t.to_pandas(); df.to_pickle("work/muse_kepcosmic/cal/pilot_cat.pkl")
# fetch cal via range
url=f"https://stpubdata.s3.amazonaws.com/roman/public/1087/L2/{exp}_wfi{det:02d}_f146_cal.asdf"
t0=time.time()
with asdf.open(url) as af:
    r=af.tree["roman"]; sci=np.asarray(r["data"],dtype=np.float32); err=np.asarray(r["err"],dtype=np.float32); dq=np.asarray(r["dq"])
print("fetch sec",round(time.time()-t0,1),sci.shape,flush=True)
np.savez("work/muse_kepcosmic/cal/pilot_wfi01.npz",sci=sci,err=err,dq=dq)
# maps copied from detect_fast internals to evaluate at catalogue positions
a=sci.astype(np.float32); e=err.astype(np.float32)
bg=dm.block_median(a,128); af_arr=np.where(np.isfinite(a),a,bg).astype(np.float64); bg64=bg.astype(np.float64)
ii=np.zeros((af_arr.shape[0]+1,af_arr.shape[1]+1)); ii[1:,1:]=np.cumsum(np.cumsum(af_arr,axis=0),axis=1)
def box(k):
    r=k//2; h,w=af_arr.shape; y0=np.clip(np.arange(h)-r,0,h); y1=np.clip(np.arange(h)+r+1,0,h); x0=np.clip(np.arange(w)-r,0,w); x1=np.clip(np.arange(w)+r+1,0,w)
    return ii[np.ix_(y1,x1)]-ii[np.ix_(y0,x1)]-ii[np.ix_(y1,x0)]+ii[np.ix_(y0,x0)]
excB=af_arr-bg64
with np.errstate(invalid='ignore',divide='ignore'):
    s3r=(box(3)-9*bg64)/excB; s5r=(box(5)-25*bg64)/excB; sigB=excB/e.astype(np.float64)
# bright stars
for col in ("psf_flux","x_psf","y_psf"):
    print(col, col in df.columns)
sel=df[(df["psf_flux"]>2e4)]
print("psf_flux>2e4",len(sel))
vals=[]
for _,row in sel.iterrows():
    x=int(round(float(row["x_psf"]))); y=int(round(float(row["y_psf"])))
    if 3<=x<4085 and 3<=y<4085 and sigB[y,x]>=12:
        vals.append((s3r[y,x],s5r[y,x]))
vals=np.array(vals); print("bright sig>=12 at rounded psf pos",len(vals))
if len(vals):
    print("sum3 median",np.median(vals[:,0]),"5pct",np.percentile(vals[:,0],5),"frac<=1.90",np.mean(vals[:,0]<=1.90),"n<=",int((vals[:,0]<=1.90).sum()))
    print("sum5 median",np.median(vals[:,1]),"frac<=2.40",np.mean(vals[:,1]<=2.40))
with open("work/muse_kepcosmic/pilot.txt","w") as f:
    f.write(f"pilot {exp} wfi{det:02d} cat rows {len(df)} psf_flux>2e4 {len(sel)} sigB>=12 at pos {len(vals)}\n")
    if len(vals): f.write(f"sum3 median {np.median(vals[:,0]):.3f} 5pct {np.percentile(vals[:,0],5):.3f} frac<=1.90 {np.mean(vals[:,0]<=1.90):.4f} n<= {int((vals[:,0]<=1.90).sum())}\n")
print("PILOT DONE")
