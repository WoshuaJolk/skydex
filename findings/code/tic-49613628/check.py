"""Check frequencies on the two stars and in two TESS apertures."""
from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar, least_squares
base=Path(__file__).resolve().parent
sectors=[6,33,87,107,108,109,110]
def series(s,j=1):
    t,y=np.loadtxt(base/f's{s}.csv',delimiter=',',skiprows=1,usecols=(0,j),unpack=True)
    return t,y/np.std(y)
def peak(t,y,lo=.2,hi=12):
    ls=LombScargle(t,y)
    fr,p=ls.autopower(minimum_frequency=lo,maximum_frequency=hi,samples_per_peak=8)
    f=fr[p.argmax()]
    dx=fr[1]-fr[0]
    fit=minimize_scalar(lambda x:-ls.power(x,method='cython'),bounds=(f-dx,f+dx),method='bounded',options={'xatol':1.e-10})
    return 1440/fit.x,-fit.fun
def design(t,p):
    q=(t[:,None]-3000)*2*np.pi*1440/np.asarray(p)
    return np.c_[np.ones(len(t)),np.cos(q),np.sin(q)]
def search(ss,j):
    t,y=np.hstack([series(s,j) for s in ss])
    pp=[]
    for k in range(5):
        M=design(t,pp)
        v=y-M@np.linalg.lstsq(M,y,rcond=None)[0]
        pp.append(peak(t,v)[0])
    return np.array(pp)
def locate(z):
    x,y,c,d,e,n=z[:,2:].T
    a=np.array([c,d])
    u=a[:,np.hypot(c,d).argmax()]
    v=(u/np.linalg.norm(u))@a
    def residual(q):
        i,j,w,h,b=q
        return b+h*np.exp(-.5*((x-i)**2+(y-j)**2)/w**2)-v
    fit=least_squares(residual,[x[v.argmax()],y[v.argmax()],.7,v.max(),0],bounds=([-.65,-.65,.38,0,-np.inf],[4.65,4.65,1.3,np.inf,np.inf]))
    B=np.linalg.lstsq(np.c_[x,y,np.ones(len(x))],np.c_[e,n],rcond=None)[0]
    pos=np.r_[fit.x[:2],1]@B
    return [*pos,1-fit.fun.var()/v.var()]
def main():
    print('Gaia DR4 feature period',1440/.9259673)
    for i in ['2898574819919884544','2898574751200406016']:
        t,y=np.loadtxt(base/(i+'.csv'),skiprows=1,delimiter=',',unpack=True)
        print(i,len(t),peak(t,y,.1,25),LombScargle(t,y).power(1440/1555.33))
    for j in (1,2):
        for ss in (sectors,sectors[:3],sectors[3:]):
            print(j,ss,np.round(search(ss,j),4))
    a=np.loadtxt(base/'maps.csv',delimiter=',',skiprows=1)
    for p in np.unique(a[:,1]):
        v=np.array([locate(a[(a[:,1]==p)&(a[:,0]==s)]) for s in sectors])
        z=v[v[:,2]>.8]
        if len(z):print(p,len(z),np.round(np.median(z,axis=0),2))
    for s in sectors:
        print(s,*(round(peak(*series(s,j))[0],2) for j in (1,2)))
if __name__=='__main__':main()
