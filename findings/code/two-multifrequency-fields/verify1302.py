"""TESS period searches for TIC 310631509. All input files are local."""
from pathlib import Path
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar

D = Path(__file__).resolve().parent


def fit(t, y, w, frequencies):
    angle = 2*np.pi*np.outer(t, frequencies)
    X = np.column_stack([np.ones(len(t)),np.cos(angle),np.sin(angle)])
    beta = np.linalg.lstsq(X*np.sqrt(w[:,None]),y*np.sqrt(w),rcond=None)[0]
    return y-X@beta, beta

def signals():
    data = np.vstack([np.loadtxt(D/('tess_'+part+'.csv'),skiprows=1,delimiter=',') for part in ('early','late')])
    series = {}
    for s in [25,51,52,78,79]:
        t,y,w = data[data[:,0]==s,1:].T
        series[s]=(t,y/y.std(),w/w.mean())
    for sectors in [[25],[51],[52],[78],[79],[51,52],[78,79]]:
        t,y,w = [np.concatenate(col) for col in zip(*[series[s] for s in sectors])]
        step=1/(10*np.ptp(t))
        grid=np.arange(1, {25:24,51:72,52:72,78:216,79:216}[sectors[0]], step)
        residual=y.copy()
        chosen=[]
        for j in range(2):
            power=LombScargle(t,residual,1/np.sqrt(w)).power(grid,method='fast',assume_regular_frequency=True)
            peak=grid[power.argmax()]
            def cost(f):
                r,_=fit(t,y,w,chosen+[f])
                return w@(r*r)
            f=minimize_scalar(cost,bounds=(peak-1.7*step,peak+1.7*step),method='bounded',options={'xatol':1e-9}).x
            chosen.append(f)
            residual,_=fit(t,y,w,chosen)
        periods=1440/np.array(chosen)
        print(sectors,'blind peak then residual peak, min',periods.round(6))
        if len(sectors)==2:
            assert np.allclose(periods,[22.539,20.870],atol=.002)


if __name__ == '__main__':
    signals()
