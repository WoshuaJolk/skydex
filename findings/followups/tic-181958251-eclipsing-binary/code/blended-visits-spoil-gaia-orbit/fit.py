"""Masses straight from all 32 spectra; no velocities used. K1 K2 ecosw esinw light2 shift(min)"""
from orb import *
import multiprocessing as mp,time,sys
from scipy.optimize import minimize
Z0=np.array([87.,80.4,.001,.001,.47,0.]);DZ=[3,3,.02,.02,.03,12]
def full(z):
    e=max(np.hypot(z[2],z[3]),1e-9);return [z[0],z[1],e,np.arctan2(z[3],z[2]),-13.7,z[4],z[5]]
def mass(z):
    e=np.hypot(z[2],z[3]);q=1.0361e-7*(1-e*e)**1.5*(z[0]+z[1])**2*P;return q*z[1],q*z[0]
def run(a):
    nm,use,z,mf=a
    def f(z):
        if np.hypot(z[2],z[3])>.6 or not(20<z[0]<200 and 20<z[1]<200 and .1<z[4]<.9):return 1e7
        return like(full(z),use=use)
    z=np.array(z,float);r=minimize(f,z,method='Nelder-Mead',options=dict(maxfev=mf,xatol=1e-3,fatol=.05,initial_simplex=np.vstack([z]+[z+np.eye(6)[i]*DZ[i] for i in range(6)])));return nm,r.fun,r.x,mass(r.x)
if __name__=='__main__':
    al=np.arange(len(T));ph=((T-T0)/P)%1;bl=np.isnan(Z['D'][:,0]);J=[('all spectra',al,Z0,420),('only the 22 split visits',al[~bl],Z0,300),('start K=60',al,[60,60,.05,0,.5,0],420),('start e=.2',al,[95,75,.2,.1,.4,30],420),('first half',al[:16],Z0,300),('second half',al[16:],Z0,300),('odd',al[::2],Z0,300),('even',al[1::2],Z0,300),('blended 10 only',al[bl],Z0,300)]
    t=time.time()
    with mp.Pool(9) as q:
        for n,f,z,m in q.imap(run,J,chunksize=1):print('%-26s %.1f K %.1f %.1f e %.3f light2 %.3f shift %+.0f min  masses %.3f %.3f'%(n,f,z[0],z[1],np.hypot(z[2],z[3]),z[4],z[5],*m),flush=True)
    r=like(full(Z0),out=True);print('chi2 per point by visit',np.round(r[2],2),time.time()-t)
