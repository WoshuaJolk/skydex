"""Independent ZTF peak selection in each band. Python 3, NumPy, SciPy, Astropy."""
from pathlib import Path
from collections import defaultdict
import csv
import numpy as np
from scipy.optimize import minimize_scalar
from astropy.timeseries import LombScargle

def peak(a,upper):
    t,y,e=np.asarray(a).T
    t-=t.min()
    width=1/t.max()
    step=width/6
    ls=LombScargle(t,y,e)
    best=[]
    # Search the entire specified interval without supplying a target frequency.
    for start in np.arange(3,upper,step*180000):
        freq=start+step*np.arange(min(180000,int(np.ceil((upper-start)/step))))
        p=ls.power(freq,method='fast',assume_regular_frequency=True,
                   method_kwds={'trig_sum_kwds':{'oversampling':6}})
        local=np.flatnonzero((p>=np.r_[-np.inf,p[:-1]]) & (p>=np.r_[p[1:],-np.inf]))
        best.extend((p[k],freq[k]) for k in local[np.argsort(p[local])[-10:]])
    opt=[]
    for _,f in sorted(best,reverse=True)[:12]:
        sol=minimize_scalar(lambda v:-ls.power(v,method='cython'),
                            bounds=(max(3,f-2*step),min(upper,f+2*step)),
                            method='bounded',options={'xatol':1e-11})
        opt.append((-sol.fun,sol.x))
    power,f=max(opt)
    return f,power,width

def search(root):
    by_oid=defaultdict(list)
    for src in sorted(root.glob('ztf_epochs_*.csv')):
        for row in csv.DictReader(src.open()):
            by_oid[row['oid']].append([float(row[k]) for k in ('hjd','mag','magerr')])
    for r in csv.DictReader((root/'ztf_targets.csv').open()):
        sid,oid=r['source_id'],r['oid']
        p=float(r['period_min'])
        upper=1500 if p<3 else 500
        f,power,width=peak(sorted(by_oid[oid]),upper)
        yield [sid,r['band'],oid,3,upper,round(float(f),9),round(float(1440/f),9),
               round(float(power),6),round(float((f-1440/p)/width),4)]
if __name__=='__main__':
    for row in search(Path(__file__).resolve().parent):
        print(*row,flush=True)

