from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares

def read(name):
    return pd.read_csv(Path(__file__).with_name(name+'.csv'))

from scipy.optimize import brentq
# Time is survey JD minus 2455197.5. Codes 0 to 4 are Gaia G, ASAS-SN, ZTF g, r and i.
# Errors are working fit weights in fractional light including survey floors.
def phase(t,e,p):
    return (t-e+p*.5)%p-p*.5

def timing():
 a=read('light')
 time,loss,err,code=[a[k].values for k in ('t','loss','err','code')]
 z=a[a.code>=2].copy()
 def res(p,ix):
  t0,per,w,k=p[:4]
  return ((loss-p[4:][code]*np.exp(-np.power(abs(phase(time,t0,per))/w,k)))/err)[ix]
 x=[2781.779,99.8354,.9,6,.22,.22,.29,.2,.17]
 ix=np.abs(phase(time,x[0],x[1]))<2
 def fit(ix):
  return least_squares(res,x,args=(ix,),bounds=([2780,99.75,.2,1.3]+[.01]*5,[2783,99.9,1.8,14]+[.6]*5),loss='soft_l1',max_nfev=100).x
 b=fit(ix);e,p=b[:2]
 print('primary',b)
 cycle=np.rint((time-e)/p)
 jack=np.array([fit(ix&(cycle!=n)) for n in np.unique(cycle[ix])])
 print('period leave-cycle',np.percentile(jack[:,1],[0,50,100]))
 z['delta']=phase(z.t,e,p)
 sel=z[z.delta.between(39,45)]
 def sec(x):
  c,w,k,amp=x
  return (amp*np.exp(-(abs(sel.delta-c)/w)**k)-sel.loss)/.013
 q=least_squares(sec,[41.8,.7,3,.07],bounds=([41,.1,1,.01],[43,2,10,.2]),loss='soft_l1')
 print('secondary',q.x,'phase',q.x[0]/p)

 for period in (p,31.858418,.693360):
  h=np.sort((z.loc[z.loss>.11,'t']/period)%1)
  print('period, count in best 2% window, total',period,max(sum((h-x)%1<=.02) for x in h),len(h))
 return e,p,q.x[0]/p

t0,P,delta=timing()
assert abs(P-99.83609)<.00001
data=read('velocity').sort_values('obs_time_rv')
data['phase']=((data.obs_time_rv-t0)/P)%1
data['visit']=data.obs_time_rv.diff().gt(1.5).cumsum()
data['cycle']=np.floor((data.obs_time_rv-t0)/P+.05).astype(int)
data['outside']=np.minimum(data.phase,1-data.phase).gt(.015)&(data.phase-delta).abs().gt(.015)

s=data[data.outside].copy()
def geometry(y,sep=delta):
 q=brentq(lambda q:(np.arccos(-q)+q*np.sqrt(1-q*q))/np.pi-sep,-.999,.999)
 x=q*np.sqrt(1-y*y)
 e=np.hypot(x,y);w=np.arctan2(y,x)
 E=np.arctan2(np.sqrt(1-e*e)*np.cos(w),e+np.sin(w))
 M=E-e*np.sin(E)
 E2=np.arctan2(-np.sqrt(1-e*e)*np.cos(w),e-np.sin(w))
 assert abs(((E2-e*np.sin(E2)-M)/(2*np.pi))%1-sep)<1.e-7
 return e,w,M
def velocity(p,g,K,y,sep=delta):
 e,w,m0=geometry(y,sep)
 M=2*np.pi*p+m0
 E=M.copy()
 for _ in range(13):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 nu=np.arctan2(np.sqrt(1-e*e)*np.sin(E),np.cos(E)-e)
 return g-K*(np.cos(nu+w)+e*np.cos(w))
def fit(a,loss='soft_l1',sep=delta):
 ph=a.phase.values;rv=a.radial_velocity.values;err=a.radial_velocity_error.values
 r=least_squares(lambda b:(velocity(ph,*b,sep=sep)-rv)/err,[82,30,.1],loss=loss,bounds=([-50,-150,-.87],[180,150,.87]))
 g,k,y=r.x;e,w,_=geometry(y,sep)
 f=P*86400*(abs(k)*1000)**3*(1-e*e)**1.5/(2*np.pi*1.3271244e20)
 return np.array([g,k,y,e,np.degrees(w),f,np.median(abs(r.fun))])

b=fit(s)
jack=np.array([fit(s[s.cycle!=c]) for c in s.cycle.unique()])
print('Outside eclipse',len(s),'K, e',b[1],b[3], 'cycle deletion K range',jack[:,1].min(),jack[:,1].max())
assert len(s)==34 and 29.6<b[1]<29.8
v=s.groupby('visit')[['phase','radial_velocity']].median()
w=np.sin(2*np.pi*v.phase.values)
w-=w.mean()
r=v.radial_velocity.values-v.radial_velocity.mean()
rng=np.random.default_rng(13229)
hits=sum(np.sum(abs(rng.permuted(np.tile(r,(1000,1)),axis=1)@w)>=abs(r@w)) for _ in range(50))
print('Velocity visits, absolute sine correlation, shuffled matches out of 50000',len(v),abs(np.corrcoef(w,r)[0,1]),hits)
