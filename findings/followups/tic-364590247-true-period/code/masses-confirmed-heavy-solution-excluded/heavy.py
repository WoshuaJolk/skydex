"""Best fit when the heavier star is forced to a given mass"""
from orb import *
from scipy.optimize import minimize
import multiprocessing as mp
def one(M1):
    def f(z):
        k,a,b,l=z;e=np.hypot(a,b)
        if e>.95 or not(.5<k<1.6 and .15<l<.85):return 1e6+1e5*e
        # K1/K2=k ; M1 sin3i fixes the size
        K2=(M1/(1.0361e-7*(1-e*e)**1.5*P*(1+k)**2))**(1/3);return like([k*K2,K2,e,np.arctan2(b,a),23.,l])
    B=min((minimize(f,z,method='Nelder-Mead',options=dict(maxfev=190,xatol=1e-3,fatol=.05,initial_simplex=np.vstack([z]+[np.array(z)+np.eye(4)[i]*[.05,.04,.04,.03][i] for i in range(4)]))) for z in([.957,.557,.551,.477],[.957,.6,.62,.48])),key=lambda r:r.fun);return M1,B.fun,B.x
def light(m,z):  # sky speed at the eclipse -> sum of radii (2.52 Suns at 129.6 km/s, from ecl.py) -> brightness of two stars of solar surface at 263.9 pc
    e=np.hypot(z[1],z[2]);K2=(m/(1.0361e-7*(1-e*e)**1.5*P*(1+z[0])**2))**(1/3);v=(1+z[0])*K2*(1+z[2]);R=2.52*v/129.6;return 'sum of radii %.2f'%R,'expected G %.2f (seen 10.46)'%(4.67-2.5*np.log10(R*R/2)+5*np.log10(26.39))
if __name__=='__main__':
    with mp.Pool(8) as q:
        R=q.map(one,[.9,1.034,1.15,1.3,1.5,1.7,2.,2.3],chunksize=1)
    v=min(r[1] for r in R)
    for m,f,z in R:print('M1 sin3i %.2f: worse by %.1f'%(m,f-v),'e %.3f'%np.hypot(z[1],z[2]),*light(m,z))
