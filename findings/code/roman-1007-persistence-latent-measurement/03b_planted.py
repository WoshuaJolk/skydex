import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
from scipy.spatial import cKDTree
import importlib.util
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_1007persistence")+os.sep
spec=importlib.util.spec_from_file_location("meas",os.path.join(ROOT,"code","muse_1007persistence","03_measure.py"))
src=open(spec.origin).read().split("jobs={}")[0]
ns={"__file__":spec.origin,"__name__":"meas_header"}; exec(src,ns)
measure=ns["measure"]; catxy=ns["catxy"]
def load1():
    try: return float(os.getloadavg()[0])
    except Exception: return 0.0
while load1()>=40.0: time.sleep(15)
if load1()>=48.0: raise SystemExit("load>=48")
seqs=pd.read_csv(W+"seqs.csv",dtype=str); T=pd.read_csv(W+"targets.csv",dtype={"succ1_exp":str})
q=seqs[seqs["sample"]=="A"].iloc[0]
pred_exp=str(q.pred_exp); succ_exp=str(q.succ1_exp); filt=str(q.filt); det=1
print("planted host",pred_exp,succ_exp,filt,flush=True)
arrp,metap=read_cal(f"roman/public/1007/L2/{pred_exp}_wfi{det:02d}_{filt}_cal.asdf",names=("data",),nchunk=3)
pdata=arrp["data"].astype(float)*float(metap["njy_per_pix"]); del arrp
arr,meta=read_cal(f"roman/public/1007/L2/{succ_exp}_wfi{det:02d}_{filt}_cal.asdf",names=("data","dq"),nchunk=3)
data=arr["data"].astype(float); dq=arr["dq"]; njy=float(meta["njy_per_pix"])
cand=T[(T.quad_id==str(q.quad_id))&(T.det==det)].sort_values("kron",ascending=False)
stamp=None; base_ap=None
for r in cand.itertuples():
    ix,iy=int(round(r.x)),int(round(r.y))
    st=pdata[iy-10:iy+11,ix-10:ix+11].copy()
    if st.shape!=(21,21) or not np.isfinite(st).all(): continue
    st=st-np.median(st)
    yy,xx=np.mgrid[iy-10:iy+11,ix-10:ix+11]; m=np.hypot(xx-r.x,yy-r.y)<=1.818
    ba=float(np.sum(st[m]))
    if 800<ba<30000: stamp=st; base_ap=ba; print("stamp kron",r.kron,"x,y",r.x,r.y,"base_ap_nJy",ba); break
assert stamp is not None, "no finite bright stamp"
cxy=catxy(succ_exp,filt,det); tree=cKDTree(cxy)
rng=np.random.default_rng(11); planted=[]; tries=0
while len(planted)<12 and tries<2000:
    tries+=1; px,py=rng.uniform(60,4028,2)
    if len(cxy) and tree.query([px,py],k=1)[0]<25: continue
    scale=rng.uniform(0.2,2.0); inj=data.copy()
    jx,jy=int(round(px)),int(round(py))
    inj[jy-10:jy+11,jx-10:jx+11]+=stamp*scale/njy
    mm=measure(inj,dq,float(px),float(py),njy,tree)
    if not np.isfinite(mm["flux02"]): continue
    planted.append(dict(x=float(px),y=float(py),expected_nJy=float(base_ap*scale),measured_nJy=float(mm["flux02"]),err_nJy=float(mm["err02"])))
pd.DataFrame(planted).to_csv(W+"planted_proof.csv",index=False)
rr=pd.DataFrame(planted); assert len(rr)>=8
print(rr.assign(ratio=rr.measured_nJy/rr.expected_nJy).round(3).to_string(index=False))
print("median ratio",float(np.median(rr.measured_nJy/rr.expected_nJy)))
print("DONE planted")
