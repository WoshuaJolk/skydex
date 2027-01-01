import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import numpy as np
from scipy import ndimage

# PR1055 (muse_hotpix) seed_list, verbatim logic incl. A2 non-finite fill:
# neigh_med = 3x3 median_filter (centre included); excN = data - neigh_med;
# seed: 3x3 local max, sigN>=sigmin, neigh_max_ratio<=0.35, sum3_ratio<=1.90.
# Valid mask uses ORIGINAL finite data/err; filled values serve filter arithmetic only.
def _neigh_max(d):
    p=np.pad(d,1,mode="edge")
    return np.maximum.reduce([p[:-2,:-2],p[:-2,1:-1],p[:-2,2:],p[1:-1,:-2],p[1:-1,2:],p[2:,:-2],p[2:,1:-1],p[2:,2:]])

def seed_list(data,err,sigmin=5.0):
    _valid0=np.isfinite(data)&np.isfinite(err)&(err>0)
    fin=np.isfinite(data); data=np.where(fin,data,float(np.nanmedian(data)) if fin.any() else 0.0).astype(np.float32)
    efin=np.isfinite(err)&(err>0); err=np.where(efin,err,float(np.nanmedian(err[efin])) if efin.any() else 1.0).astype(np.float32)
    med=ndimage.median_filter(data,size=3,mode="nearest")
    exc=data-med
    with np.errstate(divide="ignore",invalid="ignore"):
        sig=np.where(err>0,exc/np.where(err>0,err,1),0).astype(np.float32)
    mx=ndimage.maximum_filter(data,size=3,mode="nearest")
    nmax=_neigh_max(data)
    s3=ndimage.uniform_filter(exc,size=3,mode="nearest")*9.0
    valid=_valid0
    mask=valid&(data>=mx)&(sig>=sigmin)&(exc>0)&(((nmax-med)/np.where(exc>0,exc,1))<=0.35)&((s3/np.where(exc>0,exc,1))<=1.90)
    mask[:2,:]=False; mask[-2:,:]=False; mask[:,:2]=False; mask[:,-2:]=False
    y,x=np.nonzero(mask)
    return y.astype(np.int32),x.astype(np.int32),sig[y,x].astype(np.float32),exc[y,x].astype(np.float32),int(valid[2:-2,2:-2].sum())
