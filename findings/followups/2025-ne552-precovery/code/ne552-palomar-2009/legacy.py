from pan import *
import requests,hashlib
from astropy.io import fits
from astropy.wcs import WCS
from concurrent.futures import ThreadPoolExecutor
def getcut(k):
 day,a=k
 ra=a.ra_both.mean();de=a.dec_both.mean()
 url=f'https://www.legacysurvey.org/viewer/fits-cutout?ra={ra:.7f}&dec={de:.7f}&layer=ls-dr10&pixscale=0.262&size=251&bands=grz'
 f=Path('legacy',day+'.fits')
 try:
  if not f.exists():
   h=requests.get(url,timeout=60);h.raise_for_status()
   if h.content[:6]!=b'SIMPLE':raise ValueError(h.content[:55])
   f.write_bytes(h.content)
  p=fits.getdata(f)
  print(day,p.shape,np.isfinite(p).mean(),np.nanstd(p),flush=True)
  return [day,url,hashlib.sha256(f.read_bytes()).hexdigest()]
 except Exception as e:print(day,str(e)[:90],flush=True)
if __name__=='__main__':
 Path('legacy').mkdir(exist_ok=True)
 with ThreadPoolExecutor(1) as pool:rows=list(pool.map(getcut,d.groupby('date')))
 pd.DataFrame([v for v in rows if v],columns=['date','url','sha256']).to_csv('legacy.csv',index=False)
