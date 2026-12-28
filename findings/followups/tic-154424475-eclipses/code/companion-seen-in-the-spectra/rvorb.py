"""Orbit of the bright star from Gaia's 51 single velocities with the eclipse clock"""
import numpy as np,pandas as pd
import spec2
from scipy.optimize import least_squares
d=pd.read_csv('rv_1984069870493477120.csv');ok=d.rv_validity_flag.values==True;t=d.obs_time_rv.values-1802.5;v=d.radial_velocity.values;e=d.radial_velocity_error.values
def fit(k,jit=0.):
    b=None
    for w in np.radians([60,110,150]):
        def f(p):
            spec2.T=t[k];q=np.array([p[0],0,np.clip(np.hypot(p[1],p[2]),0,.95),np.arctan2(p[2],p[1]),p[3],0]);return (spec2.vel(q)[0]-v[k])/np.hypot(e[k],jit)
        r=least_squares(f,[38,.66*np.cos(w),.66*np.sin(w),-14.5],x_scale=[1,.02,.02,1])
        if b is None or r.cost<b.cost:b=r
    p=b.x;C=np.linalg.inv(b.jac.T@b.jac);g=np.random.default_rng(1).multivariate_normal(p,C,4000);E=np.hypot(g[:,1],g[:,2]);W=np.degrees(np.arctan2(g[:,2],g[:,1]));fm=1.0361e-7*(1-E**2)**1.5*g[:,0]**3*45.0943
    return b,'chi2 %.1f of %d K1 %.2f+-%.2f e %.4f+-%.4f w %.1f+-%.1f gamma %.2f f(M) %.4f+-%.4f'%(2*b.cost,k.sum()-4,p[0],g[:,0].std(),np.hypot(p[1],p[2]),E.std(),np.degrees(np.arctan2(p[2],p[1])),W.std(),p[3],np.median(fm),fm.std())
if __name__=='__main__':
    b,s=fit(ok);print(s);r=b.fun;print('largest misses',np.sort(abs(r))[-4:].round(1))
