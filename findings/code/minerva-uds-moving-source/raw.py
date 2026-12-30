import pandas as pd,numpy as np,json,requests,io,hashlib,time,sys,os
from pathlib import Path
from astropy.io import fits
from concurrent.futures import ThreadPoolExecutor
end='https://mast.stsci.edu/api/v0.1/Download/file?uri='
def get(row):
 n=row.obs_id
 out=Path('raw')/(n+'.npz')
 if out.exists():return
 for j in range(3):
  url=end+['mast:JWST/product/','mast%3AJWST%2Fproduct%2F','mast:JWST/product/'][j]+n+'_uncal.fits'
  t=time.time()
  try:
   with requests.get(url,timeout=80,stream=True) as r:
    if r.status_code not in (200,206):print(n,r.status_code,r.text[:78],flush=True);continue
    b=bytearray()
    for c in r.iter_content(512*1024):
     b.extend(c)
     if len(b)>85_000_000:raise ValueError('oversize')
   with fits.open(io.BytesIO(b),memmap=False) as h:
    a=h['SCI'].data
    if a.shape!=(1,6,2048,2048): raise ValueError(a.shape)
    x,y=int(row.x1),int(row.y1)
    assert h[0].header['PROGRAM']=='07814' and abs(h[0].header['EXPMID']-row.mid)<2./86400
    np.savez_compressed(out,cube=a[0,:,y:y+412,x:x+412],primary=h[0].header.tostring(sep='\n'),header=h[1].header.tostring(sep='\n'))
   rec={'id':n,'url':url,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'x1':x,'y1':y}
   with open('receipt.jsonl','a') as f:print(json.dumps(rec),file=f)
   print(n,'done',len(b),round(time.time()-t,1),flush=True);return
  except Exception as e: print(n,str(e)[:147],flush=True)
  time.sleep(2.)
if __name__=='__main__':
 Path('raw').mkdir(exist_ok=True)
 d=pd.read_csv('detector_ledger.csv');d=d[~d.obs_id.str.endswith('long')].sort_values(['filter','obs_id'])
 with ThreadPoolExecutor(2) as p:list(p.map(get,d.itertuples()))
