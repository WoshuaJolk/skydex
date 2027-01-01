import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_k]="1"
# Kepler build (RULES sec.4, frozen 2026-12-13): stream all 988 read-only pm
# F146 parquets, S/N>=10 & 17.5<=m146<=24.5 rows, aggregate by 1as cell.
# (COSMOS build is 02a_build_cosmos.py per Amendment A1.)
import glob, os as _os, numpy as np, pandas as pd, time
ROOT="the project root"; W=f"{ROOT}/work/muse_pndeep"; os.makedirs(W,exist_ok=True)
def sn(f,e):
    with np.errstate(invalid="ignore",divide="ignore"): return np.where(e>0,f/e,np.nan)
t0=time.time()
files=sorted(glob.glob(f"{ROOT}/work/pm/kepler1087/roman/*.parquet"))
print(f"Kepler files {len(files)}",flush=True)
K=[]
for i,p in enumerate(files):
    d=pd.read_parquet(p,columns=["ra_psf","dec_psf","psf_flux","psf_flux_err","sharpness","fwhm",
                                  "nn_distance","is_extended","det"])
    f=d.psf_flux.values; e=d.psf_flux_err.values
    m=np.isfinite(d.ra_psf.values)&np.isfinite(d.dec_psf.values)&(f>0)&(sn(f,e)>=10)
    mag=31.4-2.5*np.log10(np.where(f>0,f,np.nan))
    m&=np.isfinite(mag)&(mag>=17.5)&(mag<=24.5)
    if not m.any(): continue
    ra=d.ra_psf.values[m]; dec=d.dec_psf.values[m]; nn_=int(m.sum())
    cra=np.floor(ra*3600).astype(np.int64); cdec=np.floor(dec*3600).astype(np.int64)
    key=cra*400000+(cdec+200000)
    K.append(dict(key=key,ra=ra.astype(np.float32),dec=dec.astype(np.float32),
                  mag=mag[m].astype(np.float32),sharp=d.sharpness.values[m].astype(np.float32),
                  fwhm=d.fwhm.values[m].astype(np.float32),ext=d.is_extended.values[m].astype(bool),
                  snr=(f[m]/e[m]).astype(np.float32),nn=d.nn_distance.values[m].astype(np.float32),
                  det=d.det.values[m].astype(str),exp=np.full(nn_,_os.path.basename(p)[:-8],dtype=object),
                  half=np.full(nn_,i%2,np.int8)))
    if (i+1)%200==0: print(f" Kepler {i+1}/{len(files)} elapsed {time.time()-t0:.0f}s",flush=True)
def cat(k): return np.concatenate([x[k] for x in K])
key=cat("key"); ra=cat("ra"); dec=cat("dec"); mag=cat("mag"); sharp=cat("sharp"); fwhm=cat("fwhm")
ext=cat("ext"); snr=cat("snr"); half=cat("half")
print(f"Kepler rows after cuts {len(key)}",flush=True)
uniq,inv=np.unique(key,return_inverse=True)
n=np.bincount(inv)
def bmean(v): return np.bincount(inv,weights=v.astype(float))/np.maximum(n,1)
mean_mag=bmean(mag); mean_sharp=bmean(sharp); mean_fwhm=bmean(fwhm)
ext_frac=bmean(ext.astype(float)); mean_ra=bmean(ra); mean_dec=bmean(dec)
cells_parent=np.nonzero(n>=3)[0]
print(f"Kepler cells total {len(uniq)} parent(n>=3) {len(cells_parent)}",flush=True)
hidx=inv*2+half.astype(np.int64)
hn=np.bincount(hidx,minlength=len(uniq)*2).reshape(-1,2)
hext=np.bincount(hidx,weights=ext.astype(float),minlength=len(uniq)*2).reshape(-1,2)
mask=np.isin(inv,cells_parent)
ordr=np.argsort(-snr[mask],kind="stable")
rows_idx=np.nonzero(mask)[0][ordr]
bkeys=inv[rows_idx]
_,first=np.unique(bkeys,return_index=True)
best=rows_idx[first]
det_all=cat("det"); exp_all=cat("exp"); nn_all=cat("nn")
bestrow={int(c):int(r) for c,r in zip(inv[best],best)}
recs=[]
for c in cells_parent:
    r=bestrow[int(c)]
    recs.append(dict(cell_key=int(uniq[c]),ra_best=float(ra[r]),dec_best=float(dec[r]),
        ra_mean=float(mean_ra[c]),dec_mean=float(mean_dec[c]),n_det=int(n[c]),
        mag_mean=float(mean_mag[c]),sharp_mean=float(mean_sharp[c]),fwhm_mean=float(mean_fwhm[c]),
        ext_frac=float(ext_frac[c]),n_h0=int(hn[c,0]),n_h1=int(hn[c,1]),
        ext_h0=float(hext[c,0]/hn[c,0]) if hn[c,0] else np.nan, ext_h1=float(hext[c,1]/hn[c,1]) if hn[c,1] else np.nan,
        sn_best=float(snr[r]),mag_best=float(mag[r]),sharp_best=float(sharp[r]),fwhm_best=float(fwhm[r]),
        ext_best=bool(ext[r]),nn_best=float(nn_all[r]),det_best=str(det_all[r]),exp_best=str(exp_all[r])))
KEL=pd.DataFrame(recs); KEL.to_parquet(f"{W}/kepler_cells.parquet",index=False)
print(f"Kepler parent cells written {len(KEL)} in {time.time()-t0:.0f}s",flush=True)
print("DONE02",flush=True)
