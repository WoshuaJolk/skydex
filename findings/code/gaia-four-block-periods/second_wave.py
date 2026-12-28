"""Search each series separately after removing two harmonics of its primary.
Python 3, NumPy, SciPy, Astropy. Run beside local_periods.py.
"""
import csv
from pathlib import Path
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
from local_periods import series, rows, fit

def residual_peak(t,y,e):
    ls=LombScargle(t,y,e)
    step=1/(6*np.ptp(t))
    candidates=[]
    for left in np.arange(3,100,150000*step):
        fs=left+step*np.arange(min(150000,int(np.ceil((100-left)/step))))
        if len(fs)<2:
            continue
        p=ls.power(fs,method='fast',assume_regular_frequency=True)
        candidates.extend((p[j],fs[j]) for j in np.argsort(p)[-4:])
    peaks=[]
    for _,f in sorted(candidates,reverse=True)[:12]:
        sol=minimize_scalar(lambda x:-ls.power(x,method='cython'),
            bounds=(max(3,f-2*step),min(100,f+2*step)),method='bounded',
            options={'xatol':1e-11})
        peaks.append((-sol.fun,sol.x))
    return max(peaks)

def extra(t,y,e,f,g):
    u=t*2*np.pi
    a=np.column_stack([np.ones(len(t)),np.cos(f*u),np.sin(f*u),
        np.cos(2*f*u),np.sin(2*f*u),np.cos(g*u),np.sin(g*u)])
    c=np.linalg.lstsq(a/e[:,None],y/e,rcond=None)[0]
    left=fit(t,y,e**-2,f)[0]
    gain=1-np.sum(((y-a@c)/e)**2)/left
    return gain,2*np.hypot(*c[-2:]),np.arctan2(c[-1],c[-2])/(2*np.pi)

def compute(root):
    primary={(r['source_id'],r['band']):1440/float(r['period_min'])
             for r in rows(root/'local_periods.csv')}
    yield 'source_id band span_days primary_cpd residual_cpd residual_min power gain pp_mmag early_gain late_gain phase_shift_cycles window_at_difference'.split()
    for s,b,_,_,_,data in series(root):
        t,y,e=data.copy()
        t-=t[0]
        y-=np.average(y,weights=e**-2)
        f=primary[s,b]
        residual=fit(t,y,e**-2,f)[1]
        power,g=residual_peak(t,residual,e)
        gain,amp,_=extra(t,y,e,f,g)
        h=len(t)//2
        early,late=[extra(t[cut],y[cut],e[cut],f,g) for cut in (slice(h),slice(h,None))]
        shift=(late[2]-early[2]+.5)%1-.5
        window=abs(np.average(np.exp(2j*np.pi*(g-f)*t),weights=e**-2))
        yield [s,b,*[round(float(x),9) for x in (t[-1],f,g,1440/g,power,gain,amp,early[0],late[0],shift,window)]]

if __name__=='__main__':
    for row in compute(Path(__file__).resolve().parent):
        print(*row,sep=',',flush=True)

