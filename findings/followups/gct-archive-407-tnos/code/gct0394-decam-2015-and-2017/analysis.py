from pathlib import Path
import numpy as np,pandas as pd,os,requests,hashlib
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
def path(r):return Path('cache',r.key+'-'+str(r.hdu)+'.fits')
def get(r):
 p=path(r)
 if p.exists(): return
 u='https://astroarchive.noirlab.edu/api/retrieve/'+r.md5sum+'/?hdus=0,'+str(r.hdu)
 s=requests.get(u,timeout=150)
 s.raise_for_status()
 assert s.content.startswith(b'SIMPLE')
 p.write_bytes(s.content)
if __name__=='__main__':
 Path('cache').mkdir(exist_ok=True)
 q=pd.concat([pd.read_csv('data15.csv'),pd.read_csv('data17.csv')])
 for r in q.itertuples():
    get(r)
    assert hashlib.sha256(path(r).read_bytes()).hexdigest()==r.sha256
