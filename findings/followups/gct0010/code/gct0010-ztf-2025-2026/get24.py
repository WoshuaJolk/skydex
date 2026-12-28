import pandas as pd,numpy as np, requests, hashlib
from pathlib import Path
from astropy.io import fits
from astropy.wcs import WCS
from concurrent.futures import ThreadPoolExecutor
d=pd.read_csv('potential.csv')
d=d[d.date.str.startswith('2024')].copy()
Path('cache').mkdir(exist_ok=True)
def work(r):
 p=Path('cache')/(r.key+'-'+str(r.hdu)+'.fits')
 href=f'https://astroarchive.noirlab.edu/api/retrieve/{r.md5sum}/?hdus=0,{r.hdu}'
 if not p.exists():
  f=requests.get(href,timeout=65);f.raise_for_status();p.write_bytes(f.content)
 with fits.open(p) as h:
  w=WCS(h[1].header)
  x,y=w.all_world2pix([[r.pra,r.pde]],0)[0]
  print(r.key,h[1].shape,x,y,flush=True)
  return dict(file=p.name,uri=href,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),x=x,y=y)
with ThreadPoolExecutor(3) as pool:
 z=pd.DataFrame(list(pool.map(work,d.itertuples())))
 z.to_csv('observations24.csv',index=False)
