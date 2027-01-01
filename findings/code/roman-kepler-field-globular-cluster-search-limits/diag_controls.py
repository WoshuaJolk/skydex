import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import warnings, json, numpy as np, pandas as pd
warnings.simplefilter("ignore")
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
# coverage-count map on same grid (for depth diagnostic)
covn=np.zeros((NY,NX),np.float32); covn[np.ix_(np.where(vj)[0],np.where(vi)[0])]=cov[np.ix_(rj[vj],ri[vi])].astype(np.float32)
def disk(r,ann=None):
    R=int(np.ceil(r/CELL)); yy,xx=np.mgrid[-R:R+1,-R:R+1]; d=np.hypot(xx*CELL,yy*CELL)
    return ((d<=r) if ann is None else ((d>ann)&(d<=r))).astype(np.float32)
def hist(x,y):
    ix=np.floor((x-X0)/CELL).astype(int); iy=np.floor((y-Y0)/CELL).astype(int)
    ok=(ix>=0)&(ix<NX)&(iy>=0)&(iy<NY); H=np.zeros((NY,NX),np.float32); np.add.at(H,(iy[ok],ix[ok]),1.0); return H
S=pd.read_parquet("work/muse_kepgc/sample/point.parquet")
H=hist(S.x.values,S.y.values)
# fraction of sources in cov01==0 cells
ix=np.floor((S.x.values-X0)/CELL).astype(int); iy=np.floor((S.y.values-Y0)/CELL).astype(int)
ok=(ix>=0)&(ix<NX)&(iy>=0)&(iy<NY)
frac0=float((cov01[iy[ok],ix[ok]]==0).mean())
print(f"sources in cov01==0 cells: {frac0:.4f} (n={ok.sum()})",flush=True)
# source density per coverage-count class (1arcmin raster cells, using source raster cell)
sri=np.floor((S.x.values-gx0a+30.0)/60.0).astype(int); srj=np.floor((S.y.values-gy0a+30.0)/60.0).astype(int)
sok=(sri>=0)&(sri<cov.shape[1])&(srj>=0)&(srj<cov.shape[0])
cc=cov[srj[sok],sri[sok]]
for k in range(0,8):
    print(f" covcount={k}: sources={int((cc==k).sum())} cells={int((cov==k).sum())} per-cell={float((cc==k).sum()/max((cov==k).sum(),1)):.2f}")
kin=disk(180.0); kann=disk(720.0,ann=360.0)
ain=fftconvolve(cov01,kin,mode="same")*CELL*CELL; aank=fftconvolve(cov01,kann,mode="same")*CELL*CELL
for lab,Hx in [("real",H),("shifted",hist(S.x.values+660,S.y.values-660)),("rotated",hist(-S.x.values,-S.y.values))]:
    nin=fftconvolve(Hx,kin,mode="same"); nann=fftconvolve(Hx,kann,mode="same")
    sc=ain/np.maximum(aank,1e-9); exc=nin-nann*sc; sig=exc/np.sqrt(np.maximum(nin+sc**2*nann,1e-9))
    kept=(ain/(np.pi*180**2)>=0.8)&(aank/(np.pi*(720**2-360**2))>=0.5)
    s=sig[kept]
    print(f"{lab}: kept={int(kept.sum())} sigma percentiles {np.nanpercentile(s,[50,90,99,99.9,100]).round(2)} n>=6 {int((s>=6).sum())} n>=4 {int((s>=4).sum())}",flush=True)
    if lab=="real":
        # correlation of excess with local covcount gradient: mean covcount in aperture vs annulus
        cin=fftconvolve(covn,kin,mode="same")/np.maximum(fftconvolve(np.ones_like(covn),kin,mode="same"),1e-9)
        print(f" real: corr(excess, ap covcount) kept = {np.corrcoef(exc[kept],cin[kept])[0,1]:.3f}")
print("done")
