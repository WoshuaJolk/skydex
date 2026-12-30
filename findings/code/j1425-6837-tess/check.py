"""Recompute sector searches, brightness amplitudes and pixel offsets offline."""
from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import least_squares, minimize_scalar

BASE = Path(__file__).resolve().parent
SECTORS = [11, 12, 38, 39, 65, 99, 100, 101, 102]

def curve(s, ap=1):
    t, y = np.loadtxt(BASE/f's{s}.csv', delimiter=',', skiprows=1, usecols=(0,ap), unpack=True)
    ok = np.isfinite(y)
    return t[ok], y[ok]

def joint():
    # Refine the repeated sector peak, with a single phase and scaled fluxes.
    t, y = np.hstack([(t, v/v.std()) for t,v in map(curve,SECTORS)])
    ls = LombScargle(t,y)
    f, z = ls.autopower(minimum_frequency=1.28,maximum_frequency=1.31,samples_per_peak=18)
    x = f[z.argmax()]
    opt = minimize_scalar(lambda a:-ls.power(a,method='cython'),bounds=(x-0.00004,x+0.00004),
                          method='bounded',options={'xatol':1e-10})
    return 1440/opt.x

def measure(t,y,p):
    # Preserve correlations within each 2-day interval for a descriptive bootstrap.
    ph = 2*np.pi*(t-3000)*1440/p
    M = np.c_[np.ones(len(t)),np.cos(ph),np.sin(ph)]
    b = np.linalg.lstsq(M,y,rcond=None)[0]
    blocks = ((t-t[0])/2).astype(int)
    normal = []
    for j in np.unique(blocks):
        X = M[blocks==j]
        normal.append(np.column_stack([X.T@X, X.T@y[blocks==j]]))
    rng = np.random.default_rng(1425)
    stack = np.array(normal)[rng.integers(len(normal),size=(2000,len(normal)))].sum(axis=1)
    bs = np.linalg.solve(stack[:,:,:3],stack[:,:,3:])[:,:,0]
    interval = np.percentile(np.hypot(bs[:,1],bs[:,2]),[2.5,97.5])
    return np.hypot(*b[1:]), np.arctan2(b[2],b[1])/(2*np.pi)%1, *interval

def locate(s):
    m = np.loadtxt(BASE/'maps.csv',delimiter=',',skiprows=1)
    x,y,c,d,e,n = m[m[:,0]==s,1:].T
    a = np.array([c,d])
    u = a[:,np.hypot(c,d).argmax()]
    v = (u/np.linalg.norm(u))@a
    def model(par):
        i,j,w,h,b = par
        return b+h*np.exp(-.5*((x-i)**2+(y-j)**2)/w**2)-v
    fit = least_squares(model,[x[v.argmax()],y[v.argmax()],.7,v.max(),0],
                        bounds=([-.65,-.65,.38,0,-np.inf],[4.65,4.65,1.3,np.inf,np.inf]))
    B = np.linalg.lstsq(np.c_[x,y,np.ones(len(x))],np.c_[e,n],rcond=None)[0]
    east,north = np.r_[fit.x[:2],1]@B
    return np.hypot(east,north),1-fit.fun.var()/v.var()

def main():
    p = joint()
    print('Refined period (min)', p)
    print('Sector  peak periods small/large  small power at P  semiamplitude phase 95% range  map offset (arcsec) R2')
    for s in SECTORS:
        peaks=[]
        for j in (1,2):
            t,y = curve(s,j)
            f,v = LombScargle(t,y).autopower(minimum_frequency=.2, maximum_frequency=26, samples_per_peak=12)
            peaks.append(1440/f[v.argmax()])
        t,y=curve(s)
        print("Large aperture semi-amplitude",s,round(float(measure(*curve(s,2),p)[0]),3))
        print(s,*[round(float(x),3) for x in [*peaks,LombScargle(t,y).power(1440/p),*measure(t,y,p),*locate(s)]])
if __name__=='__main__':
    main()
