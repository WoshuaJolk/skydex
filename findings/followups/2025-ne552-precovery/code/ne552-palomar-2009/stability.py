"""Delete dates from both roles in the same-sky test, then check stacking stability."""
from pathlib import Path
import numpy as np
import pandas as pd

def paired():
    p=pd.read_csv('pairs_ptf.csv')
    raw=np.load('pairs_ptf.npz')['values'] if Path('pairs_ptf.npz').exists() else np.loadtxt('offgrid.csv',delimiter=',')
    full=[(0,0)]+[(i,j) for i in range(-40,41,4) for j in range(-40,41,4) if np.hypot(i,j)>7]
    select=[i for i,(x,y) in enumerate(full) if max(abs(x),abs(y))<=16]
    m=pd.read_csv('ptf_fg.csv').set_index('expid').loc[p.target].iloc[:,2:].values[:,select]
    assert m.shape==raw.shape and np.allclose(raw[:,0],p.value,atol=.00001,rtol=.00001)
    records=[]
    for name,dates in [('all',p.date!=''),('2009',p.date.str.startswith('2009'))]:
        sample=sorted(set(p.loc[dates,'date']))
        assert all(p.loc[dates,'image_date'].isin(sample))
        tests=[('none',[]),('all July 2009',[day for day in sample if day.startswith('2009-07')]),('first and strongest',['2009-06-25','2009-07-22'])]
        for omit,cut in tests+[(day,[day]) for day in sample]:
            use=dates & ~p.date.isin(cut) & ~p.image_date.isin(cut)
            off=use & (p.target!=p.sampled)
            on=use & (p.target==p.sampled)
            for veto in [False,True]:
                v=pd.DataFrame(np.where((m<=3) if veto else True,raw,np.nan)).clip(-4,4)
                i=v[on].set_axis(p.target[on])
                j=v[off].groupby([p.target[off],p.image_date[off]]).mean().groupby(level=0).mean()
                days=p[on].set_index('target').date
                # Only paired exposures contribute to either mean.
                a=(i.loc[j.index]-j).groupby(days).mean().dropna(how='all')
                avg=a.mean().where(a.count()>=.9*a[0].count())
                records.append([name,omit,veto,a[0].count(),int(sum(a[0]>0)),avg[0],avg[1:].max(),avg[1:].count(),sum(avg[1:]>=avg[0])])
    cols='sample omit veto n positive target best_control eligible as_high'.split()
    t=pd.DataFrame(records,columns=cols)
    print(t[~t.omit.str.startswith('20')].round(4).to_string(index=False))
    print(t[t.omit.str.startswith('20')].groupby(['sample','veto']).agg({'n':'min','as_high':'max','target':'min'}))
    t.to_csv('paired_robustness.csv',index=False,float_format='%.7g')
    return t

def peaks():
    d=pd.read_csv('ptf_scores.csv')
    use=d.date.str.startswith('2009')
    maps=np.load('ptf_values.npz')['maps'][use]
    u=pd.DataFrame(maps.reshape(sum(use),-1),index=d.date[use]).clip(-4,4).groupby(level=0).mean()
    assert np.isfinite(u).all().all()
    n=len(u)
    w=np.random.default_rng(96552).multinomial(n,[1/n]*n,2000)
    x=np.vstack([np.ones(n),1-np.eye(n),w])
    k=(x@u.values).argmax(axis=1)
    y,i=np.divmod(k,65)
    v=pd.DataFrame(dict(test=['all']+list(u.index)+['resample']*len(w),east=(32-i)*.25,north=(32-y)*.25))
    v['distance']=np.hypot(v.east,v.north)
    print('Largest single omission displacement',v.distance[1:n+1].max())
    q=v.iloc[n+1:]; print('Date bootstrap',len(q),sum(q.distance<=1.5),q.east.median(),q.north.median())
    v.to_csv('peak_trials.csv',index=False,float_format='%.5g')
if __name__=='__main__':
    paired()
    if Path('ptf_values.npz').exists():peaks()
