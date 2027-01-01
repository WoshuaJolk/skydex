import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
# Propagate cached DR3/DR4 cones to 2026.91; recompute LMC bulk-PM model from
# the DR4 cache (frozen estimator = gaiadr4lmcpm minus ruwe cut: no ruwe col).
import warnings; warnings.simplefilter("ignore")
import numpy as np, pandas as pd, json
from matplotlib.path import Path
W="work/muse_lmcdr4new"
RA0,DEC0=80.2826,-69.4822; COSD=np.cos(np.radians(DEC0)); EPOCH=2026.91
verts=np.load(W+"/footprint_hull_proj.npy"); path=Path(verts)
def proj(ra,dec): return np.c_[(ra-RA0)*COSD,(dec-DEC0)]
def prep(fn,out,fill=None):
    g=pd.read_csv(fn,dtype={"source_id":np.int64})
    if fill:
        f=pd.read_csv(fill,dtype={"source_id":np.int64})
        print("fill rows in",fn,len(f),flush=True)
        g=pd.concat([g,f],ignore_index=True)
    g=g.drop_duplicates("source_id").reset_index(drop=True)
    haspm=np.isfinite(g.pmra)&np.isfinite(g.pmdec)
    ref=g.ref_epoch.values.astype(float)
    med=np.nanmedian(ref[np.isfinite(ref)])
    ref=np.where(np.isfinite(ref),ref,med)
    dt=EPOCH-ref
    ra_p=g.ra.values.copy(); dec_p=g.dec.values.copy()
    ra_p[haspm]+=g.pmra.values[haspm]*dt[haspm]/(3.6e6*np.cos(np.radians(g.dec.values[haspm])))
    dec_p[haspm]+=g.pmdec.values[haspm]*dt[haspm]/3.6e6
    g["ra_p"]=ra_p; g["dec_p"]=dec_p; g["haspm"]=haspm; g["ref_epoch_used"]=ref
    g["in_hull"]=path.contains_points(proj(ra_p,dec_p))&np.isfinite(ra_p)&np.isfinite(dec_p)
    g.to_parquet(out,index=False)
    print(out,"rows",len(g),"haspm",int(haspm.sum()),"in_hull",int(g.in_hull.sum()),"ref_median",med,flush=True)
    return g
d4=prep("work/muse_romanredorphan/gaia/gaia_DR4_LMC.csv",W+"/gaia/dr4_prop.parquet",fill=W+"/gaia/gaia_DR4_LMC_westfill.csv")
d3=prep("work/muse_romanredorphan/gaia/gaia_DR3_LMC.csv",W+"/gaia/dr3_prop.parquet",fill=W+"/gaia/gaia_DR3_LMC_westfill.csv")
# bulk estimator (frozen)
B=d4[d4.in_hull&np.isfinite(d4.pmra)&np.isfinite(d4.pmdec)&(d4.pmra_error>0)&(d4.pmdec_error>0)&(d4.pmra_error<=1.0)&(d4.pmdec_error<=1.0)].copy()
print("B n=",len(B),flush=True)
kept=np.ones(len(B),bool)
pm=B[["pmra","pmdec"]].values
for it in range(4):
    cen=np.median(pm[kept],axis=0)
    scat=1.4826*np.median(np.abs(pm[kept]-cen),axis=0)
    kept=np.all(np.abs(pm-cen)<=5*scat,axis=1)
    print(f" iter{it} centre={cen} scatter={scat} kept={int(kept.sum())}",flush=True)
bulk=np.median(pm[kept],axis=0); S=1.4826*np.median(np.abs(pm[kept]-bulk),axis=0)
errs=B[["pmra_error","pmdec_error"]].values
Sint=np.sqrt(np.maximum(S**2-np.median(errs[kept]**2,axis=0),0.02**2))
mederr=np.median(errs[kept],axis=0)
res=dict(nB=int(len(B)),nkept=int(kept.sum()),bulk_ra=float(bulk[0]),bulk_dec=float(bulk[1]),
         S_ra=float(S[0]),S_dec=float(S[1]),Sint_ra=float(Sint[0]),Sint_dec=float(Sint[1]),
         mederr_ra=float(mederr[0]),mederr_dec=float(mederr[1]),
         prior_lmcpm=dict(bulk=[1.887,0.316],Sint=[0.375,0.373]))
json.dump(res,open(W+"/bulk.json","w"),indent=1)
print(json.dumps(res,indent=1),flush=True)
print("PREP DONE")
