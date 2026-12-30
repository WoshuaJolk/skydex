"""KIC 5111964: is the 10.10-day signal independent of the 4.887-day one, steady, and centred on the star?"""
import numpy as np,glob
from astropy.io import fits
import kclean
from kclean import flat,join
def rd(k):
    out=[]
    for f in sorted(glob.glob(f"data/iris/hlsp*{k:09d}-q*_lc.fits")):
        d=fits.getdata(f,1); t=np.asarray(d["TIME"],float); y=np.asarray(d["FLUX"],float); g=np.isfinite(t)&np.isfinite(y)&(y!=0); out.append((int(f.split("-q")[1][:2]),t[g],y[g]))
    return out
P1,T1=4.88677,.962; R=rd(5111964); t,z,e,q=join(R,1.5); w=e**-2
def dep(t,z,w,P,T,h,k=None):
    i=np.abs((t-T+P/2)%P-P/2)<h; i=i if k is None else i&k; return (-1e3*(w[i]*z[i]).sum()/w[i].sum(),1e3*w[i].sum()**-.5) if i.sum()>1 else (np.nan,np.nan)
m=np.abs((t-T1+P1/2)%P1-P1/2)>.09; a,b,c=t[m],z[m],w[m]; best=(-9,)
for P in np.arange(10.090,10.112,.0004):
    for T in np.arange(0,P,.02):
        x=dep(a,b,c,P,T,.05)
        if x[0]/x[1]>best[0]: best=(x[0]/x[1],P,T)
for P in best[1]+np.arange(-8,9)*5e-5:
    for T in best[2]+np.arange(-10,11)*.004:
        for h in (.03,.045,.06,.08):
            x=dep(a,b,c,P,T,h)
            if x[0]/x[1]>best[0]: best=(x[0]/x[1],P,T,h)
sn,P,T,h=best if len(best)==4 else best+(.05,); print("with the 4.887 d dips hidden: P %.5f T0 %.3f half-width %.1f h S/N %.1f depth %.3f+-%.3f ppt"%(P,T,24*h,sn,*dep(a,b,c,P,T,h))); print("points hidden by the first planet:",int((~m).sum()),"| P/P1 %.4f"%(P/P1))
N=np.round((a-T)/P); print("odd %.2f+-%.2f even %.2f+-%.2f"%(*dep(a,b,c,P,T,h,N%2==1),*dep(a,b,c,P,T,h,N%2==0)),"| half phase %.2f+-%.2f"%dep(a,b,c,P,T+P/2,h)); print("quarters",[(int(u),round(dep(a,b,c,P,T,h,q[m]==u)[0],2),round(dep(a,b,c,P,T,h,q[m]==u)[1],2)) for u in np.unique(q)])
print("profile (h:ppt)"," ".join("%+d:%.2f"%(k,dep(a,b,c,P,T+k/24,.5/24)[0]) for k in range(-9,10))); print("cleaning windows",[(W,)+tuple(round(x,3) for x in (lambda t,z,e,q:dep(*(v[np.abs((t-T1+P1/2)%P1-P1/2)>.09] for v in (t,z,e**-2)),P,T,h))(*join(R,W))) for W in (.8,1.0,2.0,3.0)])
import pandas as pd
n=pd.read_csv("data/nb5111964.csv"); print("same times in neighbours (lost light, share of target):"); ref=None
for r in n.itertuples():
    A=[];S=[]
    for qq,tt,yy in rd(r.kic):
        aa,zz,sg=flat(tt,yy,1.5); F=np.median(yy); k=(np.abs((aa-T1+P1/2)%P1-P1/2)>.09)&(np.abs((aa-T+P/2)%P-P/2)<h)
        if k.sum()>2: A.append(-zz[k].mean()*F); S.append(sg*F/k.sum()**.5)
    A,S=np.array(A),np.array(S); v=(A/S**2).sum()/(S**-2.).sum(); s=(S**-2.).sum()**-.5; ref=ref or v; print("  %d %.0f arcsec: %+.2f +- %.2f"%(r.kic,r.sep,v/ref,s/ref),end=";")
h5=fits.open("data/mast/kb_kic5111964.fits"); A=[];S=[]
for x in h5[1:]:
    if x.name.startswith("LIGHTCURVE_Q") and "FLUX" in x.columns.names:
        tt=np.asarray(x.data["TIME"],float); yy=np.asarray(x.data["FLUX"],float); tt=tt-2454833 if np.nanmedian(tt)>2.4e6 else tt; g=np.isfinite(tt)&np.isfinite(yy)
        if g.sum()>500: aa,zz,sg=flat(tt[g],yy[g],1.5); k=(np.abs((aa-T1+P1/2)%P1-P1/2)>.09)&(np.abs((aa-T+P/2)%P-P/2)<h); A.append(-1e3*zz[k].mean()); S.append(1e3*sg/k.sum()**.5)
A,S=np.array(A),np.array(S); print("\nsecond light curve (Kepler Bonus, %d quarters): %.2f +- %.2f ppt"%(len(A),(A/S**2).sum()/(S**-2.).sum(),(S**-2.).sum()**-.5),[(x.name) for x in h5[1:]][:9])
