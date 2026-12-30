"""SDSS orbit held. Can a star drifting across the 1.0 arcsec slit explain the SOAR velocities? Offset of the star from the slit centre follows from its light."""
import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()): from orbit2 import *
from scipy.optimize import brentq
def off(i,A):
    rel=min(L[i]/A,1.); return 0. if rel>=.9999 else brentq(lambda d:slit(d,sg[i])[0]-rel,0,6)
def zz(top,q): return np.array([slit(off(i,top*L[q].max()),sg[i])[1]*KMS for i in np.where(q)[0]])
tops=np.array([1,1.05,1.1,1.2,1.3,1.5,1.8,2.2,3,4])
out={}
def night(y,ee,q,K,g,perm=None):
    m=g-K*c1(t[q]); r=y[q]-m; w=1/ee[q]**2; b=[(float((r**2*w).sum()),0,0)]
    for tp in tops:
        z=zz(tp,q); z=z if perm is None else z[perm]
        for s in(-1,1): b.append((float(((r-s*z)**2*w).sum()),s,float(tp)))
    return b[0][0],min(b[1:]),r
for K,g in((203.8,-71.4),(200,-71.4)):
    for n,y,ee in(('re-reduced',v,e),('published',pv,pe)):
        for nm,q in(('Aug',aug),('Sep',~aug)):
            a,b,r=night(y,ee,q,K,g); print(f'K {K:.0f} mean {g}: {n:10s} {nm} left over',np.round(r).astype(int),f'chi2 without slit {a:.1f}, with slit {b[0]:.1f} for 6 points (direction {b[1]:+d}, centred light {b[2]:.2f} x best frame); model',np.round(b[1]*zz(b[2],q)).astype(int))
# K from SOAR when the slit is allowed for: marginalised over direction and centred light of each night, mean speed from SDSS (-71.4 +- 3.8, +- 5 zero point)
KK=np.arange(120,280,1.); 
for n,y,ee in(('re-reduced',v,e),('published',pv,pe)):
  for nm,use in(('slit allowed',1),('no slit error',0)):
    P=np.zeros(len(KK))
    for gm in np.arange(-91.4,-51,2.):
        pr=np.exp(-.5*((gm+71.4)/6.3)**2)
        l=np.ones(len(KK))
        for q in(aug,~aug):
            m=gm-KK[:,None]*c1(t[q]); w=1/ee[q]**2; s_=0
            Z_=[s*zz(tp,q) for tp in tops for s in(-1,1)] if use else [np.zeros(6)]
            for z in Z_: s_=s_+np.exp(-.5*(((y[q]-m-z)**2*w).sum(1)-0))/len(Z_)
            l=l*s_
        P+=pr*l
    c=np.cumsum(P)/P.sum(); print(f'{n}, {nm}: K {KK[np.searchsorted(c,.5)]:.0f}, 68% {KK[np.searchsorted(c,.16)]:.0f}-{KK[np.searchsorted(c,.84)]:.0f}, 95% {KK[np.searchsorted(c,.025)]:.0f}-{KK[np.searchsorted(c,.975)]:.0f}')
# is the ordering in light special? shuffle the slit shifts within each night
rng=np.random.default_rng(3); 
b0=sum(night(v,e,q,203.8,-71.4)[1][0] for q in(aug,~aug)); sh=[sum(night(v,e,q,203.8,-71.4,rng.permutation(6))[1][0] for q in(aug,~aug)) for _ in range(200)]; print(f'chi2 with the true order of light {b0:.1f}; shuffled order as good in {int((np.array(sh)<=b0).sum())} of 200 (median {np.median(sh):.1f})')
