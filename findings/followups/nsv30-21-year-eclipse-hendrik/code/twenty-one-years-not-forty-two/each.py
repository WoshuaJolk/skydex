"""Time of each old eclipse alone (modern shape shifted), then a line through them"""
import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import clock as c
d=c.d;yr0=d.yr.values.copy();T=[]
for nm,a,b in(('1933-35',1929,1941),('1976-78',1971,1984)):
    k=(yr0>a)&(yr0<b);best=[]
    for s in np.arange(30,95,.01):
        if not(a+1<2018.53-s<b-3):continue
        d['yr']=np.where(k,yr0+s,2030.);best.append((s,c.L(1e5,k).sum() if False else None))
    S=[s for s,_ in best];l=[]
    for s in S:
        x=yr0[k]+s;q=d[k];m=c.N+c.S0(x);from math import erf
        p=.5*(1+np.vectorize(erf)((m-(q.limiting_mag_local.values-.35))/(.3*1.414)));o=np.log(.93*np.exp(-.5*((q.magcal_magdep.fillna(0)-m)/.25)**2)/(.25*2.507)+.07/3);l.append(np.where(q.seen,o,np.log(.99*p+.01)).sum())
    l=np.array(l);S=np.array(S);w=np.exp(l-l.max());m=(S*w).sum()/w.sum();e=((S-m)**2*w).sum()**.5/w.sum()**.5;n=round(m/21.28);T.append((m,e,n));print(nm,'is %.3f +- %.3f yr before the eclipse of 2018-20: %d turns of %.3f +- %.3f yr'%(m,e,n,m/n,e/n))
