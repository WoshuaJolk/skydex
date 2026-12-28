"""Companion masses from a blind refit of the raw star tracking, with and without Gaia's tentative parallax correction"""
import csv;csv.field_size_limit(10**9)
import orbit,numpy as np,pandas as pd
from multiprocessing import Pool
B={'772129433561390976':(.0585,.7281,.0228),'838400126104355456':(.0576,.6174,.009),'2091067362782109440':(.0532,.8305,.0205),'5657994653655153408':(.0612,.7946,.0265),'6338423851089642752':(.0594,.6147,.0130)}
def m2(f,m1):
    lo,hi=np.full_like(f,1e-3),np.full_like(f,100.)
    for _ in range(60):
        m=(lo+hi)/2;g=m**3/(m1+m)**2;lo=np.where(g<f,m,lo);hi=np.where(g<f,hi,m)
    return m
def load(s):return orbit.reduce_epochs(list(csv.DictReader(open(f'zip/{s}.EPOCH_ASTROMETRY.zip'))))
def boot(a):
    s,seed=a;d=load(s);b=orbit.fit(d);w=1/d['s'];n=len(d['y']);R=np.random.default_rng(seed);o=[]
    for _ in range(40):
        c=np.bincount(R.integers(0,n,n),minlength=n);m=c>0;q=orbit.fit({k:v[m] for k,v in d.items()},w[m]*np.sqrt(c[m]),starts=[(b['P'],b['e'],b['Tp']),(b['P'],.4,b['Tp'])]);o.append((s,q['P']*365.25,q['e'],q['a0'],q['plx'],q['inc']))
    return o
def tests(s):
    d=load(s);w=1/d['s'];N=len(d['t']);o=orbit.fit(d);k=max(1,o['chi2']/(N-12));H=np.array([g(m*d['psi']) for m in(3,5,7) for g in(np.sin,np.cos)]).T;r=dict(id=s,N=N)
    for nm,od,npar in(('single+scan',1,11),('jerk+scan',3,15)):
        c=orbit.lsq(np.hstack([orbit.base(d,od),H]),d['y'],w)[1];r[nm]=(c-o['chi2'])/k-(12-npar)*np.log(N)
    fm=[];st=[(o['P'],o['e'],o['Tp'])]
    for m in [np.arange(N)%2==0,np.arange(N)%2==1]+[~((d['t']>y)&(d['t']<=y+1)) for y in np.arange(-3,3)]:
        if m.sum()<16 or m.all():continue
        q=orbit.fit({k:v[m] for k,v in d.items()},starts=st);fm.append(q['fm'])
    r['fm']=o['fm'];r['splits']=' '.join('%.2f'%x for x in fm)
    keep=np.ones(N,bool);x=[]
    for _ in range(5):   # take out, one after the other, the visit whose loss lowers the companion mass most
        c=[(orbit.fit({k:v[np.setdiff1d(np.flatnonzero(keep),[i])] for k,v in d.items()},starts=st)['fm'],i) for i in np.flatnonzero(keep)];f,i=min(c);keep[i]=0;x.append(f)
    r['worst5']=' '.join('%.2f'%v for v in x);return r
if __name__=='__main__':
    with Pool(9) as p:
        J=p.map_async(boot,[(s,i) for s in B for i in range(10)],1);T=p.map_async(tests,list(B),1);b=pd.DataFrame(sum(J.get(),[]),columns='id P e a0 plx inc'.split());t=pd.DataFrame(T.get())
    b.to_csv('boot.csv',index=False);t.to_csv('tests.csv',index=False);print(t.to_string());R=np.random.default_rng(1)
    for s,g in b.groupby('id'):
        for z in(0,1):
            f=(g.a0/(g.plx+z*B[s][0]))**3/(g.P/365.25)**2;m1=B[s][1]+B[s][2]*R.normal(size=len(g));m=m2(f.values,m1);q=np.quantile(m,[.00135,.025,.16,.5,.84,.975]);A=(g.a0/(g.plx+z*B[s][0])*m1**(-1/3)*(g.P/365.25)**(-2/3));print(s,'corrected' if z else 'as listed','M2',q.round(2),'P>1.38 %.2f'%(m>1.38).mean(),'AMRF %.3f [%.3f]'%(np.median(A),np.quantile(A,.025)),flush=True)
