"""Measure all downloaded difference cutouts on a fixed trajectory and grid."""
from pathlib import Path
import hashlib
import pandas as pd,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter,map_coordinates
grid=np.array([(0,0)]+[(i,j) for i in range(-40,41,4) for j in range(-40,41,4) if np.hypot(i,j)>7])
assert len(grid)==433
def measure(r):
    p=Path('ztf',f'ek_{r.filefracday}_diff.fits')
    meta={'date':r.date,'filefracday':r.filefracday}
    if not p.is_file():return dict(meta,status='absent')
    meta.update(sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    with fits.open(p) as h:
        hd=next(a for a in h if a.data is not None)
        im=hd.data.astype(float)
        w=WCS(hd.header)
    im[im< -1000]=np.nan
    cc=np.cos(np.radians(r.ptd))
    x,y=w.all_world2pix(r.pta+grid[:,0]/3600/cc,r.ptd+grid[:,1]/3600,0)
    z=map_coordinates(gaussian_filter(im,1.1),[y,x],order=1,cval=np.nan)
    c=z[1:]
    num=np.isfinite(c).sum()
    meta['controls']=num
    if num<300 or not np.isfinite(z[0]):return dict(meta,status='masked')
    med=np.nanmedian(c);sd=1.4826*np.nanmedian(abs(c-med))
    if not sd>0:return dict(meta,status='flat')
    return dict(meta,status='used',background=med,sigma=sd,**{'t%d'%j:v for j,v in enumerate((z-med)/sd)})
q=pd.read_csv('nights.csv',float_precision='round_trip')
p=pd.DataFrame([measure(r) for r in q.itertuples()])
print(p.status.value_counts())
p.to_csv('values.csv.gz',index=False,float_format='%.10g')
