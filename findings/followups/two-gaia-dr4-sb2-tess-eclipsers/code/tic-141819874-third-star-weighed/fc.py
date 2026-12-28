"""Forecast: lateness of eclipses against the entry's steady clock, 2026-2029, over the solutions that fit"""
from delay import *
import pickle,datetime
R=[r for q in('.015',) for r in pickle.load(open(f'fine{q}.pkl','rb'))];b=min(r[1] for r in R);R=[r for r in R if r[1]<b+9];print(len(R),'solutions kept')
out=[]
for a,c,p in R:
    q=sim(p,t0=1735.,t1=5600.);q=q[np.argsort(q[:,0])];s=(q[:,3]==0);n_=np.round((q[:,0]-T0)/P*2)/2;out.append((n_,s,(q[:,0]-T0-n_*P)*1440,cover(q[:,1]*215.032)))
n0=out[0][0];k=(T0+P*n0>4395)&(T0+P*n0<5550)&(n0%14==0)
for i in np.where(k)[0]:
    v=[];d=[]
    for o in out:
        j=np.where(o[0]==n0[i])[0]
        if len(j):v.append(o[2][j[0]]);d.append(o[3][j[0]])
    print((datetime.datetime(2014,12,8,12)+datetime.timedelta(days=T0+P*n0[i])).strftime('%Y-%m-%d %H:%M'),'%.0f'%n0[i],'late by %.1f to %.1f min'%(min(v),max(v)),'depth %.3f-%.3f'%(min(d),max(d)))
