import numpy as np,pandas as pd,requests,hashlib,io,json,warnings
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.wcs import WCS
from pathlib import Path
warnings.filterwarnings('ignore')
def work(row):
 p=Path('warps',row.shortname+'.npz')
 if p.exists():return
 try:
  url='https://ps1images.stsci.edu'+row.filename
  a=requests.get(url,timeout=75)
  a.raise_for_status()
  if len(a.content)>100e6:raise ValueError(len(a.content))
  with fits.open(io.BytesIO(a.content),memmap=False) as hd:
   h=hd[1].header
   w=WCS(h);x,y=w.all_world2pix([[row.pta,row.ptd]],0)[0]
   i,j=int(round(x)),int(round(y));rad=372
   i0=max(0,i-rad);j0=max(0,j-rad)
   im=hd[1].section[j0:j+rad+1,i0:i+rad+1].astype('f4')
   if not im.size:raise ValueError('off')
   m=dict(x=x-i0,y=y-j0,i0=i0,j0=j0,exp=h['EXPTIME'],mid=h['MJD-OBS']+h['EXPTIME']/172800,sha=hashlib.sha256(a.content).hexdigest())
   np.savez_compressed(p,stamp=im,row=json.dumps(m),hdr=w.to_header().tostring())
   q=im[j-j0-10:j-j0+11,i-i0-10:i-i0+11]
   print(row.shortname,round(x),round(y),q.size,np.isfinite(q).sum(),np.nanmedian(q),flush=True)
 except Exception as e: print(row.shortname,str(e)[:90],flush=True)
if __name__=='__main__':
 d=pd.read_csv('ps1warps.csv')
 d=d[(d['filter'].isin(['g','r','i']))&(d.mjd<56700)]
 with ThreadPoolExecutor(3) as p:list(p.map(work,d.itertuples(index=False)))
