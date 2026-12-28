"""Compare motion against a fixed-position explanation. Do not interpret as a significance."""
from pathlib import Path
import pandas as pd,numpy as np
import requests,hashlib
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter,map_coordinates
def retrieve():
 q=pd.read_csv('ptf_target.csv').query("date=='2009-07-22'")
 a,d=q.pra.mean(),q.pde.mean()
 p=Path('july-static.fits')
 if not p.exists():
  url=f'https://www.legacysurvey.org/viewer/fits-cutout?ra={a:.7f}&dec={d:.7f}&layer=ls-dr10&pixscale=0.262&size=834&bands=grz'
  h=requests.get(url,timeout=45);h.raise_for_status();p.write_bytes(h.content)
 print(hashlib.sha256(p.read_bytes()).hexdigest())
 arr,hdr=fits.getdata(p,header=True);w=WCS(hdr).celestial
 steps=np.load('ptf_fields.npz')['steps']
 z=[]
 for r in q.itertuples():
  x,y=w.all_world2pix(r.pra+steps[:,0]/3600/np.cos(np.radians(d)),r.pde+steps[:,1]/3600,0)
  for im in arr:
   t=map_coordinates(gaussian_filter(im.astype(float),4),[y,x],order=1,cval=np.nan)
   m=np.nanmedian(t[1:]);scale=1.4826*np.nanmedian(abs(t[1:]-m))
   if scale>0:z.append(abs(t-m)/scale)
 pd.DataFrame(dict(E=steps[:,0],N=steps[:,1],peak=np.max(z,axis=0))).to_csv('july_legacy.csv',index=False)
def test():
 d=pd.read_csv('july_legacy.csv')
 a=pd.read_csv('julycentroids.csv')
 b=pd.read_csv('july_injections.csv')
 c=pd.read_csv('july_stationary.csv')
 assert len(b)==len(c)==len(d)-1
 x=a.score[0];delta=x*x-a.score[1]**2
 print('on',x,'excess square',delta,'static',d.peak[0])
 for cut in [1e6,4,3,2]:
  j=d.peak.values[1:]<cut
  print('cut',cut,'eligible',j.sum(),'score as high',sum(b.score[j]>=x),'delta as high',sum((b.score**2-c.score**2)[j]>=delta),'both',sum((b.score[j]>=x)&((b.score**2-c.score**2)[j]>=delta)))
if __name__=='__main__':
 if not Path('july_legacy.csv').exists():retrieve()
 test()
