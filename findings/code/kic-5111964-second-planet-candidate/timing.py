"""Are the per-quarter time shifts of the 10.10 d dips normal for dips this shallow? Same dips injected into the same star at other phases, same fit."""
import numpy as np,glob
from astropy.io import fits
from kclean import join
R=[]
for f in sorted(glob.glob("data/iris/hlsp*005111964-q*_lc.fits")):
    d=fits.getdata(f,1); t=np.asarray(d["TIME"],float); y=np.asarray(d["FLUX"],float); g=np.isfinite(t)&np.isfinite(y)&(y!=0); R.append((int(f.split("-q")[1][:2]),t[g],y[g]))
P1,T1,P,T0=4.88677,.962,10.10355,6.316; ph=lambda t,P,T:(t-T+P/2)%P-P/2
def model(dt,dep=.000643,T=.112,tau=.012):
    x=0
    for s in np.linspace(-.4,.4,5)*.0204: x=x+np.clip((T/2+tau/2-np.abs(dt+s))/tau,0,1)/5
    return -dep*x
C=np.arange(-.08,.0801,.004)
def shifts(t,z,e,q,T0):
    d=ph(t,P,T0); ok=np.abs(ph(t,P1,T1))>.09; o=[]
    for u in np.unique(q):
        i=(q==u)&(np.abs(d)<.3)&ok
        if i.sum()<30: continue
        w=e[i]**-2; X=np.array([(w*(z[i]-m-np.average(z[i]-m,weights=w))**2).sum() for m in (model(d[i]-c) for c in C)]); j=X.argmin(); s=C[X<X.min()+1]; o.append((u,C[j]*1440,max(3,(s.max()-s.min())*720)))
    return np.array(o)
t,z,e,q=join(R,1.5); r=shifts(t,z,e,q,T0); print("real: shift per quarter (min)",[(int(a),round(b),round(c)) for a,b,c in r]); S=lambda r:(np.sqrt(np.mean((r[:,1]-np.median(r[:,1]))**2)),np.sum(np.abs(r[:,1]-np.median(r[:,1]))>60)); print("real: rms %.0f min, quarters off by more than an hour: %d"%S(r))
z0=z-model(ph(t,P,T0)); F=[]
for p in np.arange(.06,.95,.018):
    T=T0+p*P; F.append(S(shifts(t,z0+model(ph(t,P,T)),e,q,T)))
F=np.array(F); print("fakes (%d): rms median %.0f min, 5-95%% %.0f-%.0f; share with rms at least as large as real: %.0f%%; quarters off by >1 h, mean %.1f"%(len(F),np.median(F[:,0]),*np.percentile(F[:,0],[5,95]),100*(F[:,0]>=S(r)[0]).mean(),F[:,1].mean()))
