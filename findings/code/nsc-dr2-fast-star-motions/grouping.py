"""NSC DR2 grouping re-implemented for one star, and the outcome classes. Source: astro-datalab/nsc, python/nsc_instcal_combine_cluster.py at 78b3141, functions
hybridcluster() and seqcluster(), unchanged from 2020-05-20 to the last combine commit of 2020 (2020-07-11) and equivalent in today's python/nsc/combine.py.
As coded: (1) DBSCAN, eps = max(3 x median of sqrt(raerr^2+decerr^2), 0.3"), min_samples 3; (2) leftovers, one exposure at a time, are matched to the nearest
centre within max(3 x own error, eps), else they open a new object. The labels of (2) are then offset by max+1, so a leftover that matches a DBSCAN centre becomes
a separate object at the same place instead of joining it. joined=True gives the behaviour the paper describes."""
import numpy as np
from sklearn.cluster import DBSCAN
from common import *
def group(x,y,ex,ey,expo,eps,joined=False):
    n=len(x); lab=DBSCAN(eps=eps,min_samples=3).fit(np.c_[x,y]).labels_.astype(int) if n>=3 else np.full(n,-1); K=lab.max()+1
    wx,wy=1/ex**2,1/ey**2; cen=[((x[lab==k]*wx[lab==k]).sum()/wx[lab==k].sum(),(y[lab==k]*wy[lab==k]).sum()/wy[lab==k].sum()) for k in range(K)]; out=lab.copy(); err=np.hypot(ex,ey)
    for i in sorted(np.where(lab<0)[0],key=lambda i:expo[i]):
        d=[np.hypot(x[i]-a,y[i]-b) for a,b in cen]; j=int(np.argmin(d)) if d else -1
        if j<0 or d[j]>max(3*err[i],eps): cen.append((x[i],y[i])); j=len(cen)-1
        out[i]=j if joined or j>=K else 10000+j
    return out
def slope(t,x,e):
    w=1/e**2; tb=(w*t).sum()/w.sum(); q=(w*(t-tb)**2).sum(); return ((w*(t-tb)*x).sum()/q*1000,1000/math.sqrt(q)) if q>0 else (float('nan'),float('nan'))
def classify(s,E):
    """E: catalogue entries holding at least one on-path detection: dict(non=on-path detections, ndet, pmra, pmdec, pmraerr, pmdecerr) in mas/yr. One class per star, tested in this order:
    absent; correct = any entry with ndet>=3, at least half of them on the path, vector error <= min(max(3 sigma, 0.1 pm), max(0.2 pm, 50 mas/yr));
    split = the largest entry holds under 80 % of the on-path detections; none = largest entry has no motion; wrong = it has one, and it disagrees."""
    if not E: return 'absent'
    pm=math.hypot(s['pmra'],s['pmdec'])
    for e in E:
        if e['ndet']<3 or 2*e['non']<e['ndet'] or not np.isfinite([e['pmra'],e['pmdec'],e['pmraerr'],e['pmdecerr']]).all(): continue
        sg=math.sqrt(e['pmraerr']**2+e['pmdecerr']**2+s['pmra_error']**2+s['pmdec_error']**2+2*5.**2)
        if math.hypot(e['pmra']-s['pmra'],e['pmdec']-s['pmdec'])<=min(max(3*sg,.1*pm),max(.2*pm,50)): return 'correct'
    b=max(E,key=lambda e:e['non'])
    if b['non']<.8*sum(e['non'] for e in E): return 'split'
    return 'wrong' if np.isfinite([b['pmra'],b['pmdec']]).all() else 'none'
def simulate(s,mjd,ex,ey,expo,eps,rng,draws=25,joined=False,noise=True):
    """share of noise draws in each predicted class, for the star's true path sampled at its real detection dates"""
    px,py=path(s,mjd); sx,sy=np.hypot(ex,SYS),np.hypot(ey,SYS); t=mjd/YR; c=collections.Counter(); ne=[]
    for _ in range(draws if noise else 1):
        x=px+(rng.normal(0,sx) if noise else 0); y=py+(rng.normal(0,sy) if noise else 0); L=group(x,y,ex,ey,expo,eps,joined); E=[]
        for k in set(L):
            m=L==k; n=int(m.sum()); a,ea=slope(t[m],x[m],sx[m]) if n>1 else (float('nan'),)*2; b,eb=slope(t[m],y[m],sy[m]) if n>1 else (float('nan'),)*2; E.append(dict(non=n,ndet=n,pmra=a,pmdec=b,pmraerr=ea,pmdecerr=eb))
        c[classify(s,E)]+=1; ne.append(sum(e['non']>=2 for e in E))
    N=sum(c.values()); return {k:v/N for k,v in c.items()},float(np.mean(ne))
import collections
if __name__=='__main__':   # synthetic checks only
    rng=np.random.default_rng(1); s=dict(ra=30.,dec=-20.,parallax=0.,pmra=0.,pmdec=0.,pmra_error=.1,pmdec_error=.1)
    def case(v,mjd): mjd=np.array(mjd,float); e=np.full(len(mjd),.03); return simulate(dict(s,pmra=v*1000),mjd,e,e,[f'{i:04d}' for i in range(len(mjd))],.4,rng)
    yearly=[57000+365*y+d for y in range(5) for d in(0,3,9,30)]; dense=[57000+30*k for k in range(60)]
    for v in(0.,.2,.38,.6,1.,3.): print(v,'yearly',case(v,yearly),'monthly',case(v,dense))
    f=dict(pmraerr=5.,pmdecerr=5.); S=dict(s,pmra=600.); g=lambda *a:classify(S,[dict(f,non=n,ndet=d,pmra=p,pmdec=q) for n,d,p,q in a]); nan=float('nan')
    assert [g(),g((9,9,610,5)),g((9,9,0,0)),g((9,9,nan,nan)),g((4,4,0,0),(5,5,20,0)),g((2,9,600,0),(7,7,0,0))]==['absent','correct','wrong','none','split','split']; print('class checks passed')
