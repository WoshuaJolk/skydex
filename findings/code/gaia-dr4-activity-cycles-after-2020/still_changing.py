"""Do the listed stars still change after their last Gaia visit in DR4? Needs the raw data like run_all.py; the result is still_changing.csv.
Variance of ZTF's 60-day means (three or more nights each) of a listed star, minus that of its steady star, in units of the variance of its wave. The main sample is weighted to the mix of the list.
more_than_steady: share of the stars that vary more than their steady star (50% by chance).  uv run --with numpy,pandas,pyarrow python still_changing.py"""
import numpy as np,pandas as pd
from measure import *
from run_all import ztf
from check import N,PC,SC
def var(Z,e):
    E=[-1e9,e,e+730.5,1e9]; o=[]
    for i in range(3):
        V={}
        for b,t,y in Z or []:
            k=(t>E[i])&(t<=E[i+1]); q=np.floor(t[k]/60); m=np.array([y[k][q==u].mean() for u in np.unique(q) if (q==u).sum()>=3])
            if k.sum()>=15 and len(m)>=4: V.setdefault(b,[]).append((m.var(ddof=1),len(m)))
        o.append(np.mean([np.average([a for a,_ in v],weights=[n for _,n in v]) for v in V.values()]) if V else np.nan)
    return np.array(o)
if __name__=='__main__':
    S=pd.read_csv('stars.csv'); rng=np.random.default_rng(1); R=[]
    for s in ('main','second'):
        x=S[S['sample']==s]; w=np.array([N[PC.index(p),SC.index(q)] for p,q in zip(x.period_class,x.size_class)])/x.groupby(['period_class','size_class']).source_id.transform('size').to_numpy() if s=='main' else np.ones(len(x))
        a,b=[np.array([var(ztf(i),e) for i,e in zip(x[c],x.last_gaia_visit)]) for c in ('source_id','steady_star')]; d=(a-b)/(x.half_size_mmag.to_numpy()[:,None]**2*1e-6/2)
        for j,n in enumerate(('both watching','next two years','later')):
            k=np.isfinite(d[:,j]); u=d[k,j]; v=w[k]; i=rng.integers(len(u),size=(2000,len(u))); f=lambda y:((v[i]*y[i]).sum(1)/v[i].sum(1)).std(); c=np.clip(u,-10,10)
            R.append([s,n,k.sum(),round(np.average(u>0,weights=v),2),round(f((u>0)*1.),2),round(np.average(c,weights=v),2),round(f(c),2)])
    R=pd.DataFrame(R,columns=['sample','window','stars','more_than_steady','error','extra_variance','extra_variance_error']); R.to_csv('still_changing.csv',index=False); print(R.to_string(index=False))
