"""Repeat the Gaia blind searches from derived photometry; check the survey summaries."""
from pathlib import Path
import csv
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar

D = Path(__file__).resolve().parent
def read(f):
    with (D/f).open(encoding='utf-8-sig') as stream:
        return list(csv.DictReader(stream))

def search(t,y,e):
    ls = LombScargle(t,y,e)
    w = 1/np.ptp(t)
    f = np.arange(.05,100,w/6)
    p = ls.power(f, method="fast",assume_regular_frequency=True,
                 method_kwds={"trig_sum_kwds":{"oversampling":6}})
    peaks = []
    for j in np.argsort(-p)[:20]:
        if any(abs(f[j]-v)<.55*w for _,v in peaks):
            continue
        opt = minimize_scalar(lambda v:-ls.power(v,method="cython"),method='bounded',
                              bounds=(f[j]-.24*w,f[j]+.24*w),options={'xatol':1e-10})
        peaks.append((-opt.fun,opt.x))
        if len(peaks)==4:
            break
    return max(peaks)

data,external = read('gaia.csv'),read('external.csv')
count = np.zeros(3,dtype=int)
for row in read('catalog.csv'):
    sid = row['source_id']
    t,y,e = np.array([[float(d[k]) for k in ('day','delta_G','sigma_G')]
                      for d in data if d['source_id']==sid]).T
    f = 1440/float(row['trial_min'])
    n = len(t)
    assert n==int(row['visits'])
    passed = []
    for key,j in zip(('blind_min','first_min','last_min'),(slice(None),slice(None,n//2),slice(n//2,None))):
        power,best = search(t[j],y[j],e[j])
        assert abs(best-1440/float(row[key]))*np.ptp(t[j])<.08
        passed.append(abs(best-f)*np.ptp(t[j])<.5)
    keep = np.argsort(abs(y-np.median(y)))[:-2]
    nh = int(row['harmonics'])
    model = LombScargle(t[keep],y[keep],e[keep],nterms=nh)
    trimmed = model.power(f,method='chi2')
    assert abs(trimmed-float(row['trimmed_r2']))<.001
    other = [d for d in external if d['source_id']==sid]
    agree = [d for d in other if abs(1440/float(d['peak_min'])-f)*float(d['span_days'])<.5]
    both = any(abs(float(d['dfT_first']))<.5 and abs(float(d['dfT_last']))<.5 for d in agree)
    count += [all(passed),bool(agree),both]
    print(sid,passed,round(trimmed,3),[d["survey"] for d in agree])
print("All three Gaia tests, external peak, external peak plus both halves:", count)
