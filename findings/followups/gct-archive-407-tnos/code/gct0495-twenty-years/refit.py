"""Rebuild the linkage fits with local JPL kernel and compiled solver, as in README."""
from solar import *
from scipy.optimize import least_squares
mu=gmasses.sum()
def seed(q,u,ob):
 a,e,i,w,Om=q.a_au,q.e,*np.radians([q.i_deg,q.peri_deg,q.node_deg])
 c,s=np.cos,np.sin
 ep=np.radians(23.4392911)
 rot=np.array([[1,0,0],[0,c(ep),s(ep)],[0,-s(ep),c(ep)]])
 P=np.array([c(w)*c(Om)-s(w)*s(Om)*c(i),c(w)*s(Om)+s(w)*c(Om)*c(i),s(w)*s(i)])@rot
 Q=np.array([-s(w)*c(Om)-c(w)*s(Om)*c(i),-s(w)*s(Om)+c(w)*c(Om)*c(i),c(w)*s(i)])@rot
 y=u
 for k in range(6):
  l=np.arctan2(y@Q,y@P)
  R=a*(1-e**2)/(1+e*np.cos(l))
  y=unit(u*(R-u@ob)+ob)
 v=np.sqrt(mu/(a*(1-e**2)))*(-s(l)*P+(e+c(l))*Q)
 return np.r_[R*y+v*(R/173.14463267),v]
def refit(d,x,t,step=4.):
 m=Motion(t,d.tdb.to_numpy(),d[['ox','oy','oz']].to_numpy(),step=step)
 u,e,n=axes(d.ra.to_numpy(),d.dec.to_numpy())
 floor=np.select([d.site=='705',d.site=='V00'],[.25,.18],default=.1)
 key=(d.site+d.date).to_numpy()
 c=np.outer(floor,floor)*(key[:,None]==key)
 L=np.linalg.inv(np.linalg.cholesky(c+np.diag(d.sigma.to_numpy()**2)))
 def res(x):
  v=m.path(x)-u
  return np.stack([(v*e).sum(1),(v*n).sum(1)],axis=1)*sec
 def cost(x):return (L@res(x)).ravel()
 a=np.array([1e-5]*3+[1e-7]*3)
 def J(x):return np.stack([(cost(x+h)-cost(x-h))/(2*b) for h,b in zip(np.diag(a),a)],axis=1)
 r=least_squares(cost,x,jac=J,x_scale='jac',xtol=1.e-12,max_nfev=65)
 return r.x,np.linalg.inv(r.jac.T@r.jac),r.fun@r.fun,norm(res(r.x)),r.success
def siteobs(d):
 t,obs,_,ok=sky(d.mjd.values,d.site.values)
 a=d.copy()
 a[['ox','oy','oz']]=obs;a['tdb']=t;a['known']=ok
 return a
def errors(b,x,T,C):
 m=Motion(T,b.tdb.values,b[['ox','oy','oz']].to_numpy(),step=2.)
 u,e,n=axes(b.ra.values,b.dec.values)
 pos=m.path(x)
 r=(u-pos)*sec
 resid=np.c_[(e*r).sum(1),(n*r).sum(1)]
 J=np.stack([(m.path(x+h)-m.path(x-h))*sec/2 for h in np.linalg.cholesky(C).T],axis=1)
 h=J@np.stack([e,n],axis=-1)
 g=np.einsum('nij,nik->njk',h,h)
 return resid,g

if __name__=="__main__":
 b=siteobs(pd.read_csv('published.csv',dtype={'site':str}))
 r=siteobs(pd.read_csv('itf.csv',dtype={'site':str}))
 z=pd.read_csv('signal.csv').query("orbit=='joint'").reset_index(drop=True)
 z['site']='W84'
 z=siteobs(z)
 assert b.known.all() and r.known.all() and z.known.all()
 j=len(b)//2
 u=axes(b.ra.to_numpy(),b.dec.to_numpy())[0][j]
 T=b.tdb.values[j]
 x=seed(pd.read_csv('catalog.csv').iloc[0],u,b[['ox','oy','oz']].to_numpy()[j])
 x=refit(b,x,T)[0]
 results=pd.read_csv('held.csv')
 targets={'itf':r,**dict(list(z.groupby('date')))}
 for w in [.15,.3,.6]:
  r['sigma']=w
  z['sigma']=w
  cases={'parent':b,'parent+itf':pd.concat([b,r]),'parent+decam':pd.concat([b,z]),'all':pd.concat([b,r,z])}
  for day in z.date.unique():
   cases['omit '+day]=pd.concat([b,r,z[z.date!=day]])
   cases['only '+day]=pd.concat([b,z[z.date==day]])
  for label,train in cases.items():
   y,V,chi,errs,ok=refit(train.reset_index(drop=True),x,T,2.)
   assert ok
   for t in results[(results.weight==w)&(results.train==label)].itertuples():
    vv,_=errors(targets[t.test],y,T,V)
    assert abs(norm(vv).max()-t.max)<.003
    assert abs(chi/(2*len(train)-6)-t.reduced_chi2)<.001
    if t.held and w==.3:print(label,'=>',t.test,'maximum offset %.4f arcsec'%norm(vv).max())
 print('All orbit comparisons passed.')
