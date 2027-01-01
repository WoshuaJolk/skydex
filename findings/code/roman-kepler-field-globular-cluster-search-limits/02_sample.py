import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import warnings, numpy as np, pandas as pd
warnings.simplefilter("ignore")
try:
    import pyarrow as pa; pa.set_cpu_count(1); pa.set_io_thread_count(1)
except Exception: pass
ARC=3600.0; RA0,DEC0=290.7,44.5
def tan_project(ra,dec,ra0,dec0):
    ra=np.radians(np.asarray(ra,float)); dec=np.radians(np.asarray(dec,float)); a0=np.radians(ra0); d0=np.radians(dec0)
    c=np.sin(d0)*np.sin(dec)+np.cos(d0)*np.cos(dec)*np.cos(ra-a0)
    xi=np.cos(dec)*np.sin(ra-a0)/c; eta=(np.cos(d0)*np.sin(dec)-np.sin(d0)*np.cos(dec)*np.cos(ra-a0))/c
    return np.degrees(xi)*ARC, np.degrees(eta)*ARC
def tan_deproject(xi,eta,ra0,dec0):
    xi=np.radians(np.asarray(xi,float)/ARC); eta=np.radians(np.asarray(eta,float)/ARC); a0=np.radians(ra0); d0=np.radians(dec0)
    rho=np.hypot(xi,eta); c=np.arctan(rho)
    with np.errstate(invalid="ignore",divide="ignore"):
        dec=np.arcsin(np.cos(c)*np.sin(d0)+np.where(rho>0,eta*np.sin(c)*np.cos(d0)/rho,0))
        ra=a0+np.arctan2(xi*np.sin(c),rho*np.cos(d0)*np.cos(c)-eta*np.sin(d0)*np.sin(c))
    ra=np.where(rho>0,ra,a0); dec=np.where(rho>0,dec,d0)
    return np.degrees(ra)%360, np.degrees(dec)
# round-trip test
_ra,_dec=tan_deproject(*tan_project([295.3275],[40.1867],RA0,DEC0),RA0,DEC0)
print("roundtrip NGC6819:",float(_ra[0]),float(_dec[0]),flush=True)
assert abs(float(_ra[0])-295.3275)<1e-6 and abs(float(_dec[0])-40.1867)<1e-6
loc=pd.read_csv("work/pm/kepler1087/loci.csv")
locd={float(r.mag_lo):(r.fwhm_lo,r.fwhm_hi,r.sharp_lo,r.sharp_hi) for _,r in loc.iterrows()}
cols=["rra","rdec","mag","snr","rnn","fr25","fwhm","sharp","ext","n_exp","gMeanPSFMag","iMeanPSFMag","rMeanPSFMag"]
D=pd.read_parquet("work/pm/kepler1087/obj.parquet",columns=cols)
mb=np.floor(D.mag.values*2)/2.0
lo=np.full(len(D),np.nan); hi=np.full(len(D),np.nan); slo=np.full(len(D),np.nan); shi=np.full(len(D),np.nan)
for k,(a,b_,c,d) in locd.items():
    m=mb==k; lo[m]=a; hi[m]=b_; slo[m]=c if np.isfinite(c) else -np.inf; shi[m]=d if np.isfinite(d) else np.inf
inloci=np.isfinite(lo)&(D.fwhm.values>=lo)&(D.fwhm.values<=hi)&(D.sharp.values>=slo)&(D.sharp.values<=shi)
pmask=(D.snr.values>=20)&(D.rnn.values>=1.5)&(D.fr25.values<=0.05)&(D.mag.values>=17.0)&(D.mag.values<=22.5)&inloci
print("point sample:",int(pmask.sum()),flush=True)
gi=np.where((D.gMeanPSFMag.values>0)&(D.iMeanPSFMag.values>0),D.gMeanPSFMag.values-D.iMeanPSFMag.values,np.nan)
ri=np.where((D.rMeanPSFMag.values>0)&(D.iMeanPSFMag.values>0),D.rMeanPSFMag.values-D.iMeanPSFMag.values,np.nan)
S=D[pmask].copy(); S["ra"]=S.rra.values; S["dec"]=S.rdec.values; S["gi"]=gi[pmask]; S["ri"]=ri[pmask]
S["inbox"]=(np.isfinite(S.gi.values)&(S.gi.values>=0)&(S.gi.values<=1.5))
x,y=tan_project(S.ra.values,S.dec.values,RA0,DEC0); S["x"]=x; S["y"]=y
keep=["ra","dec","x","y","mag","gi","ri","inbox","n_exp"]
S[keep].to_parquet("work/muse_kepgc/sample/point.parquet",index=False)
print("colour-box:",int(S.inbox.sum()),"gi valid:",int(np.isfinite(S.gi.values).sum()),flush=True)
emask=(D.snr.values>=20)&(D.mag.values>=17.0)&(D.mag.values<=22.5)&np.isfinite(hi)&(D.fwhm.values>hi)
E=D[emask].copy(); ex,ey=tan_project(E.rra.values,E.rdec.values,RA0,DEC0)
pd.DataFrame(dict(ra=E.rra.values,dec=E.rdec.values,x=ex,y=ey,mag=E.mag.values)).to_parquet("work/muse_kepgc/sample/extended.parquet",index=False)
print("extended sample:",int(emask.sum()),flush=True)
print("done")
