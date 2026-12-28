"""Run from the sample directory. Requires numpy, scipy, astropy."""
from pathlib import Path
import json,csv
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
root=Path(__file__).resolve().parent
def search(f):
    with f.open() as h: data=list(csv.DictReader(h))
    result={}
    for b in ['zg','zr','both']:
        rows=[r for r in data if b=='both' or r['filtercode']==b]
        t,y,e=np.array([[float(i[k]) for k in ['hjd','mag','magerr']] for i in rows]).T
        oid=np.array([i['oid'] for i in rows])
        t=t-min(t)
        for o in np.unique(oid):
            ii=oid==o
            y[ii]-=np.average(y[ii],weights=e[ii]**-2)
        baseline=np.ptp(t)
        ls=LombScargle(t,y,e)
        df=1/(8*baseline)
        count=int((720-8)/df)+1
        cand=[]
        for start in range(0,count,250000):
            freq=8+np.arange(start,min(count,start+250000))*df
            power=ls.power(freq,method='fast',assume_regular_frequency=True,method_kwds={'trig_sum_kwds':{'oversampling':8}})
            loc=np.nonzero((power[1:-1]>power[:-2])&(power[1:-1]>=power[2:]))[0]+1
            ix=np.r_[0,loc[np.argsort(power[loc])[-8:]],len(power)-1]
            cand.extend(freq[ix])
        w=np.asarray(cand)
        exact=ls.power(w,method='cython')
        best=max(((-opt.fun,opt.x) for opt in [minimize_scalar(lambda x:-ls.power(x,method='cython'),bounds=(max(8,f0-df),min(720,f0+df)),method='bounded',options={'xatol':1e-10}) for f0 in w[np.argsort(exact)[-5:]]]))
        result[b]={'N':len(t),'baseline_d':float(baseline),'best_min':float(1440/best[1]),'power':float(best[0])}
    return result
if __name__=='__main__':
    answer={}
    for f in sorted((root/'ztf').glob('*.csv')):
        answer[f.stem]=search(f)
        print(f.stem,[(n,round(r['best_min'],7),round(r['power'],4)) for n,r in answer[f.stem].items()],flush=True)
    (root/'peaks.json').write_text(json.dumps(answer,indent=2),encoding='utf8')
