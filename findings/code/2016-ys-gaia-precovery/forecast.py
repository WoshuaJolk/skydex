"""Next close approach of 2016 YS (January 2040) from the two orbits of fit.py, with -1, 0, +1 sigma along the weakest direction of each.
Needs JPL's planet file de440s.bsp (32 MB, https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/) in this folder.
Run: uv run --with numpy,scipy,jplephem python forecast.py      (about two minutes; not part of the offline check)"""
import numpy as np,contextlib,io
with contextlib.redirect_stdout(io.StringIO()): from fit import *
from jplephem.spk import SPK
K=SPK.open('de440s.bsp'); g=np.arange(2457740.,2466400.,.2); emb=K[0,3].compute(g); P=[K[0,10].compute(g),K[0,1].compute(g)+K[1,199].compute(g),K[0,2].compute(g)+K[2,299].compute(g),emb+K[3,399].compute(g),emb+K[3,301].compute(g)]+[K[0,k].compute(g) for k in (4,5,6,7,8)]
S=CubicSpline(g-2400000.5,np.stack([p.T for p in P],1)); t=np.arange(66100.,66290.,.05); earth=S(t)[:,3]
def closest(x):
    def f(q,y): d=S(q)-y[:3]; r=np.sqrt((d*d).sum(1)); return np.r_[y[3:],((GM/r**3)[:,None]*d).sum(0)]
    p=solve_ivp(f,(EPOCH,66295.),x,method='DOP853',rtol=1e-12,atol=1e-6,dense_output=True).sol(t)[:3].T; d=np.linalg.norm(p-earth,axis=1); j=d.argmin(); return t[j],d[j]/AU
s=WEIGHTS['0.5 arcsec, reduced for long runs']; h=STEP
for name,gaia in (('ground only',False),('ground and Gaia',True)):
    y,_=fit(x,s,gaia); w=np.repeat(np.r_[1/s,np.full(m,10. if gaia else 0)],2); r0,_=residuals(y); w=w*np.repeat(np.hypot(*r0.T)<1.5,2); J=slopes(y); C=np.linalg.inv((J*w[:,None]*h).T@(J*w[:,None]*h))*np.outer(h,h); sd=np.sqrt(np.diag(C)); e,V=np.linalg.eigh(C/np.outer(sd,sd)); d=V[:,-1]*e[-1]**.5*sd
    for k in (-1,0,1): a,b=closest(y+k*d); print(f'{name}, {k:+d} sigma: closest to the Earth on MJD {a:.1f} at {b:.4f} au',flush=True)
