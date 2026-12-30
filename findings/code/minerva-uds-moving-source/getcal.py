"""Restore calibrated stamps and archive prefixes. JWST products are versioned."""
from raw import *
from concurrent.futures import ThreadPoolExecutor
def retrieve(r):
  n=r.obs_id
  path=Path('cal',n+'.npz')
  if path.exists():return
  url=end+r.source
  size=50760000
  b=bytearray()
  with requests.get(url,stream=True,headers={'Range':f'bytes=0-{size-1}'},timeout=120) as s:
    s.raise_for_status()
    for d in s.iter_content(262144):
      b.extend(d)
      if len(b)>=size:break
  b=bytes(b[:size])
  if hashlib.sha256(b).hexdigest()!=r.sha256_first50760000:
    raise ValueError(n+' processed archive version changed')
  with fits.open(io.BytesIO(b),lazy_load_hdus=True,memmap=False)as h:
    v=np.s_[r.y1:r.y1+412,r.x1:r.x1+412]
    np.savez_compressed(path,im=h['SCI'].data[v],dq=h['DQ'].data[v],header=h['SCI'].header.tostring(sep='\n'))
    Path('cal',n+'.json').write_text(json.dumps(dict(x1=r.x1,y1=r.y1,psf=r.psf)))
    Path('prefixes',n+'.fits').write_bytes(b[:17280000])
if __name__=='__main__':
  for p in ['cal','prefixes','raw']:Path(p).mkdir(exist_ok=True)
  q=pd.read_csv('detector_ledger.csv');q=q[~q.obs_id.str.endswith('long')]
  with ThreadPoolExecutor(2)as pool:list(pool.map(retrieve,q.itertuples()))
