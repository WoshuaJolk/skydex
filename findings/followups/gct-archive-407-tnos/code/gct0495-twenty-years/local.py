"""Exploratory peak selection starting from CFHT. Apply the same search at displaced positions."""
from sample import *
from scipy.ndimage import maximum_filter
def search(key,im,center,D,fwhm,r):
 a=im.astype(float);a[~np.isfinite(a)]=np.nanmedian(a)
 u=fwhm/2.355
 z=gaussian_filter(a,u)-gaussian_filter(a,3*u)
 field=z[30:-30,30:-30]
 z=(z-np.median(field))/(1.4826*np.median(abs(field-np.median(field))))
 y,x=np.where((maximum_filter(z,size=5)==z)&(z>3))
 pos=(np.c_[x,y]-center)@np.linalg.inv(D)
 offsets=np.mgrid[-4:5,-4:5].reshape(2,-1).T*4
 for j,off in enumerate(offsets):
  east,north=off
  dist=np.linalg.norm(pos+[r.dra,r.dde]-off,axis=1)
  chosen=np.where(dist<=4)[0]
  info=dict(key=key,grid=j,dx=east,dy=north,n=len(chosen))
  if len(chosen):
   i=chosen[np.argmin(dist[chosen])]
   xy=[x[i],y[i]]
   st,_,_=measure(a,xy,D,fwhm)
   d=pos[i]-off+[st['east'],st['north']]
   info.update(prior=dist[i],peak=z[y[i],x[i]],east=d[0],north=d[1],miss=np.linalg.norm(d),ra=r.ra+d[0]/3600/np.cos(np.radians(r.de)),dec=r.de+d[1]/3600)
  yield info
if __name__=='__main__':
 # Use the measured offsets in the sky plane for the grid test and refit the unshifted points.
 from refit import *
 v=pd.read_csv('local.csv')
 a=v.groupby('grid').miss.agg(['count','max'])
 print('Tracks with 4 peaks',sum(a['count']==4),'of',len(a))
 print(a.loc[a['count']==4].sort_values('max').head())
 p=v[(v.dx==0)&(v.dy==0)].copy()
 print(p[['key','n','prior','peak','miss']].round(3).to_string(index=False))
 assert len(p)==4 and p.n.eq(1).all()
 p=p.merge(pd.read_csv('trial.csv')[['key','mjd','date']])
 p['site']='W84'
 b=siteobs(pd.read_csv('published.csv',dtype={'site':str}))
 s=siteobs(pd.read_csv('itf.csv',dtype={'site':str}))
 z=siteobs(p)
 j=len(b)//2
 T=b.tdb.values[j]
 u=axes(b.ra.to_numpy(),b.dec.to_numpy())[0][j]
 x=seed(pd.read_csv('catalog.csv').iloc[0],u,b[['ox','oy','oz']].to_numpy()[j])
 x=refit(b,x,T)[0]
 for w in [.15,.3,.6]:
  z['sigma']=w
  y,V,chi,errs,ok=refit(pd.concat([b,z],ignore_index=True),x,T,2.)
  assert ok
  print('Subaru separation [arcsec] at',w,norm(errors(s,y,T,V)[0]))
