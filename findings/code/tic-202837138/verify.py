from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares

def read(name):
    return pd.read_csv(Path(__file__).with_name(name+'.csv'))

nd,wt=np.polynomial.legendre.leggauss(40)
radii=np.r_[1,np.sqrt(1-((nd+1)/2)**2)][None,:]
def area(d,r,k):
 eps=1e-12
 d=np.maximum(d,eps)
 s=np.arccos(np.clip((d*d+r*r-k*k)/(2*d*r),-1,1))
 t=np.arccos(np.clip((d*d+k*k-r*r)/(2*d*k),-1,1))
 a=s*r*r+t*k*k-.5*np.sqrt(np.maximum(0,(k+r-d)*(d+r-k)*(d-r+k)*(d+r+k)))
 return np.where(d>=k+r,0,np.where(d<=abs(k-r),np.pi*np.minimum(r,k)**2,a))
def cover(z,k,u):
 a=area(z[:,None],radii,k)
 return ((1-u)*a[:,0]+u*np.sum(a[:,1:]*wt[None,:]*.5,axis=1))/(np.pi*(1-u/3))
def predict(theta,t,f,u,k,J):
 b,v,tc,dt=theta
 z=np.hypot(b,(t-tc-dt*(f>0))*v)
 return cover(z,k,np.broadcast_to(u,t.shape))/(1+J*k**2)
def run(d,k=1.,J=1.,ul=.6):
 t,f,y,e=[d[c].to_numpy() for c in ('t','filter','loss','e')]
 u=np.array(ul)[f] if np.ndim(ul) else ul
 def res(p):return (predict(p,t,f,u,k,J)-y)/e
 p0=[max(.1,k-.45),.15,2325.95,2633]
 fit=least_squares(res,p0,bounds=([0,.01,2324,2628],[k+1,.75,2328,2638]),max_nfev=160)
 b,v,tc,dt=fit.x
 rel=10.68/np.sqrt(1+J*k*k)
 return dict(k=k,J=J,u=str(ul),b=b,v=v,tc=tc,dt=dt,t2=tc+dt,chi2=sum(fit.fun**2),ndof=len(y)-4,duration=2*np.sqrt(max(0,(1+k)**2-b*b))/v,km_s=v*rel*695700/86400,dt_err=np.sqrt(np.linalg.pinv(fit.jac.T@fit.jac)[3,3]))
def pars(r):return np.array([r[i] for i in ['b','v','tc','dt']])

# t is survey JD minus 2455197.5. Filters 0,1,2,3 are Gaia G and ZTF g,r,i.
# e includes a working noise floor. The twin-star profile is illustrative.
# km_s uses 10.68 solar radii for the equivalent single star and equal temperatures.
a=read('light')
d=a[a.use]
print('Maximum losses by filter', d.groupby('filter').loss.max())
best=run(d)
print('Twin model',best)
assert abs(best['dt']-2633.16)<.01
r=d[d['filter']==2]
fit=run(d[d['filter']!=2])
residual=r.loss-predict(pars(fit),r.t.values,r['filter'].values,.6,1,1)
print('Red comparison',len(r),np.sqrt(np.mean(residual**2)))
assert len(r)==12 and np.sqrt(np.mean(residual**2))<.009
mid=best['tc']+best['dt']/2
print('Half-period check',a.loc[(a.t-mid).abs()<3,['t','loss']])
print('Expected centre offsets in days',a.loc[(a.t-mid).abs()<3,'t']-mid)
assert a.loc[(a.t-mid).abs()<3,'loss'].abs().max()<.01
models=[run(d,k,j,l) for k,j in [(.6,0),(.7,0),(.85,0),(1,0),(1.5,0),(3,0),(.7,1),(.8,1),(.9,1),(1,1),(1.1,1),(1.2,1),(.85,.5),(1,.5),(.7,.5),(.95,.8)] for l in [.4,.6,.8,[.6,.75,.6,.5]]]
print(pd.DataFrame(models)[['dt','duration','chi2']].agg(['min','max']))
