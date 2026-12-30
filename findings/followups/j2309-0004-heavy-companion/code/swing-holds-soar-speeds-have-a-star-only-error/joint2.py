import numpy as np,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import orbit2 as o
from orbit2 import *
print('one K and one mean speed for SDSS and SOAR; SOAR wavelength zero point free within the given range (km/s)')
for n,y,ee in(('published',pv,pe),('re-reduced',v,e)):
    for z in(.01,5,10,20,1e3):
        T_=np.r_[ts,t,0];A=[np.r_[-c1(ts),-c1(t),0],np.r_[1+0*ts,1+0*t,0],np.r_[0*ts,1+0*t,1]]; c,s,x=lsq(A,np.r_[vs,y,0],np.r_[es,ee,z]); r=vs-(-c1(ts)*c[0]+c[1]); q=y-(-c1(t)*c[0]+c[1]+c[2]); print(f'  {n:10s} zero point ±{z:6.1f}: K {c[0]:.1f}±{s[0]:.1f} mean {c[1]:.1f} SOAR shift {c[2]:.1f}  chi2 {x:.1f} (SDSS {((r/es)**2).sum():.1f}, SOAR {((q/ee)**2).sum():.1f}) for 16 dof')
print('K held at 200, SOAR alone, mean free: published chi2, ours:',[round(float((lambda r,w:(w*(r-(r*w).sum()/w.sum())**2).sum())(y+200*c1(t),1/ee**2)),1) for y,ee in((pv,pe),(v,e))])
print('our residuals for K 200:',np.round(v+200*c1(t)+71.4,0))
