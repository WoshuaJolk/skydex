from pathlib import Path
import pandas as pd,requests,concurrent.futures as cf
from astropy.io import fits
from astropy.wcs import WCS
import numpy as np,hashlib,sys
a=pd.read_csv('ptf_target.csv')
roots=['https://irsa.ipac.caltech.edu/ibe/data/ptf/images/level1/','https://irsa.ipac.caltech.edu/data/PTF/Level1/','https://irsa.ipac.caltech.edu/data/PTF/','https://irsa.ipac.caltech.edu/ibe/data/ptf/images/level1']
def probe(k):
 url=roots[k]+a.iloc[0].pfilename
 try:
  with requests.get(url,timeout=48,stream=True) as r:print(k,r.status_code,r.url[:150],r.headers.get('content-length'),next(r.iter_content(70)),flush=True)
 except Exception as e:print(str(e)[:110])
def get(r):
 url=roots[0]+r.pfilename;p=Path('ptf',str(r.expid)+'.fits')
 if p.exists():return
 try:
  q=requests.get(url,params=dict(center=f'{r.pra:.7f},{r.pde:.7f}',size='0.04deg'),timeout=58)
  q.raise_for_status()
  import gzip
  body=gzip.decompress(q.content) if q.content[:2]==bytes([31,139]) else q.content
  if body[:6]!=b'SIMPLE':raise ValueError(q.content[:64])
  p.write_bytes(body)
  print(r.expid,len(q.content),flush=True)
 except Exception as e:print(r.expid,str(e)[:115],flush=True)
if __name__=='__main__':
 Path('ptf').mkdir(exist_ok=True)
 with cf.ThreadPoolExecutor(1)as pool:
  if 'download' in sys.argv:list(pool.map(get,a.drop_duplicates('expid').itertuples()))
  else:list(pool.map(probe,range(3)))
