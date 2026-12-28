"""Fit with the companion's swing K2 forced; and one star only (K2 0 light 0)"""
import sys;from spec2 import *
from multiprocessing import Pool
S=np.array([1.5,.012,.03,.7,.03])
def job(a):
    K2,h=a;use=None if h=='all' else list(range(h=='odd',len(T),2));z0=np.array([42.7,.62,np.radians(114),-15.6,.28 if K2 else 0.])
    def f(z):q=z0+z*S;l=q[4] if K2 else 0.;return like(np.array([q[0],K2,q[1],q[2],q[3],l]),use=use) if .3<q[1]<.85 and 0<=l<.6 else 1e9
    r=minimize(f,np.zeros(5),method='Nelder-Mead',options=dict(maxfev=170,xatol=.04,fatol=.2,initial_simplex=np.vstack([np.zeros(5),np.eye(5)]),adaptive=True));q=z0+r.x*S;return h,K2,r.fun,q
if __name__=='__main__':
    J=[(k,h) for h in('all','even','odd') for k in(0,20,30,40,45,50,55,60,70,85)]
    with Pool(8) as p:
        for h,k,c,q in p.imap(job,J):print(h,k,'%.1f'%c,'K1 %.1f e %.3f w %.1f gamma %.1f light %.3f'%(q[0],q[1],np.degrees(q[2]),q[3],q[4]),flush=True)
