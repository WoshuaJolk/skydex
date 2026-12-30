"""Repeat searches from the reduced data. Time is BTJD. Positive y means fainter."""
from pathlib import Path
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
root=Path(__file__).resolve().parent
sectors=[43,44,45,71,72,1751]

def get(tag):
    if tag.startswith('s'):
        t,y=np.loadtxt(root/(tag+'.csv'),delimiter=',',skiprows=1).T
        return t,-y
    a=np.genfromtxt(root/('gaia.csv' if tag=='G' else 'ztf.csv'),delimiter=',',names=True,dtype=None,encoding='ascii')
    if tag=='G':return a['btjd'],a['G']
    u=a[a['band']==tag]
    return u['btjd'],u['mag']

def peak(t,y):
    ls=LombScargle(t,y)
    grid,power=ls.autopower(minimum_frequency=.4,maximum_frequency=72,samples_per_peak=8)
    j=power.argmax()
    step=grid[1]-grid[0]
    opt=minimize_scalar(lambda f:-ls.power(f,method='cython'),bounds=(grid[j]-step,grid[j]+step),method='bounded',options={'xatol':1e-10})
    return 1440/opt.x,-opt.fun

def fit(t,y,P):
    a=(t-3000)*1440/P*2*np.pi
    m=np.array([np.ones(len(t)),np.cos(2*a),np.sin(2*a),np.cos(4*a),np.sin(4*a),np.cos(a),np.sin(a)]).T
    b=np.linalg.lstsq(m,y,rcond=None)[0]
    return b,np.hypot(*b[1:3]),np.hypot(*b[-2:]),np.arctan2(b[-1],b[-2])/(2*np.pi)%1

def test(t,y,P,phi,seed):
    # Project the full-cycle term onto the direction measured in ZTF r.
    # Resample whole one-day time blocks and repeat the fit.
    def contrast(ix):
        b=fit(t[ix],y[ix],P)[0]
        return 2*b[-2:]@np.array([np.cos(2*np.pi*phi),np.sin(2*np.pi*phi)])
    rng=np.random.default_rng(seed)
    day=np.floor(t).astype(int)
    blocks=[np.where(day==j)[0] for j in np.unique(day)]
    vals=[contrast(np.concatenate([blocks[k] for k in rng.integers(len(blocks),size=len(blocks))])) for _ in range(1000)]
    return np.r_[contrast(slice(None)),np.percentile(vals,[2.5,97.5])]

if __name__=='__main__':
    t,y=get('zr')
    P=2*peak(t,y)[0]
    phase=fit(t,y,P)[-1]
    print('ZTF r double period (min), reference phase',P,phase)
    for j,tag in enumerate(['zr','zg','G']+['s'+str(s) for s in sectors]):
        t,y=get(tag)
        print(tag,len(t),'blind peak, power',np.round(peak(t,y),7),'semiamplitudes half and full, full phase',np.round(fit(t,y,P)[1:],4))
        if tag in ['zr','s71','s72','s43','s44','s45']:
            print('contrast and day bootstrap interval',np.round(test(t,y,P,phase,3376+j),4))
        if tag=='zr':
            for k in np.array_split(np.argsort(t),2):
                print('r half',np.round(peak(t[k],y[k]),7),np.round(fit(t[k],y[k],P)[1:],4))

# Extra checks on sampling concentration and simultaneous fits.
if __name__=='__main__':
    t,y=get('zr')
    days,counts=np.unique(np.floor(t),return_counts=True)
    biggest=days[counts.argmax()]
    print('nights, most sampled day, count',len(days),biggest,counts.max())
    for label,m in [('busiest day',np.floor(t)==biggest),('omit busiest day',np.floor(t)!=biggest),
                     ('omit two busiest days',~np.isin(np.floor(t),days[np.argsort(-counts)[:2]]))]:
        print(label, m.sum(),np.round(peak(t[m],y[m]),7),np.round(fit(t[m],y[m],P)[1:],4))
    for tag in ['s71','s72']:
        tt,yy=get(tag)
        for part in np.array_split(np.arange(len(tt)),2):
            print(tag,'half', np.round(fit(tt[part],yy[part],P)[1:],4))
