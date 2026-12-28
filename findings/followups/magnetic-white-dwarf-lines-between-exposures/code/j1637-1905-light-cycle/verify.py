"""Period tests for J1637+1905. Run with python verify.py; see README.md."""
from pathlib import Path
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parent
def read(name):
    return np.genfromtxt(ROOT / name, delimiter=',', names=True, dtype=None, encoding='utf8')
phot = read('photometry.csv')
spec = read('spectroscopy.csv')
bands = {b: phot[phot['band']==b] for b in ['G','zg','zr','zi']}

def search(d):
    t, y, s = (d[k] for k in ['t','bright','err'])
    ls = LombScargle(t,y,s)
    freq = np.arange(.2,30,.15/np.ptp(t))
    power = ls.power(freq,method='fast')
    peaks = np.where((power[1:-1]>power[2:])&(power[1:-1]>power[:-2]))[0]+1
    top = peaks[np.argsort(power[peaks])[-8:]]
    step = freq[1]-freq[0]
    res = min((minimize_scalar(lambda x:-ls.power(x,method='cython'),
            bounds=(freq[i]-step,freq[i]+step),method='bounded',options={'xatol':1.e-11})
            for i in top),key=lambda r:r.fun)
    return 1440/res.x,-res.fun

def fit(d, f, count=1):
    t,y,s=(d[k] for k in ['t','bright','err'])
    a=2*np.pi*f*t
    X=np.column_stack([np.ones_like(t),np.cos(a),np.sin(a)])
    w=count/s**2
    c=np.linalg.solve((X.T*w)@X,X.T@(w*y))
    return np.dot(w,(y-X@c)**2),c

def joint(data, f0, mult=None):
    if mult is None: mult=[1]*len(data)
    def objective(f):
        return sum(fit(d,f,m)[0] for d,m in zip(data,mult))
    a=minimize_scalar(lambda x:objective(f0+x),bounds=(-.00007,.00007),
                      method='bounded', options={'xatol':1e-11})
    f=f0+a.x
    coeff=np.array([fit(d,f,m)[1] for d,m in zip(data,mult)])
    phase=np.arctan2(coeff[:,2],coeff[:,1])/(2*np.pi)
    return f,phase,2*np.hypot(coeff[:,1],coeff[:,2])

def run(draws=1000):
    result={}
    for b,d in bands.items():
        result[b]=search(d)
        print(b,len(d),'full (min, power)',np.round(result[b],7),
              'halves',np.round([search(h)[0] for h in np.array_split(d,2)],6))
    data=[bands[k] for k in ['G','zg','zr']]
    f0=1440/np.median([result[b][0] for b in ['G','zg','zr']])
    f,p,amp=joint(data,f0)
    print('joint min, phases of maximum, amplitudes pp',1440/f,p,amp)
    print('i power here',LombScargle(*[bands['zi'][k] for k in ['t','bright','err']]).power(f))
    t=spec['t']
    y=spec['change']
    e=spec['change_error']
    print('nightly weighted means', [np.average(y[m],weights=e[m]**-2)
                                    for m in [t<t.mean(),t>t.mean()]])
    pred=(t*f-p[1])%1
    print('SDSS phases from ZTF g',pred)
    # Shared resampling of ZTF nights; independent Gaia daily blocks.
    days=[np.floor(d['t']).astype(int) for d in data]
    z=np.unique(np.r_[days[1],days[2]])
    g=np.unique(days[0])
    idx=[np.searchsorted(v,d) for v,d in zip([g,z,z],days)]
    rng=np.random.default_rng(1637)
    out=[]
    for _ in range(draws):
        a,b=[np.bincount(rng.integers(len(v),size=len(v)),minlength=len(v)) for v in (g,z)]
        fb,pb,_=joint(data,f,[m[i] for m,i in zip([a,b,b],idx)])
        out.append(np.r_[1440/fb,((t*fb-pb[1]-pred+.5)%1)-.5])
    print('16,50,84 percentiles of period (min), phase offsets (cycles)')
    print(np.percentile(out,[16,50,84],axis=0))
    for k in ['G','zg','zr']:
        fb=1440/result[k][0]
        c=fit(bands[k],fb)[1]
        print(k,'separate extrapolation', (t*fb-np.arctan2(c[2],c[1])/(2*np.pi))%1)
    def chi(A):
        m=A/e[:,None]
        return np.sum((m@np.linalg.lstsq(m,y/e,rcond=None)[0]-y/e)**2)
    a=2*np.pi*pred
    print('SDSS chi2 constant, night means, fixed frequency free phase')
    print(chi(np.ones((5,1))),chi(np.column_stack([t<t.mean(),t>t.mean()])),
          chi(np.column_stack([np.ones(5),np.cos(a),np.sin(a)])))
    return f,p,amp,pred

if __name__=='__main__':
    run()

