import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_k]="1"
# COSMOS build (RULES sec.3 + Amendment A1): loose matched set from OWN full-L4
# slim cat1049 (01b_fetch1049.py). Each F158 exposure matched <0.5as to pooled
# F062 detections starting within +-2 days.
import glob, numpy as np, pandas as pd, time
from scipy.spatial import cKDTree
ROOT="the project root"; W=f"{ROOT}/work/muse_pndeep"
def sn(f,e):
    with np.errstate(invalid="ignore",divide="ignore"): return np.where(e>0,f/e,np.nan)
t0=time.time()
def load_slim(filt):
    fs=sorted(glob.glob(f"{W}/cat1049/*_{filt}.parquet"))
    print(f"{filt}: {len(fs)} slim files",flush=True)
    frames=[pd.read_parquet(p) for p in fs]
    d=pd.concat(frames,ignore_index=True)
    d["start_t"]=pd.to_datetime(d["start"],utc=True).view("int64")/1e9
    return d
f158=load_slim("f158"); f062=load_slim("f062")
print(f"F158 rows {len(f158)} ({f158.exp.nunique()} exp)  F062 rows {len(f062)} ({f062.exp.nunique()} exp)",flush=True)
f062k=f062[np.isfinite(f062.ra_psf)&np.isfinite(f062.dec_psf)].reset_index(drop=True)
print(f"F062 finite rows {len(f062k)}",flush=True)
rows=[]; ntot=0
for exp,g in f158.groupby("exp"):
    tmed=float(g.start_t.median())
    pool=f062k[np.abs(f062k.start_t-tmed)<=2*86400]
    ga=g[np.isfinite(g.ra_psf)&np.isfinite(g.dec_psf)].reset_index(drop=True)
    if not len(pool) or not len(ga): continue
    c0=np.cos(np.radians(np.median(ga.dec_psf)))
    tree=cKDTree(np.c_[pool.ra_psf.values*c0,pool.dec_psf.values])
    dd,jj=tree.query(np.c_[ga.ra_psf.values*c0,ga.dec_psf.values],k=1)
    ok=np.isfinite(dd)&(dd*3600<0.5)
    if not ok.any(): continue
    ii=np.nonzero(ok)[0]; pl=pool.iloc[jj[ok]].reset_index(drop=True)
    r=pd.DataFrame(dict(
        ra=ga.ra_psf.values[ii],dec=ga.dec_psf.values[ii],
        det158=ga.det.values[ii].astype(str),exp158=str(exp),x158=ga.x_psf.values[ii],y158=ga.y_psf.values[ii],
        f158=ga.psf_flux.values[ii],e158=ga.psf_flux_err.values[ii],
        sharp158=ga.sharpness.values[ii],fwhm158=ga.fwhm.values[ii],ext158=ga.is_extended.values[ii].astype(bool),
        nn158=ga.nn_distance.values[ii],seg158=ga.segment_area.values[ii],start158=ga.start_t.values[ii],
        f062=pl.psf_flux.values,e062=pl.psf_flux_err.values,
        det062=pl.det.values.astype(str),exp062=pl.exp.values.astype(str),x062=pl.x_psf.values,y062=pl.y_psf.values,
        start062=pl.start_t.values,sep_as=dd[ok]*3600))
    rows.append(r); ntot+=len(r)
    print(f" COSMOS {exp}: loose matched {len(r)} (pool {len(pool)})",flush=True)
COS=pd.concat(rows,ignore_index=True) if rows else pd.DataFrame()
COS.to_parquet(f"{W}/loose_cosmos.parquet",index=False)
print(f"COSMOS loose total {len(COS)} in {time.time()-t0:.0f}s DONE02a",flush=True)
