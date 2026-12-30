"""Physically accessible JWST apparent motion for a bound body."""
from plan import *
from scipy.interpolate import CubicHermiteSpline
from astropy.time import Time
from functools import lru_cache
import os
sec=206264.806247
def norm(x):return np.linalg.norm(x,axis=-1)
@lru_cache(None)
def motion():
    f=(R/'webb_ephem.txt').read_text().split('$$SOE')[1].split('$$EOE')[0].strip()
    a=np.array([[float(s.split(',')[j]) for j in [0,2,3,4,5,6,7]] for s in f.splitlines()])
    return CubicHermiteSpline(a[:,0]-2400000.5,a[:,1:4],a[:,4:])
def basis(a,d):
    x,y=np.deg2rad([a,d]);c,s=np.cos,np.sin
    return np.array([[c(y)*c(x),c(y)*s(x),s(y)],[-s(x),c(x),0.],[-s(y)*c(x),-s(y)*s(x),c(y)]])
@lru_cache(1024)
def cone(a,d,mjd,low=20,hi=450):
    tv=Time(mjd,format='mjd',scale='utc').tdb.mjd
    B=basis(a,d)
    ob=B@motion()(tv);vel=B@motion().derivative()(tv)
    z=np.geomspace(low,hi,48)
    R0=norm(ob+z[:,None]*[1,0,0])
    escape=np.sqrt(2*.00029631/R0)*sec/z/24
    center=-vel[1:][None,:]*sec/z[:,None]/24.
    return z,center,escape
def hull_filter(v,org,eps=.045):
    z,c,h=cone(*org[:3])
    e=c[0]/norm(c[0]);u=v@e;w=abs(v@np.array([-e[1],e[0]]))
    loc=(u>-eps)&(u<norm(c[0])+h[0]+eps)&(w<h[0]+eps)
    good=np.zeros(len(v),bool)
    allidx=np.flatnonzero(loc)
    for i in range(0,len(allidx),25000):
        idx=allidx[i:i+25000]
        t=(u[idx,None]-norm(c)[None,:])**2+w[idx,None]**2
        good[idx]=np.min(np.sqrt(t)-h,axis=1)<eps
    return good
