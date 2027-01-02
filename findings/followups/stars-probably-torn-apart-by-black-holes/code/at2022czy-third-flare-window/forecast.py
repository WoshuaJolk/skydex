"""When would the next flare start if the same star keeps coming back, and do the 2026 images leave room for it?
usage: forecast.py start1 err1 start2 err2   (MJD of the two flare starts)
Spread of the next interval P3/P2:
  'orbit'  : change of orbital energy by a kick of up to the star's escape speed, either sign, for the black-hole mass from the galaxy
  'family' : scatter among known repeaters - 4 of 5 steady (few per cent), 1 of 5 (eRASSt J0456-2037) changes by 15-25 per cent a cycle"""
import numpy as np,sys
import datetime
s1,e1,s2,e2=map(float,sys.argv[1:5] if len(sys.argv)>4 else (59616.5,2.5,60444.5,4.5));rng=np.random.default_rng(4);n=200000;z=.1079
iso=lambda m:(datetime.date(1858,11,17)+datetime.timedelta(int(round(m)))).isoformat()
P=rng.normal(s2,e2,n)-rng.normal(s1,e1,n);S2=rng.normal(s2,e2,n)
M=10**rng.normal(6.5,.45,n)
G=6.674e-8;Ms=1.989e33;Pr=P.mean()*86400/(1+z);a=(G*M*Ms*Pr**2/4/np.pi**2)**(1/3);eps=G*M*Ms/2/a
kick=rng.uniform(-1,1,n)*(6.18e7)**2/2*rng.uniform(0,1,n)          # specific energy, fraction 0-1 of the Sun's escape energy
r=np.where(eps-kick>0,(np.maximum(1-kick/eps,1e-3))**-1.5,np.nan)
steady=rng.random(n)<.8;fam=np.where(steady,np.exp(rng.normal(0,.04,n)),1+rng.choice([-1,1],n,p=[.7,.3])*rng.uniform(.15,.25,n))
print('interval %.0f +- %.0f d observed, %.0f d in the galaxy frame; orbit size %.0f/%.0f/%.0f AU (16/50/84%%)'%(P.mean(),P.std(),Pr/86400,*(np.percentile(a,[16,50,84])/1.496e13)))
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import flares as T
g=np.arange(60900,61800,5.);res=[T.size(x,T.t24,T.f24)[:2] for x in g]
def like(start,size):   # likelihood ratio against no flare
    A=np.interp(start,g,[max(x[0],0) if np.isfinite(x[0]) else 0 for x in res]);E=np.interp(start,g,[x[1] if np.isfinite(x[0]) and x[1]>0 else 1e3 for x in res]) # a deficit is not counted as evidence
    return np.exp(-.5*((size-A)**2-A**2)/E**2)
TODAY=61406.
for nm,R in (('orbit',r),('family',fam)):
    s3=S2+P*R;ok=np.isfinite(s3);print(nm,'P3/P2 5-95%%: %.2f-%.2f'%tuple(np.nanpercentile(R,[5,95])),'start of flare 3: median',iso(np.nanmedian(s3)),'68%',*[iso(x) for x in np.nanpercentile(s3,[16,84])],'90%',*[iso(x) for x in np.nanpercentile(s3,[5,95])])
    for sz,lab in ((rng.lognormal(0,.5,n),'size like 2024, spread x1.65'),(np.full(n,2.8),'as bright as 2022'),(np.full(n,.35),'a third of 2024')):
        w=np.where(ok,np.clip(like(np.where(ok,s3,61000),sz),0,1),0);o=np.argsort(s3[ok]);c=np.cumsum(w[ok][o]);ss=s3[ok][o]
        print('   ',lab,': still allowed %.2f of the forecast;'%(w.sum()/ok.sum()),'if so, started before today %.2f'%(w[ok][s3[ok]<TODAY].sum()/w.sum()),'68% of starts left',*[iso(x) for x in np.interp([.16,.5,.84],c/c[-1],ss)])
