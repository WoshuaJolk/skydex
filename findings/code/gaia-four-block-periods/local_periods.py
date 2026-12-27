"""Local frequency sensitivity in each time series. Needs numpy and scipy."""
from pathlib import Path
from collections import defaultdict
import csv
import numpy as np
from scipy.optimize import minimize_scalar

def rows(p):
    with p.open(encoding='utf8') as src:
        yield from csv.DictReader(src)

def series(root):
    paths=sorted(root.glob('ztf_epochs_*.csv'))
    groups=defaultdict(list)
    for path in paths:
        for r in rows(path):
            groups[r['oid']].append((float(r['hjd']),-1000*float(r['mag']),1000*float(r['magerr'])))
    for path in sorted(root.glob('visits*.csv'))+list(root.glob('photometry.csv')):
        for r in rows(path):
            if r.get('band','G')=='G':
                groups[r.get('id',r.get('source_id'))].append((float(r.get('day',r.get('t_day'))),float(r.get('mmag',r.get('brightness'))),float(r['error'])))
    f0={r['source_id']:1440/float(r['period_min']) for r in rows(root/'ztf_targets.csv')}
    use=defaultdict(list)
    for r in rows(root/'ztf_peaks.csv'):
        if abs(float(r['offset_in_resolution_units']))<1:
            use[r['source_id']].append((r['band'],r['oid'],1440/float(r['peak_period_min'])))
    for s in sorted(use):
        if len(use[s])==2:
            for b,oid,f in [('G',s,f0[s])]+sorted(use[s]):
                yield s,b,oid,f0[s],f,np.array(sorted(groups[oid])).T

def fit(t,y,w,f,k=2):
    x=2*np.pi*f*t
    a=np.column_stack([np.ones(len(t))]+[fn(j*x) for j in range(1,k+1) for fn in (np.cos,np.sin)])
    q=a.T*w
    c=np.linalg.solve(q@a,q@y)
    r=y-a@c
    return np.dot(r*w,r),r,np.arctan2(c[2],c[1])/(2*np.pi),c

def refine(data,f,oid,n=400):
    t,y,e=data.copy()
    days,ind=np.unique(np.floor(t),return_inverse=True)
    t-=t.min()
    w=e**-2
    y-=np.average(y,weights=w)
    def best(weight,k=2):
        return f+minimize_scalar(lambda z:fit(t,y,weight,f+z/t[-1],k)[0],bounds=(-.35,.35),method='bounded',options={'xatol':1e-7}).x/t[-1]
    freq=best(w)
    rss,r,_,c=fit(t,y,w,freq)
    h=len(t)//2
    def phase(a):return fit(t[a],y[a],w[a],freq)[2]
    shift=(phase(slice(h,None))-phase(slice(h))+.5)%1-.5
    rng=np.random.default_rng(int(oid))
    samples=np.array([1440/best(w*np.bincount(rng.integers(len(days),size=len(days)),minlength=len(days))[ind]) for _ in range(n)])
    return [len(t),len(days),1440/freq,*np.percentile(samples,[2.5,97.5]),1440/best(w,1),shift,2*np.hypot(*c[1:3]),2*np.hypot(*c[3:5])]

def run(root):
    yield 'source_id band n dates period_min local_low_min local_high_min sine_min phase_shift_cycles fundamental_pp_mmag harmonic_pp_mmag'.split()
    for s,b,oid,f0,f,data in series(root):
        yield [s,b,*[round(float(v),10) for v in refine(data,f,oid)]]

if __name__=='__main__':
    import sys
    for item in run(Path(__file__).resolve().parent):
        print(*item,sep=',',flush=True)

