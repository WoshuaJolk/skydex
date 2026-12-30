"""Run beside the released tables. No network or sampler required."""
import fit_triple as f
import numpy as np,pandas as pd,json
from scipy.optimize import minimize,least_squares
from scipy.ndimage import median_filter
from astropy.time import Time
from pathlib import Path

def clock(r,X=None,prior=False):
 def calc(z,full=False):
  j,h=z
  V=np.diag(f.errt**2+j*j)+h*h*(f.sector[:,None]==f.sector)
  W=np.linalg.inv(V)
  b=None if X is None else np.linalg.solve(X.T@W@X,X.T@W@r)
  y=r if X is None else r-X@b
  L=-.5*(y@W@y+np.linalg.slogdet(V)[1]+(j*j+h*h)/4*prior)
  return (L,j,h,b) if full else -L
 sol=min((minimize(calc,x,bounds=[(0,35),(0,25)]) for x in [[.1,.2],[.4,7],[1,15]]),key=lambda s:s.fun)
 return calc(sol.x,True)

def delay(n):
 M=2*np.pi*(f.T+n*f.P/2-659.6358)/3688.349
 e=.301152849;E=M.copy()
 for _ in range(24):E=M+e*np.sin(E)
 w=np.deg2rad(20.0297)
 return (np.cos(E)-e)*np.sin(w)+np.sqrt(1-e**2)*np.sin(E)*np.cos(w)

def audit():
 f.setup('.')
 diag=json.load(open('diagnostics.json'))
 out={}
 n=f.cycles;X=np.c_[np.ones(len(n)),n,f.sec];y=(f.obs-f.T-n*f.P/2)*1440
 A=np.c_[X,delay(n)]
 for D in [X,A]:
  b=np.linalg.lstsq(D/f.errt[:,None],y/f.errt,rcond=None)[0]
  out['formal'+str(D.shape[1])]=[sum(((y-D@b)/f.errt)**2),*b]
 out['holdout']=f.leverage()['1751']
 out['linear']=[clock(y,X,i)[:3] for i in [False,True]]
 lin=clock(y,X)[3]
 events=pd.DataFrame(dict(btjd=f.obs,oc=y,err=f.errt,template=A@b))
 N=np.arange(1390,2300,2);t=f.T+N*f.P/2
 k=(t>=Time('2027-01-01',scale='tdb').jd-2457000)&(t<Time('2030-01-01',scale='tdb').jd-2457000)
 N=N[k];t=t[k]
 forecast=pd.DataFrame(dict(halfcycle=N,linear=t+(lin[0]+lin[1]*N)/1440))
 rv=pd.read_csv('rvs_check.csv');corr=pd.read_csv('rv_clock.csv')
 assert np.allclose(corr.obs_time_rv,rv.obs_time_rv)
 tr=Time(rv.obs_time_rv.values+2455197.5+corr.obs_time_bary_corr.values/86400e9,format='jd',scale='tcb').tdb.jd-2457000
 rv['btjd']=tr;R=rv.radial_velocity.values;W=rv.radial_velocity_error.values**-2
 out['constant_rv']=sum(W*(R-np.average(R,weights=W))**2)
 for i in ['0','1']:
  m=diag['modes'][i];p=np.array([m['MAP'][k] for k in f.names])
  a,d,c,beta,P,e,inc,node,w,tp,dn,ii,pin,dt,ds,j,h,l=p
  sky,mid,_=f.orbit(p)
  fit=f.posterior(p,True)
  assert abs(fit['logp']-m['MAP_logp'])<.001
  pen=((c-.85)/.15)**2+((a-d)/.13)**2+(ds/5)**2+((beta-c**4/(a**4+d**4+c**4))/.16)**2+(j/2)**2+(h/2)**2+(l/.18)**2
  ll=fit['logp']+.5*pen+np.log(P)-np.log(np.sin(np.radians(inc))*np.sin(np.radians(ii)))
  events['mode'+i]=(mid-f.T-n*f.P/2)*1440
  out['mode'+i]=dict(logL=ll,fit=fit,timing=[clock((f.obs-mid)*1440,None,q)[:3] for q in [False,True]])
  M=2*np.pi*(tr-tp)/P;E=M.copy()
  for _ in range(30):E=M+e*np.sin(E)
  nu=np.arctan2(np.sqrt(1-e*e)*np.sin(E),np.cos(E)-e)
  K=2*np.pi*f.derived(p)[2]*(a+d)/(a+d+c)*np.sin(np.radians(inc))/P/np.sqrt(1-e*e)*149597870.7/86400
  w=np.radians(w);V=K*(np.cos(nu+w)+e*np.cos(w))
  gamma=np.average(R-V,weights=W);rv['C'+i]=V+gamma
  out['rv'+i]=[K,gamma,sum(W*(R-V-gamma)**2),np.mean((R-V-gamma)**2)**.5,np.corrcoef(R,V)[0,1]]
  f.cycles=N;f.obs=t;f.sec=N%2
  forecast['mode'+i]=f.orbit(p)[1]
  f.setup('.')
 forecast['date']=Time(forecast.mode0.values+2457000,format='jd',scale='tdb').iso.astype('U10')
 k=pd.read_csv('k2.csv');k=k[(k.quality==0)&np.isfinite(k.flux+k.btjd)]
 flux=k.flux.values;flux=flux/median_filter(flux,17)-1
 n=np.rint((k.btjd.values-f.T)*2/f.P)
 v=(k.btjd.values-f.T-n*f.P/2)*1440
 def profile(q,x,cad):
  z,d,s=q
  return d*np.exp(-.5*((x[:,None]-z+cad*np.arange(-10,11)/21)/s)**2).mean(axis=1)
 def fold(mask):
  return least_squares(lambda q:flux[mask]+profile(q,v[mask],29.4244),[-8,.01,20],loss='soft_l1',f_scale=.001).x.tolist()
 out['k2']=[fold(n%2==j) for j in [0,1]]+[np.median(np.c_[np.ones(len(n)),n,n%2,delay(n)][:,:j]@out['formal'+str(j)][1:]) for j in [3,4]]
 # Integrate backwards over distinct K2 halfcycles, reporting each parity separately.
 cycles=np.unique(n)[::-1]
 out['k2_mode_minutes']={}
 try:
  f.cycles=cycles;f.sec=cycles%2;f.obs=f.T+cycles*f.P/2
  for i,m in diag['modes'].items():
   p=np.array([m['MAP'][key] for key in f.names])
   offsets=(f.orbit(p)[1]-f.T-cycles*f.P/2)*1440
   out['k2_mode_minutes'][i]=[np.median(offsets[f.sec==j]) for j in (0,1)]
 finally:
  f.setup('.')
 late=pd.read_csv('late.csv');x=(late.TIME.values-f.obs[-1])*1440
 assert (late.QUALITY==0).all()
 out['gap']=max(np.diff(x))
 for col in late.columns[1:3]:
  u=late[col].values;u=u/np.median(u)-1
  fit=least_squares(lambda q:u+profile(q[:3],x,200/60)-np.polyval(q[3:],x/216),[0,.02,20,0,0,0])
  out[col]=[*fit.x[:3],fit.fun.std(),fit.x[1]/(np.linalg.inv(fit.jac.T @ fit.jac)[1,1]*sum(fit.fun**2)/(len(x)-6))**.5]
 for col in late.columns[-2:]:
  z=late[col].values;mask=abs(x)>65
  res=z-np.polyval(np.polyfit(x[mask],z[mask],2),x)
  out[col]=[res[abs(x)<20].mean(),res[mask].std()]
 px=pd.read_csv('pixels.csv');x=(px.btjd.values-f.obs[-1])*1440
 assert (px.quality==0).all()
 C=px.values[:,2:].reshape(-1,13,13)
 Y,X=np.indices((13,13));X=X-6.45077567;Y=Y-6.93757075;r=np.hypot(X,Y)
 C-=np.median(C[:,r>5],axis=1)[:,None,None]
 B=abs(x)>65;I=abs(x)<20
 Z=np.median(C[B],axis=0)-np.median(C[I],axis=0)
 w=np.maximum(Z-2*1.48*np.median(abs(Z[r>4]-np.median(Z[r>4]))),0)*(r<2.6)
 out['offset_pix']=[(w*X).sum()/w.sum(),(w*Y).sum()/w.sum()]
 out['apertures']=[1-np.median(C[I][:,r<j].sum(1))/np.median(C[B][:,r<j].sum(1)) for j in [1.5,2.5,3.5]]
 return out,dict(events=events,velocities=rv,forecast=forecast)
if __name__=='__main__':
 out,tables=audit()
 for k,t in tables.items():t.to_csv(k+'.csv',index=False,lineterminator='\n')
 Path('results.json').write_text(json.dumps(out,indent=2),encoding='utf8',newline='\n')
 print(out);print(tables['forecast'].iloc[[0,132,264,-1]].to_string(index=False))


