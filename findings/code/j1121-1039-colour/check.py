"""Independent Gaia and ZTF period searches and cross-validation."""
from pathlib import Path
import numpy as np,json
from scipy.optimize import minimize_scalar
from astropy.timeseries import LombScargle
import colour,holdout
d=Path(__file__).resolve().parent
def calc():
    ans=colour.run(d)
    t,y,e=np.loadtxt(d/'primary.csv',delimiter=',',skiprows=1).T
    ls=LombScargle(t-t.min(),y,e)
    grid,p=ls.autopower(minimum_frequency=8,maximum_frequency=24,samples_per_peak=12)
    f=grid[p.argmax()]
    r=minimize_scalar(lambda h:-ls.power(f+h),bounds=(-.2/np.ptp(t),.2/np.ptp(t)),method='bounded',options={'xatol':1e-12})
    ans['Gaia']['independent_min']=1440/(f+r.x)
    ans['test']=holdout.calc(d)
    return ans
if __name__=='__main__':print(json.dumps(calc(),indent=2))
