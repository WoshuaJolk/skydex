from pathlib import Path
import gzip,hashlib,requests,io,sys
import pandas as pd,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
def fetch(r,suffix,key):
 p=Path('ztf',f'{key}_{r.filefracday}_{suffix}.fits')
 code={'diff':'scimrefdiffimg.fits.fz','sci':'sciimg.fits'}[suffix]
 url=r.url+code
 params=dict(center='%.7f,%.7f'%(r.pta,r.ptd),size='0.04')
 if p.exists():return
 try:
    x=requests.get(url,params=params,timeout=45)
    x.raise_for_status()
    data=gzip.decompress(x.content) if x.content[:2]==b'\x1f\x8b' else x.content
    assert data[:6]==b'SIMPLE' and len(data)<1e6
    with fits.open(io.BytesIO(data)) as h:
      im=next(a for a in h if a.data is not None); w=WCS(im.header)
      xx,yy=w.all_world2pix([[r.pta,r.ptd]],0)[0]; print(p,len(data),im.shape,round(xx,2),round(yy,2),flush=True)
    p.write_bytes(data)
 except Exception as e: print('Failed',r.date,suffix,str(e)[:100],flush=True)
if __name__=='__main__':
 key=sys.argv[1]
 q=pd.read_csv('ztf/'+key+'_plan.csv')
 for mode in sys.argv[2:] or ['diff','sci']:
    for r in q.itertuples():fetch(r,mode,key)
