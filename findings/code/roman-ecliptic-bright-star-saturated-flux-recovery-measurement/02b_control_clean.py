"""02b clean-control evaluation (Amendment A3, additive; bright table unchanged):
recompute fit-sample star-filter medians from fit-quality detections only
(sep<=0.10, satbit clear, S/N>50, nn>3, sharpness 0.3-1.3, edge 25px) and apply
the same frozen resid gates. Writes controls_clean.csv."""
import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v,"1")
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from common import ab_mag
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_eclipticbrightflux")
m=pd.read_csv(os.path.join(W,"catalogue_matches.csv"),dtype={"prog":str})
m=m[m.status=="matched"].copy()
m["AB"]=ab_mag(m.psf_flux.values); m["AB02"]=ab_mag(m.aper02_flux.values)
m["snr"]=m.psf_flux/m.psf_flux_err.replace(0,np.nan)
m["satbit"]=(m.image_flags.astype(int)&2)!=0
fits=pd.read_csv(os.path.join(W,"fit_results.csv"))
fitd={r.filt:r for r in fits.itertuples()}
def pred(filt,c,aper=False):
    f=fitd.get(filt)
    if f is None: return np.nan
    if aper: return f.a02+f.b02*c+f.c202*c*c
    return f.a+f.b*c+f.c2*c*c
clean=m[(m.phot_g_mean_mag>=16.5)&(m.phot_g_mean_mag<=19.0)&(m.bp_rp>=-0.5)&(m.bp_rp<=3.5)&(m.snr>50)&(m.nn_distance>3.0)&(m.x_psf>=25)&(m.x_psf<=4063)&(m.y_psf>=25)&(m.y_psf<=4063)&(m.sep_arcsec<=0.10)&(~m.satbit)]
if "sharpness" in clean: clean=clean[(clean.sharpness>=0.3)&(clean.sharpness<=1.3)]
rows=[]
for (sid,filt),d in clean.groupby(["source_id","filt"]):
    if len(d)<2: continue
    f=fitd.get(filt)
    if f is None or not bool(f.valid): continue
    g=float(d.phot_g_mean_mag.iloc[0]); c=float(d.bp_rp.iloc[0])
    resid=float(np.median(d.AB.values))-(g+pred(filt,c))
    resid02=float(np.median(d.AB02.values))-(g+pred(filt,c,True))
    thr=max(0.20,5*float(f.sigma))
    # replication: same-sign per-subfield median resid in >=2 subfields, or odd/even halves for single subfield n>=3
    subs=d.groupby("subfield").AB.median()
    sgn=np.sign(resid); repl=False
    if resid!=0:
        subres=[float(v)-(g+pred(filt,c)) for v in subs.values]
        if len(subres)>=2: repl=bool(sum(1 for v in subres if np.sign(v)==sgn)>=2)
        elif len(d)>=3:
            r_=d.AB.values-(g+pred(filt,c))
            repl=bool(np.sign(np.median(r_[0::2]))==sgn and np.sign(np.median(r_[1::2]))==sgn)
    loss = resid>=thr and np.isfinite(resid02) and resid02>=0.15 and repl
    exc = resid<=-thr and np.isfinite(resid02) and resid02<=-0.15 and repl
    rows.append(dict(source_id=int(sid),filt=filt,n_det=len(d),resid=resid,resid02=resid02,loss=bool(loss),excess=bool(exc)))
out=pd.DataFrame(rows)
summ=[]
for filt,d in out.groupby("filt"):
    summ.append(dict(filt=filt,n=len(d),n_loss=int(d.loss.sum()),n_excess=int(d.excess.sum()),frac_loss=float(d.loss.mean()),med_resid=float(d.resid.median())))
pd.DataFrame(summ).to_csv(os.path.join(W,"controls_clean.csv"),index=False)
print(summ)
print("DONE 02b")
