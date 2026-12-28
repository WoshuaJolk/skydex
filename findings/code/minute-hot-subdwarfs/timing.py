"""Recompute trials for the 17-object table. Run with Python, NumPy and SciPy."""
from pathlib import Path
import csv
import numpy as np
from scipy.stats import f
def fit(arr,period,night):
    a=arr[arr[:,0].argsort()]
    x=2*np.pi*(a[:,0]-a[0,0])*86400/period
    y=a[:,1];e=a[:,2]
    null=[(a[:,3]==g).astype(float) for g in np.unique(a[:,3])] if night else [np.ones(len(y))]
    def compare(sel,flat=False):
        def reg(freq):
            z=np.column_stack(null+[v for k in freq for v in (np.cos(k*x),np.sin(k*x))])[sel]
            err=np.ones(len(y[sel])) if flat else e[sel]
            b,_,rank,_=np.linalg.lstsq(z/err[:,None],y[sel]/err,rcond=None)
            return b,np.sum(((y[sel]-z@b)/err)**2),rank
        b,r,_=reg([1])
        h,u,_=reg([1,2])
        _,v,k=reg([1,2,.5,1.5])
        p=f.sf(max(0,(u-v)/4)/(v/(len(y[sel])-k)),4,len(y[sel])-k)
        return p,2*np.linalg.norm(b[-2:]),np.linalg.norm(h[-2:])/np.linalg.norm(h[-4:-2])
    p,pp,ratio=compare(slice(None))
    loo=max(compare(np.arange(len(y))!=i)[0] for i in range(len(y))) if not night else None
    z=dict(n=len(y),pp=round(pp,4),a2_a1=round(ratio,4),p_alternation=float('%.5g'%p),p_loo_max=float('%.5g'%loo) if loo is not None else '')
    for name,sel in [('full',slice(None)),('h1',slice(None,len(y)//2)),('h2',slice(len(y)//2,None))]:
        for flat in (True,False):
            z['p_'+name+('_equal' if flat else '_weighted')]=float('%.6g'%compare(sel,flat)[0])
    return z
if __name__=='__main__':
    root=Path(__file__).resolve().parent
    for r in csv.DictReader((root/'sample.csv').open(encoding='utf8')):
        a=np.loadtxt(root/r['data'],delimiter=',',skiprows=1)
        res=fit(a,float(r['period_s']),r['band']=='z')
        for key,val in res.items():
            if val!='':np.testing.assert_allclose(float(r[key]),val,rtol=1e-4,atol=1e-8)
        print(r['gaia_id'],res)
