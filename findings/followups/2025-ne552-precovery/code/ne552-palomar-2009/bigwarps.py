import pandas as pd,numpy as np,requests,json,io,hashlib
from astropy.io import fits
from astropy.wcs import WCS
from pathlib import Path
for i,r in pd.read_csv('scores.csv').head(3).iterrows():
 p=Path('early%d.npz'%i)
 if p.exists(): continue
 h=requests.get('https://ps1images.stsci.edu'+r.filename,timeout=60);h.raise_for_status()
 print(i,len(h.content),flush=True)
 assert hashlib.sha256(h.content).hexdigest()==r.sha256
 with fits.open(io.BytesIO(h.content))as f:
  hdr=f[1].header;print({k:v for k,v in hdr.items()if 'MJD' in k or 'SEEING' in k or 'EXPT' in k or 'MAG' in k},flush=True)
  w=WCS(hdr)
  print(w.all_world2pix([[r.ra_both,r.dec_both]],0),f[1].shape,flush=True)
  np.savez_compressed(p,stamp=f[1].data.astype('f4'),hdr=w.to_header().tostring())
