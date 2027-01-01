import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import warnings, json, numpy as np, pandas as pd
warnings.simplefilter("ignore")
try:
    import pyarrow as pa; pa.set_cpu_count(1); pa.set_io_thread_count(1)
except Exception: pass
OUT="work/muse_kepgc"; os.makedirs(OUT+"/sample",exist_ok=True)
lines=[]
def say(s): lines.append(s); print(s,flush=True)
# --- coverage raster (frozen tile definition, pm predicted polygons)
cov=np.load("work/pm/kepler1087/coverage_1arcmin.npy")
gj=json.load(open("work/pm/kepler1087/coverage_grid.json"))
step_arcmin=gj["step"]*60.0
area_union=float((cov>0).sum()*step_arcmin**2/3600.0)
area_twice=float((cov>1).sum()*step_arcmin**2/3600.0)
say(f"coverage raster shape={cov.shape} cell={step_arcmin:.2f} arcmin centre=({gj['ra0']},{gj['dec0']}) gx0={gj['gx0']:.4f} gy0={gj['gy0']:.4f} deg")
say(f"union area (cov>0) = {area_union:.2f} deg2 ; cov>1 area = {area_twice:.2f} deg2 ; max cov count = {cov.max()}")
# --- pm loci
loc=pd.read_csv("work/pm/kepler1087/loci.csv")
say("pm loci.csv rows:"); say(loc.to_string(index=False))
# --- base table calibration (no density counts)
cols=["rra","rdec","mag","snr","rnn","fr25","fwhm","sharp","ext","n_exp","gMeanPSFMag","iMeanPSFMag","rMeanPSFMag"]
D=pd.read_parquet("work/pm/kepler1087/obj.parquet",columns=cols)
say(f"base rows={len(D)} ra range {D.rra.min():.3f}-{D.rra.max():.3f} dec {D.rdec.min():.3f}-{D.rdec.max():.3f}")
say(f"mag quantiles: {np.nanquantile(D.mag,[0.001,0.01,0.05,0.5,0.95,0.99]).round(2)}")
say(f"ext(any-exposure) fraction all={D.ext.mean():.3f}")
b=D[(D.mag>=18)&(D.mag<=21)&(D.snr>=20)]
say(f"bright 18-21 snr>=20: n={len(b)} extfrac={b.ext.mean():.3f} fwhm med={b.fwhm.median():.3f} sharp med={b.sharp.median():.3f} fr25<=0.05 frac={(b.fr25<=0.05).mean():.3f} rnn>=1.5 frac={(b.rnn>=1.5).mean():.3f}")
for lo in range(17,23):
    s=D[(D.mag>=lo)&(D.mag<lo+1)]
    gi=np.where((s.gMeanPSFMag>0)&(s.iMeanPSFMag>0), s.gMeanPSFMag-s.iMeanPSFMag, np.nan)
    say(f" mag {lo}-{lo+1}: n={len(s)} snr>=20 {int((s.snr>=20).sum())} PS1 g-i valid {np.isfinite(gi).sum()} ({np.isfinite(gi).mean():.2f}) in[0,1.5] {np.nansum((gi>=0)&(gi<=1.5))}")
# apply frozen cuts (counts of sample size only, no spatial/density information)
locd={}
for _,r in loc.iterrows():
    locd[float(r.mag_lo)]=(r.fwhm_lo,r.fwhm_hi,r.sharp_lo,r.sharp_hi)
def in_loci(df):
    mb=np.floor(df.mag.values*2)/2.0
    lo=np.full(len(df),np.nan); hi=np.full(len(df),np.nan); slo=np.full(len(df),np.nan); shi=np.full(len(df),np.nan)
    for k,(a,b_,c,d) in locd.items():
        m=mb==k; lo[m]=a; hi[m]=b_; slo[m]=c if np.isfinite(c) else -np.inf; shi[m]=d if np.isfinite(d) else np.inf
    ok=np.isfinite(lo)
    return ok&(df.fwhm.values>=lo)&(df.fwhm.values<=hi)&(df.sharp.values>=slo)&(df.sharp.values<=shi)
m=(D.snr.values>=20)&(D.rnn.values>=1.5)&(D.fr25.values<=0.05)&(D.mag.values>=17.0)&(D.mag.values<=22.5)
say(f"frozen point cuts before loci: {int(m.sum())} / {len(D)}")
m2=m&in_loci(D)
say(f"after loci: {int(m2.sum())}")
gi=np.where((D.gMeanPSFMag>0)&(D.iMeanPSFMag>0), D.gMeanPSFMag-D.iMeanPSFMag, np.nan)
say(f"point sample PS1 g-i valid {int((m2&np.isfinite(gi)).sum())}, colour-box {int((m2&np.isfinite(gi)&(gi>=0)&(gi<=1.5)).sum())}")
say(f"point sample g-i median {np.nanmedian(gi[m2]):.3f} MAD {np.nanmedian(np.abs(gi[m2]-np.nanmedian(gi[m2]))):.3f}")
ext_m=(D.snr.values>=20)&(D.mag.values>=17.0)&(D.mag.values<=22.5)
mb=np.floor(D.mag.values*2)/2.0; hi=np.full(len(D),np.nan)
for k,(a,b_,c,d) in locd.items(): hi[mb==k]=b_
ext_m&=np.isfinite(hi)&(D.fwhm.values>hi)
say(f"extended overlay sample: {int(ext_m.sum())}")
txt="\n".join(lines)+"\n"; open(OUT+"/sample/calibration.txt","w").write(txt)
# save loci + raster metadata for later scripts
loc.to_csv(OUT+"/sample/loci_used.csv",index=False)
json.dump(dict(raster_shape=list(cov.shape),gx0=gj["gx0"],gy0=gj["gy0"],step_deg=gj["step"],ra0=gj["ra0"],dec0=gj["dec0"],area_union_deg2=area_union,area_twice_deg2=area_twice),open(OUT+"/sample/tile.json","w"),indent=1)
print("done")
