import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import warnings, json, numpy as np, pandas as pd
warnings.simplefilter("ignore")
from scipy.spatial import cKDTree
from scipy.signal import fftconvolve
ARC=3600.0; RA0,DEC0=290.7,44.5; CELL=30.0
tile=json.load(open("work/muse_kepgc/sample/tile.json"))
cov=np.load("work/pm/kepler1087/coverage_1arcmin.npy")
gx0a=tile["gx0"]*3600.0; gy0a=tile["gy0"]*3600.0; margin=1800.0
X0=gx0a-margin; Y0=gy0a-margin; X1=gx0a+cov.shape[1]*60.0+margin; Y1=gy0a+cov.shape[0]*60.0+margin
NX=int(np.ceil((X1-X0)/CELL)); NY=int(np.ceil((Y1-Y0)/CELL))
cx=X0+(np.arange(NX)+0.5)*CELL; cy=Y0+(np.arange(NY)+0.5)*CELL
ri=np.floor((cx-gx0a+30.0)/60.0).astype(int); rj=np.floor((cy-gy0a+30.0)/60.0).astype(int)
cov01=np.zeros((NY,NX),np.float32); vi=(ri>=0)&(ri<cov.shape[1]); vj=(rj>=0)&(rj<cov.shape[0])
cov01[np.ix_(np.where(vj)[0],np.where(vi)[0])]=(cov>0).astype(np.float32)[np.ix_(rj[vj],ri[vi])]
def disk(r,ann=None):
    R=int(np.ceil(r/CELL)); yy,xx=np.mgrid[-R:R+1,-R:R+1]; d=np.hypot(xx*CELL,yy*CELL)
    return ((d<=r) if ann is None else ((d>ann)&(d<=r))).astype(np.float32)
kin=disk(180.0); kann=disk(720.0,ann=360.0)
ain=fftconvolve(cov01,kin,mode="same")*CELL*CELL; aank=fftconvolve(cov01,kann,mode="same")*CELL*CELL
kept=(ain/(np.pi*180**2)>=0.8)&(aank/(np.pi*(720**2-360**2))>=0.5)
S=pd.read_parquet("work/muse_kepgc/sample/point.parquet")
tree=cKDTree(np.c_[S.x.values,S.y.values])
inbox=S.inbox.values; gi=S.gi.values
pool=np.where(inbox|~np.isfinite(gi))[0]  # donors: colour-box or no valid PS1 colour (RULES s6)
pool_inbox_frac=float(inbox[pool].mean())
print(f"donor pool={len(pool)} inbox frac={pool_inbox_frac:.3f}",flush=True)
rng=np.random.default_rng(20261213)
kj,ki=np.where(kept)
rows=[]
for N in (25,50,100,200):
    rec=0; nt=200
    for t in range(nt):
        k=rng.integers(0,len(ki)); iy,ix=int(kj[k]),int(ki[k]); x=X0+(ix+0.5)*CELL; y=Y0+(iy+0.5)*CELL
        idx=np.array(tree.query_ball_point([x,y],720.0),int)
        dd=np.hypot(S.x.values[idx]-x,S.y.values[idx]-y)
        iin=idx[dd<180.0]; iann=idx[(dd>=360.0)&(dd<720.0)]
        sc=float(ain[iy,ix]/aank[iy,ix]) if aank[iy,ix]>0 else np.nan
        nin=len(iin); nann=len(iann); nin_c=int(inbox[iin].sum()); nann_c=int(inbox[iann].sum())
        # injected members: exponential scale 60arcsec truncated 180arcsec -> all inside aperture
        donors=pool[rng.integers(0,len(pool),N)]; nbox=int(inbox[donors].sum())
        nin_a=nin+N; nin_c_a=nin_c+nbox
        exc=nin_a-nann*sc; sig=exc/np.sqrt(nin_a+sc*sc*nann)
        exc_c=nin_c_a-nann_c*sc; sig_c=exc_c/np.sqrt(nin_c_a+sc*sc*nann_c) if nin_c_a+sc*sc*nann_c>0 else np.nan
        ok=(sig>=6)&(exc>=30)&(sig_c>=4)&(exc_c>=10)&(nin_c_a>=20)
        rec+=int(ok)
    rows.append(dict(N_injected=N,n_trials=nt,n_recovered=rec,recovery=rec/nt))
    print(rows[-1],flush=True)
R=pd.DataFrame(rows); R.to_csv("work/muse_kepgc/results/injection_summary.csv",index=False)
print(R.to_string(index=False)); print("done")
