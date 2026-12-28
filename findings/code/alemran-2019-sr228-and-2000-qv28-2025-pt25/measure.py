"""Measure PT25 at precomputed positions. Run from this folder, with the FITS files and reference tables in cache or here."""
from pathlib import Path
import csv,os,warnings,sys
import numpy as np
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares
from astropy.io import fits
from astropy.wcs import WCS,FITSFixedWarning
warnings.filterwarnings("ignore",category=FITSFixedWarning)
base=Path(__file__).resolve().parent
cache=base/'cache' if (base/'cache').is_dir() else base
def rows(fn):return list(csv.DictReader(open(base/fn)))
def save(fn,L):
 with open(fn,'w') as f:
  out=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in L for k in r)))
  out.writeheader();out.writerows(L)
def mad(x):return 1.4826*np.nanmedian(np.abs(x-np.nanmedian(x)))
def matrix(w,p):
 c,e,n=w.all_pix2world([p,p+[1,0],p+[0,1]],0)
 return np.stack((e-c,n-c),1)*np.array([np.cos(np.deg2rad(c[1])),1])[:,None]*3600
def inframe(p,im):return min(*p,*(np.array(im.shape[::-1])-1-p))
def template(x,y,s,t):
 # Gaussian integrated along a line with uniform brightness.
 L=np.hypot(*t)
 if L<.12:return np.exp(-.5*(x*x+y*y)/s**2)
 from scipy.special import erf
 q=(x*t[0]+y*t[1])/L; u=(x*t[1]-y*t[0])/L
 return np.exp(-.5*(u/s)**2)*(erf((q+L/2)/(np.sqrt(2)*s))-erf((q-L/2)/(np.sqrt(2)*s)))
def center(im,p,s,t,limit):
 n=int(np.ceil(3.5*s+.5*np.linalg.norm(t)))
 j,i=np.rint(p).astype(int)
 a=im[i-n:i+n+1,j-n:j+n+1].astype(float)
 y,x=np.mgrid[-n:n+1,-n:n+1];x=x+j-p[0];y=y+i-p[1]
 if not np.isfinite(a).all():return np.array([np.nan]*2),np.nan
 sky=np.median(a);a-=sky
 def fn(b):
  z=template(x-b[0],y-b[1],s,t)
  h=(a*z).sum()/(z*z).sum()
  return (a-h*z).ravel()
 v=least_squares(fn,[0.,0.],bounds=(-limit,limit),max_nfev=25).x
 z=template(x-v[0],y-v[1],s,t)
 return v,(a*z).sum()/np.sqrt((z*z).sum())/mad(a)
def register(r,w,p,im,s,M):
 # Gaia DR3 stars at observation epoch, robust local translation only.
 c=cache/('g'+r['gaia']+'.csv')
 stars=[]
 dt=(float(r['mjd'])-57388.5)/365.25
 for a in csv.DictReader(open(c)):
  if not a.get('pmra') or not a.get('pmdec') or not a.get('ruwe'):continue
  ra,de,pm,pd,g,u=[float(a[k]) for k in ('ra','dec','pmra','pmdec','phot_g_mean_mag','ruwe')]
  if u>1.4 or not 16<g<20:continue
  stars.append([ra+dt*pm/3.6e6/np.cos(np.deg2rad(de)),de+dt*pd/3.6e6])
 if not stars:return np.zeros(2),0,float('nan')
 pos=w.all_world2pix(stars,0);dif=[]
 for j in np.argsort(np.linalg.norm(pos-p,axis=1)):
  v=pos[j]
  if inframe(v,im)<20 or np.linalg.norm(v-p)<25:continue
  off,score=center(im,v,s,[0,0],3.)
  if score>12 and np.linalg.norm(off)<2.7:dif.append(off)
  if len(dif)>=25:break
 if len(dif)<5:return np.zeros(2),len(dif),float('nan')
 delta=np.median(dif,axis=0)
 return delta,len(dif),mad((dif-delta)@M.T)
def score(im,p,s,t,inv):
 # Identical translated positions, including target at index 0. No peak search.
 off=np.array([[0.,0.]]+[[a,b] for a in range(-60,61,4) for b in range(-60,61,4) if np.hypot(a,b)>=8])
 c=p+off@inv.T
 n=int(np.ceil(3.7*s+.5*np.linalg.norm(t)))
 y,x=np.mgrid[-n:n+1,-n:n+1]
 z=template(x,y,s,t); z/=np.sqrt((z*z).sum())
 a=map_coordinates(im,[c[:,1,None,None]+y,c[:,0,None,None]+x],order=1,cval=np.nan,output=float)
 v=np.sum((a-np.median(a,axis=(1,2),keepdims=True))*z,axis=(1,2))
 sig=mad(v[1:]);return (v-np.nanmedian(v[1:]))/sig
def measure(r,plots):
 ztf=r['site']=='I41'
 path=cache/(r['file'] if ztf else 'd'+r['file']+'.fits')
 res=dict(file=r['file'],utc=r['utc'],band=r['band'],site=r['site'],seconds=r['seconds'])
 with fits.open(path) as h:
  d=h[-1];w=WCS(d.header);im=d.data.astype(float)
  if not ztf:
   assert abs(h[0].header['MJD-OBS']+h[0].header['EXPTIME']/172800-float(r['mjd']))<1/86400
   assert d.header['CCDNUM']==int(r['hdu'])
  a,b=float(r['ra']),float(r['dec'])
  p=w.all_world2pix([[a,b]],0)[0]
  M=matrix(w,p);inv=np.linalg.inv(M);scale=np.sqrt(abs(np.linalg.det(M)))
  fw=d.header['SEEING']/scale if ztf else d.header['FWHM']
  s=fw/2.355
  t=inv@np.array([float(r[k]) for k in ('trail_east','trail_north')])
  res.update(detector=d.name,x=round(p[0],2),y=round(p[1],2),edge_px=round(inframe(p,im),1),fwhm_arcsec=round(fw*scale,3))
  if inframe(p,im)<np.ceil(4*s+np.linalg.norm(t)/2)+3:
   res['status']='outside' if inframe(p,im)<0 else 'edge'
   return res
  adjust,num,scatter=register(r,w,p,im,s,M)
  p+=adjust
  E,N=M@adjust
  v=score(im,p,s,t,inv)
  dev,_=center(im,p,s,t,1.5/scale);dx,dy=M@dev
  sep=np.hypot(dx,dy)
  ok=v[0]>=5 and sep<.75 and num>=5
  res.update(status='pass' if ok else 'below_cut',n_ref=num,ref_mad=round(scatter,3),cal_e=round(E,3),cal_n=round(N,3),forced=round(v[0],3),controls=np.isfinite(v[1:]).sum(),higher=(v[1:]>=v[0]).sum(),n5=(v[1:]>=5).sum(),east=round(dx,4),north=round(dy,4),sep=round(sep,4),fit_ra=round(a+dx/3600/np.cos(np.deg2rad(b)),8),fit_dec=round(b+dy/3600,8))
  if plots is not None:
   y,x=np.mgrid[8:-8.01:-.125,8:-8.01:-.125]
   xpix,ypix=np.einsum('ij,jkl->ikl',inv,np.array([x,y]))
   patch=map_coordinates(im,[p[1]+ypix,p[0]+xpix],order=1,cval=np.nan)
   plots[r['file']]=(patch-np.nanmedian(patch))/mad(patch)
   plots['controls_'+r['file']]=v
  return res
def run():
 plots={};out=[]
 for r in rows('image-inputs.csv'):
  z=measure(r,plots);out.append(z)
  print(z['file'][:18],z['status'],*(z.get(k,'') for k in ['edge_px','fwhm_arcsec','n_ref','ref_mad','forced','east','north','higher']),flush=True)
 save('measured.csv',out)
 if '--plots' in sys.argv:np.savez('images.npz',**plots)
if __name__=='__main__':run()
