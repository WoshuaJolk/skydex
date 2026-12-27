"""Recompute the period, colour and neighbour tests and the TESS sector contrasts."""
from pathlib import Path
import json,numpy as np
from scipy.optimize import minimize_scalar
from astropy.timeseries import LombScargle
D=Path(__file__).resolve().parent
secs=(65,66,93,100,102,103)
def fit(t,y,f,k=1):
    a=np.column_stack([np.ones(len(t))]+[op(2*np.pi*j*t*f) for j in range(1,k+1) for op in (np.cos,np.sin)])
    co=np.linalg.lstsq(a,y,rcond=None)[0]
    return np.sum((a@co-y)**2),np.arctan2(co[2],co[1])/(2*np.pi)%1
def period(t,y,k):
    l=LombScargle(t,y)
    grid,p=l.autopower(minimum_frequency=8,maximum_frequency=24,samples_per_peak=12)
    m=grid[p.argmax()]
    delta=.45/np.ptp(t)
    return minimize_scalar(lambda f:fit(t,y,f,k)[0],bounds=(m-delta,m+delta),method='bounded',options={'xatol':1e-12}).x
def source():
    a=np.genfromtxt(D/'gaia.csv',delimiter=',',names=True)
    t,y=a['g_obs_time'],a['g_flux']
    f=period(t,y,3)
    return a,f,fit(t,y,f)[1]
def masks(p):
    return abs(p-.5)<.12,abs(p-.5)>.28
def calc():
    a,f,z=source()
    t=a['g_obs_time']
    b,h=masks((t*f-z+.5)%1)
    out=dict(gaia_minutes=1440/f,visits=len(t),span_days=np.ptp(t),magnitude_contrast={},tess={})
    for band in ('bp','g','rp'):
        mag=a[band+'_mag']
        sel=np.isfinite(mag)&(a[band+'_flux_over_error']>5)
        out['magnitude_contrast'][band]=np.median(mag[h&sel])-np.median(mag[b&sel])
    nt,ny=np.loadtxt(D/'near.csv',delimiter=',',skiprows=1).T
    j=np.argmin(abs(nt[None,:]-t[:,None]),axis=1)
    keep=abs(nt[j]-t)<.0004
    assert len(set(j[keep]))==keep.sum()
    out['paired']=int(keep.sum())
    out['paired_bright_minus_faint']=[np.median(y[b&keep])-np.median(y[h&keep]) for y in [a['g_flux'],ny[j]]]
    rng=np.random.default_rng(7303)
    for s in secs:
        x,y,v=np.loadtxt(D/f's{s}.csv',delimiter=',',skiprows=1).T
        b,h=masks((x*f-z+.5)%1)
        contrasts=[]
        for day in np.unique(np.floor(x)):
            m=np.floor(x)==day
            if min((b&m).sum(),(h&m).sum())>=25:
                contrasts.append(v[b&m].mean()-v[h&m].mean())
        ci=np.percentile(rng.choice(contrasts,(3000,len(contrasts))).mean(1),[2.5,97.5])
        r=dict(n=len(x),days=len(contrasts),contrast=np.mean(contrasts),interval=ci.tolist())
        if s<=66:
            r['peak_minutes']=1440/period(x,y,1)
            image=np.loadtxt(D/f'map{s}.csv',delimiter=',')
            r['peak_xy']=[int(i)for i in np.unravel_index(image.argmax(),image.shape)[::-1]]
        out['tess'][s]=r
    return out
if __name__=='__main__':print(json.dumps(calc(),indent=2))
