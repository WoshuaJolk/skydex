"""Test weighted within-visit slopes. Requires numpy, scipy and astropy."""
import numpy as np
from pathlib import Path
from scipy.optimize import minimize_scalar
from astropy.timeseries import LombScargle
root=Path(__file__).resolve().parent
d=np.loadtxt(root/'ccd.csv',skiprows=1,delimiter=',')
ss=[]
for i in np.unique(d[:,0]):
 _,t,y,e=d[d[:,0]==i].T
 w=e**-2;tm=np.average(t,weights=w);tx=t-tm
 ss.append([tm,np.dot(tx*w,y-np.average(y,weights=w))/np.dot(tx*w,tx),1/np.sqrt(np.dot(tx*w,tx))])
t,y,e=np.array(sorted(ss)).T
print('n',len(t),np.ptp(t))
def ph(t,y,e,p):
 u=2*np.pi*t*86400/p;x=np.stack([np.ones_like(u),np.cos(u),np.sin(u)],axis=1)
 z=np.linalg.lstsq(x/e[:,None],y/e,rcond=None)[0]
 return np.arctan2(z[-1],z[1])/2/np.pi%1
ls=LombScargle(t,y,e)
p=115.6736
print('at_target',ls.power(86400/p),ls.false_alarm_probability(ls.power(86400/p),method='baluev',minimum_frequency=17.28,maximum_frequency=4320))
obs=[]
rng=np.random.default_rng(325)
for ix in np.array_split(np.arange(len(t)),2):
 a=ph(t[ix],y[ix],e[ix],p);v=[]
 for j in range(1500):
  k=rng.choice(ix,size=len(ix));v.append((ph(t[k],y[k],e[k],p)-a+.5)%1-.5)
 print('sorted half',a,'95% local offset',np.percentile(v,[2.5,97.5]));obs.append(np.array(v))
print('phase diff scatter s',np.std(obs[1]-obs[0])*p)
df=1/(np.ptp(t)*5)
best=[]
for a in np.arange(17.28,4320,df*190000):
 fs=a+df*np.arange(min(190000,int(np.ceil((4320-a)/df))))
 val=ls.power(fs,method='fast',assume_regular_frequency=True)
 k=np.argpartition(val,-10)[-10:]
 best.extend(zip(val[k],fs[k]))
ans=[]
for v,z in sorted(best,reverse=True):
 if any(abs(z-z0)<5*df for _,z0 in ans):continue
 r=minimize_scalar(lambda g:-ls.power(g,method='cython'),bounds=(z-2*df,z+2*df),method='bounded',options={'xatol':1e-10})
 ans.append((-r.fun,r.x))
 if len(ans)==10:break
print('10 peaks:',[(86400/f,pw) for pw,f in sorted(ans,reverse=True)])

