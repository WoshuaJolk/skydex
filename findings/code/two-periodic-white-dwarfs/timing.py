"""Fixed-period checks on the eight Gaia series. Requires Python, NumPy and SciPy."""
from pathlib import Path
import csv
import numpy as np
from scipy.stats import f

def measure(arr,period):
    a=arr[arr[:,0].argsort()]
    t,y,e=a[:,:3].T
    phi=(t-t[0])*1440/period*(2*np.pi)
    X=np.column_stack([np.ones_like(phi)]+[fun(k*phi) for k in (1,2,0.5,1.5) for fun in (np.cos,np.sin)])
    def one(ids, equal=False):
        A=X[ids]
        w=np.ones(len(A)) if equal else 1/e[ids]
        z=y[ids]*w
        def fit(n):
            b,res,rank,_=np.linalg.lstsq(A[:,:n]*w[:,None],z,rcond=None)
            assert rank==n
            return b,res[0]
        b,r=fit(3)
        h,s=fit(5)
        u=fit(9)[1]
        return dict(power=1-r/fit(1)[1],amp_pp=2*np.linalg.norm(b[1:]),a2_a1=np.linalg.norm(h[3:])/np.linalg.norm(h[1:3]),
            p2=f.sf((r-s)*(len(z)-5)/(2*s),2,len(z)-5),p_alt=f.sf((s-u)*(len(z)-9)/(4*u),4,len(z)-9),
            phase=np.arctan2(b[2],b[1])/(2*np.pi))
    allpts=one(slice(None))
    allpts.pop('phase')
    h=len(y)//2
    h1,h2=one(slice(None,h)),one(slice(h,None))
    alt=one(slice(None),True)
    trim=one(np.argsort(np.abs(y-np.median(y)))[0:-2])
    loo=[one(np.arange(len(y))!=j) for j in range(len(y))]
    allpts.update(span_days=np.ptp(t),h1=h1['power'],h2=h2['power'],dphase=(h2['phase']-h1['phase']+.5)%1-.5,
        p2_h1=h1['p2'],p2_h2=h2['p2'],p2_equal=alt['p2'],p2_loo_max=max(r['p2'] for r in loo),
        power_loo_min=min(r['power'] for r in loo),power_equal=alt['power'],power_trim2=trim['power'],amp_trim2=trim['amp_pp'])
    return dict(n=len(t),**{k:float('%.8g'%v) for k,v in allpts.items()})

if __name__=='__main__':
    from double5377 import compare
    compare()
    root=Path(__file__).resolve().parent
    for row in csv.DictReader((root/'sample.csv').open(encoding='utf8')):
        d=np.loadtxt(root/row['file'],delimiter=',',skiprows=1)
        m=measure(d,float(row['period_min']))
        for k,v in m.items():
            np.testing.assert_allclose(float(row[k]),v,rtol=1e-5,atol=1e-10)
        print(row['gaia_id'],row['period_min'],m['amp_pp'],row['unit'],m['power'])
