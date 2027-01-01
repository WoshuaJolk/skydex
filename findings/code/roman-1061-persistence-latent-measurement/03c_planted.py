import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
from scipy.spatial import cKDTree
import importlib.util
spec=importlib.util.spec_from_file_location("meas","the project root/code/muse_1061persistence/03_measure.py")
src=open(spec.origin).read().split("jobs={}")[0]
ns={"__file__":spec.origin,"__name__":"meas_header"}
exec(src,ns)
measure=ns["measure"]; catxy=ns["catxy"]
ROOT="the project root"; W=ROOT+"/work/muse_1061persistence/"
T=pd.read_csv(W+"targets.csv",dtype={"prog":str})
Q=pd.read_csv(W+"quads.csv",dtype={"prog":str}); q0=Q[Q.quad_id=="A0"].iloc[0]
prog="1061"; exp=str(q0.succ1_exp); filt=str(q0.succ1_filt).lower(); det=1
arr,meta=read_cal("roman/public/%s/L2/%s_wfi%02d_%s_cal.asdf"%(prog,exp,det,filt),names=("data","dq"),nchunk=3)
data=arr["data"].astype(float); dq=arr["dq"]; njy=float(meta["njy_per_pix"])
cxy=catxy(prog,exp,filt,det); tree=cKDTree(cxy)
rng=np.random.default_rng(23)
# compact synthetic stamps: Gaussian sigma 1.0 px truncated at 10 px, plus a delta-like core stamp from a Gaussian
yy,xx=np.mgrid[-10:11,-10:11]; rr=np.hypot(xx,yy)
m_ap=rr<=1.818
planted=[]; tries=0
while len(planted)<12 and tries<3000:
    tries+=1; px=float(rng.integers(60,4028)); py=float(rng.integers(60,4028))
    if tree.query([px,py],k=1)[0]<30: continue
    amp_njy=rng.uniform(20000,200000)
    stamp_njy=amp_njy*np.exp(-0.5*(rr/1.0)**2)
    expected=float(np.sum(stamp_njy[m_ap]))
    inj=data.copy(); jx,jy=int(px),int(py)
    inj[jy-10:jy+11,jx-10:jx+11]+=stamp_njy/njy
    mm=measure(inj,dq,px,py,njy,tree)
    if not np.isfinite(mm["flux02"]): continue
    planted.append(dict(x=px,y=py,expected_nJy=expected,measured_nJy=float(mm["flux02"]),err_nJy=float(mm["err02"]),kind="gauss_sigma1_integer"))
pd.DataFrame(planted).to_csv(W+"planted_proof2.csv",index=False)
rrd=pd.DataFrame(planted); ratio=rrd.measured_nJy/rrd.expected_nJy
print(rrd.assign(ratio=ratio).round(3).to_string(index=False))
print("median ratio",float(np.median(ratio)),"p16",float(np.percentile(ratio,16)),"p84",float(np.percentile(ratio,84)),"n",len(rrd))
