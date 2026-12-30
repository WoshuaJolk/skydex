import numpy as np,glob,os
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.optimize import least_squares,minimize
from astropy.coordinates import SkyCoord
import warnings
warnings.filterwarnings('ignore',module='astropy.wcs')
ra,dec=337.12940934,-25.13152569
ref=SkyCoord(ra,dec,unit='deg')
radio=np.array([.480175,-1.163304])
g=np.genfromtxt('gaia',delimiter='\t',skip_header=next(i for i,l in enumerate(open('gaia')) if l.startswith('---'))+1,invalid_raise=False)
g=g[np.isfinite(g[:,2])&(g[:,5]<1.4)&(g[:,4]<20.8)]
def images():
 for f in ["ls-dr10.fits","ls-i.fits"]+sorted(glob.glob("hips?.fits")):
  d,h=fits.getdata(f,header=True);w=WCS(h).celestial
  for a,b in zip(d.reshape(-1,*d.shape[-2:]),h.get('BANDS','i') if not f.startswith('hips') else f[4]):
   if (f=="ls-dr10.fits" and b=="r") or np.std(a)==0:continue
   yield ('PS' if 'hips' in f else 'W' if 'wise' in f else 'LS')+b,a.astype(float),w
def grid(a,w):
 p=np.abs(w.pixel_scale_matrix[0,0])*3600
 x0,y0=w.world_to_pixel(ref)
 y,x=np.indices(a.shape)
 return p,(x0-x)*p,(y-y0)*p
def offset(w,x,y):
 return np.array([v.arcsec for v in ref.spherical_offsets_to(w.pixel_to_world(x,y))])
def stars(a,w):
 p,X,Y=grid(a,w)
 rows=[]
 for r,d,mu,mv,mag,*_ in g:
  x,y=w.world_to_pixel_values(r,d)
  if min(x,y,a.shape[1]-x,a.shape[0]-y)*p<3:continue
  xi,yi=(w.world_to_pixel(ref)-np.array([x,y]))*np.array([p,-p])
  k=(X-xi)**2+(Y-yi)**2<2.7**2
  z=a[k];z=(z-np.median(z))/(z.max()-np.median(z))
  if not np.isfinite(z).all():continue
  def res(t):
   u,v,s,h,b=t
   return h*np.exp(-((X[k]-xi-u)**2+(Y[k]-yi-v)**2)/(2*s*s))+b-z
  t=least_squares(res,[0,0,.6,1,0]).x
  if 0.2<t[2]<1.1 and np.linalg.norm(t[:2])<.8: rows.append(t)
 return np.array(rows)
if __name__=='__main__':
 for n,a,w in images():
  p,X,Y=grid(a,w);b=gaussian_filter(a,.36/p)
  k=np.unravel_index(np.argmax(np.where(X*X+Y*Y<25,b,-np.inf)),a.shape)
  print(n,p,X[k].round(2),Y[k].round(2),b[k].round(3),np.nanmedian(b),w.pixel_scale_matrix[0,0])
  if n.startswith('W'):continue
  t=stars(a,w);print(t[:,:2].round(2).T,'median',np.median(t,axis=0)[:3].round(3))
