import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, time, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
from scipy.spatial import cKDTree
import importlib.util
spec=importlib.util.spec_from_file_location("meas","the project root/code/muse_m13persistence/03_measure.py")
src=open(spec.origin).read().split("jobs={}")[0]
ns={"__file__":spec.origin,"__name__":"meas_header"}
exec(src,ns)
measure=ns["measure"]; catxy=ns["catxy"]
ROOT="the project root"; W=ROOT+"/work/muse_m13persistence/"
def load1(): return float(open("/proc/loadavg").read().split()[0])
while load1()>=40.0:
    print("GATE WAIT load",load1(),flush=True); time.sleep(15)
T=pd.read_csv(W+"targets.csv",dtype={"prog":str})
cand=T[T["sample"]=="A"].sort_values("kron",ascending=False)
stamp=None; base_ap=None; src_row=None
P=pd.read_csv(W+"pairs.csv",dtype={"pred_exp":str,"succ1_exp":str})
pmap={str(x.pred_id):(str(x.pred_exp),str(x.succ1_exp)) for x in P.itertuples()}
tops=cand.head(60)
for r in tops.itertuples():
    det=int(r.det); pred_exp,succ1_exp=pmap[str(r.pred_id)]
    arrp,metap=read_cal(f"roman/public/1055/L2/{pred_exp}_wfi{det:02d}_f146_cal.asdf",names=("data",),nchunk=3)
    pdata=arrp["data"].astype(float)*float(metap["njy_per_pix"]); del arrp
    ix,iy=int(round(r.x)),int(round(r.y))
    st=pdata[iy-10:iy+11,ix-10:ix+11].copy()
    if st.shape!=(21,21) or not np.isfinite(st).all(): continue
    st=st-np.median(st)
    yy,xx=np.mgrid[iy-10:iy+11,ix-10:ix+11]; m=np.hypot(xx-r.x,yy-r.y)<=1.818
    ba=float(np.sum(st[m]))
    if ba>1000:
        stamp=st; base_ap=ba; src_row=r; break
assert stamp is not None, "no finite bright stamp found"
print("stamp source pred_id",src_row.pred_id,"det",det,"kron",src_row.kron,"base_ap_nJy",base_ap,"host",succ1_exp,flush=True)
arr,meta=read_cal(f"roman/public/1055/L2/{succ1_exp}_wfi{det:02d}_f146_cal.asdf",names=("data","dq"),nchunk=3)
data=arr["data"].astype(float); dq=arr["dq"]; njy=float(meta["njy_per_pix"])
cxy=catxy("1055",succ1_exp,"f146",det); tree=cKDTree(cxy)
rng=np.random.default_rng(11); planted=[]; tries=0
while len(planted)<12 and tries<2000:
    tries+=1; px,py=rng.uniform(60,4028,2)
    if tree.query([px,py],k=1)[0]<8: continue
    scale=rng.uniform(0.2,2.0); inj=data.copy()
    jx,jy=int(round(px)),int(round(py))
    inj[jy-10:jy+11,jx-10:jx+11]+=stamp*scale/njy
    mm=measure(inj,dq,float(px),float(py),njy,tree)
    if not np.isfinite(mm["flux02"]): continue
    planted.append(dict(x=float(px),y=float(py),expected_nJy=float(base_ap*scale),measured_nJy=float(mm["flux02"]),err_nJy=float(mm["err02"])))
pd.DataFrame(planted).to_csv(W+"planted_proof.csv",index=False)
rr=pd.DataFrame(planted)
assert len(rr)>=8, f"only {len(rr)} planted stamps recovered"
print(rr.assign(ratio=rr.measured_nJy/rr.expected_nJy).round(3).to_string(index=False))
print("median ratio",float(np.median(rr.measured_nJy/rr.expected_nJy)))
