from measure import *
import csv
def centres(a,w):
 p,X,Y=grid(a,w);x0,y0=w.world_to_pixel(ref)
 k=(abs(X)<20)&(abs(Y)<20)
 sz=int(np.sqrt(k.sum()))
 bg=np.nanmedian(a[np.hypot(X,Y)>20])
 b=gaussian_filter(a-bg,.33/p)
 b=b/np.nanmax(b[(X*X+Y*Y)<9])
 def sample(x,y):
  return map_coordinates(b,[(y0+y/p).ravel(),(x0-x/p).ravel()],order=3,prefilter=False)
 from scipy.ndimage import spline_filter
 b=spline_filter(np.nan_to_num(b))
 pk=minimize(lambda t:-sample(*t)[0],np.array([.15,-.3]),method='Nelder-Mead',options={'xatol':1e-6}).x
 yield 'peak',0,pk
 for r in [1.5,3,5,8,12]:
  y,x=np.mgrid[-r:r+.01:.25,-r:r+.01:.25];k=x*x+y*y<=r*r
  x=x[k];y=y[k]
  def asym(t):
   return sample(t[0]+x,t[1]+y)-sample(t[0]-x,t[1]-y)
  yield 'rotation',r,least_squares(asym,pk,loss='soft_l1',f_scale=.03).x
  def gauss(t):
   u,v,theta,s,q,h,sky=t
   e=x-u;d=y-v
   g=e*np.sin(theta)+d*np.cos(theta);l=e*np.cos(theta)-d*np.sin(theta)
   return sky+h*np.exp(-.5*((g/s)**2+(l/s/q)**2))-vals
  vals=sample(x,y)
  yield 'gaussian',r,least_squares(gauss,[*pk,-.5,2,.5,.9,.05],bounds=([-2,-2,-2,.25,.15,.01,-2],[2,2,1,10,1.5,5,2]),loss='soft_l1',f_scale=.03).x[:2]
 for r in [3,5,7,9,11]:
  theta=np.linspace(0,2*np.pi,90,endpoint=False)
  def resid(t):
   u,v,pa,q,h=t
   g=r*np.cos(theta);l=r*q*np.sin(theta)
   return sample(u+g*np.sin(pa)+l*np.cos(pa),v+g*np.cos(pa)-l*np.sin(pa))-h
  t=least_squares(resid,[.1,-.2,-.45,.5,.1],bounds=([-2,-2,-1,.25,-1],[2,2,.25,1,1]),loss='soft_l1',f_scale=.012).x
  yield 'ellipse',r,t[:2]
if __name__=='__main__':
 with open('fits.csv','w') as out:
  s=csv.writer(out);s.writerow('band method radius east north gaia_e gaia_n'.split())
  for n,a,w in images():
   if n.startswith('W'):continue
   correct=np.median(stars(a,w),axis=0)[:2]
   for meth,r,c in centres(a,w):s.writerow([n,meth,r,*(c-correct),*correct])
