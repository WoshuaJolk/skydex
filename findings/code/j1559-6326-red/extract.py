from pathlib import Path
import requests
d=Path(__file__).resolve().parent/"cutouts"
ra,dec=239.979736707,-63.44993354
import zipfile,io,numpy as np,pandas as pd
from scipy.ndimage import median_filter
from astropy.io import fits
from astropy.wcs import WCS
from astropy.timeseries import LombScargle
from astropy.coordinates import get_body_barycentric,SkyCoord
from astropy.time import Time
from astropy.constants import c
import astropy.units as u
d.mkdir(exist_ok=True)
def load(sec):
 f=d/f't{sec}.npz'
 if f.exists():
  z=np.load(f);return z['t'],z['flux'],z['x'],z['y']
 archive=d/f's{sec}.zip'
 if not archive.exists():
  response=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',params=dict(ra=ra,dec=dec,x=9,y=9,units='px',sector=sec),timeout=180)
  response.raise_for_status()
  if not response.content.startswith(b'PK'):raise ValueError("Not a TESSCut archive")
  archive.write_bytes(response.content)
 with zipfile.ZipFile(archive) as z:
  with fits.open(io.BytesIO(z.read(next(n for n in z.namelist()if n.endswith('.fits')))))as h:
   x,y=WCS(h[2].header).all_world2pix([[ra,dec]],0)[0]
   a=h[1].data;t=a['TIME'].astype(float);q=a['QUALITY'];z=a['FLUX'].astype(float).reshape(len(t),-1);sel=(q==0)&np.isfinite(t)&np.isfinite(z).all(1)
   if not sel.any():
    z[:,~np.isfinite(z).any(0)]=0;sel=(q==0)&np.isfinite(t)&np.isfinite(z).all(1)
   t=t[sel]-a['TIMECORR'][sel];z=z[sel]
   v=SkyCoord(ra,dec,unit='deg').cartesian.xyz.value
   sample=np.linspace(min(t),max(t),200)
   corr=v@(get_body_barycentric('earth',Time(2457000+sample,format='jd',scale='tdb')).xyz/c).to_value(u.day)
   t=t+np.interp(t,sample,corr)
 yy,xx=np.indices((9,9));R=np.hypot(xx-x,yy-y).ravel()
 z-=np.median(z,0);z-=np.median(z[:,R>3],axis=1)[:,None]
 z-=median_filter(z,(int(.23/np.median(np.diff(t)))//2*2+1,1))
 k=np.median(abs(z),1);sel=k<np.median(k)*4
 t,z=t[sel],z[sel];z=np.clip(z,-7*1.4826*np.median(abs(z),0),7*1.4826*np.median(abs(z),0))
 np.savez(f,t=t,flux=z,x=x,y=y)
 return t,z,x,y
from astropy.utils import iers
iers.conf.auto_download=False
from check import source,secs,masks
def rebuild(sec,f,zero):
    t,z,x,y=load(sec)
    grid=np.linspace(min(t),max(t),60)
    tt=np.interp(t,grid,Time(2457000+grid,format='jd',scale='tdb').tcb.jd-2455197.5)
    r=np.hypot(*np.meshgrid(np.arange(9)-x,np.arange(9)-y)).ravel()
    h=z@np.exp(-.5*(r/.72)**2)
    k=abs(h-np.median(h))<5*1.4826*np.median(abs(h-np.median(h)))
    tt,z,h=tt[k],z[k],h[k]
    np.savetxt(d/f's{sec}.csv',np.c_[tt,h,z[:,r<1.8].sum(1)],fmt=['%.9f','%.5f','%.5f'],header='day,weighted,aperture',comments='',delimiter=',')
    b,l=masks((tt*f-zero+.5)%1)
    im=(z[b].mean(0)-z[l].mean(0)).reshape(9,9)
    print(sec,'target xy',x,y,'peak xy',np.unravel_index(im.argmax(),im.shape)[::-1])
    np.savetxt(d/f'map{sec}.csv',im,fmt='%.7g',delimiter=',')
if __name__=='__main__':
    _,f,zero=source()
    for sec in secs:rebuild(sec,f,zero)
