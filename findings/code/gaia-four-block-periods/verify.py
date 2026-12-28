"""Reproduce the fixed-period predictions. Run with Python 3 and NumPy."""
from pathlib import Path
import csv
import numpy as np

def score(t,y,e,p):
    f=1440/p
    n=len(t)
    folds=np.array_split(np.arange(n),4)
    def solve(h,train,test):
        arg=2*np.pi*f*(t-t.min())
        a=np.column_stack([np.ones(n)]+[fun(arg*j) for j in h for fun in [np.cos,np.sin]])
        b=np.linalg.lstsq(a[train]/e[train,None],y[train]/e[train],rcond=None)[0]
        return b,np.sum(((y[test]-a[test]@b)/e[test])**2)
    idx=np.arange(n)
    models=[[],[1],[1,2],[1,2,.5,1.5]]
    errors=np.array([[solve(h,np.setdiff1d(idx,k),k)[1] for k in folds] for h in models])
    b,rss=solve([1],idx,idx)
    beta,_=solve([1,2],idx,idx)
    power=1-rss/solve([],idx,idx)[1]
    first,last=np.array_split(idx,2)
    def phase(k):
        a,_=solve([1],k,k)
        return np.arctan2(a[2],a[1])/(2*np.pi)
    shift=(phase(last)-phase(first)+.5)%1-.5
    g=1-errors[1]/errors[0]
    d=1-errors[1:].sum(axis=1)/errors[:-1].sum(axis=1)
    w=(errors[1:]<errors[:-1]).sum(axis=1)
    return dict(n=n,span_d=round(float(np.ptp(t)),2),power=round(float(power),5),pp_mmag=round(float(2*np.linalg.norm(b[1:])),2),phase_shift=round(float(shift),4),gain=round(float(d[0]),5),blocks=int(w[0]),harmonic_gain=round(float(d[1]),5),harmonic_blocks=int(w[1]),double_gain=round(float(d[2]),5),double_blocks=int(w[2]),**{'block'+str(j+1):round(float(v),5) for j,v in enumerate(g)})
import numpy as np
def robust(t,y,e,p,seed):
    # Prespecified frequency only. Sign flips preserve the observed time sampling.
    x=2*np.pi*(t-t.min())*1440/p
    def mat(h):
        return np.column_stack([np.ones_like(t)]+[fn(k*x) for k in h for fn in (np.cos,np.sin)])
    a,b=mat([1,2]),mat([1,2,.5,1.5])
    def test(err):
        z=y/err
        q=np.linalg.qr(a/err[:,None],mode='reduced')[0]
        v=np.linalg.qr(b/err[:,None],mode='reduced')[0]
        base=z-q@(q.T@z)
        ext=z-v@(v.T@z)
        return 1-ext@ext/(base@base),1-(ext@ext-ext**2/(1-(v*v).sum(1)))/(base@base-base**2/(1-(q*q).sum(1))),v[:,5:],base,q
    obs,jack,V,r,Q=test(e)
    rng=np.random.default_rng(seed)
    z=r[:,None]*rng.choice([-1,1],size=(len(t),5000))
    z-=Q@(Q.T@z)
    null=((V.T@z)**2).sum(0)/(z*z).sum(0)
    return dict(double_rss_gain=round(float(obs),5),drop_one_min=round(float(min(jack)),5),equal_gain=round(float(test(np.ones_like(e))[0]),5),exceedances=int(np.sum(null>=obs)))


if __name__=='__main__':
    root=Path(__file__).resolve().parent
    def read(p):return list(csv.DictReader(p.open(encoding='utf8')))
    data={}
    for src in sorted(root.glob('visits*.csv')):
        for r in read(src):data.setdefault(r['source_id'],[]).append([float(r[k]) for k in ('day','mmag','error')])
    for r in read(root/'catalog.csv'):
        s=r['source_id']
        result=score(*np.asarray(data[s]).T,float(r['period_min']))
        check=robust(*np.asarray(data[s]).T,float(r['period_min']),int(s))
        result.update(check)
        for k,v in result.items():assert abs(float(r[k])-v)<1.e-4,(s,k)
        print(s,result['blocks'],result['gain'],result['harmonic_gain'],result['double_gain'])

