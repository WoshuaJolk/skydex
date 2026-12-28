"""Exploratory check of the brightest location near each fixed annual prediction."""
from pathlib import Path
import pandas as pd,numpy as np, hashlib
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter,map_coordinates
t=pd.read_csv('nights.csv',float_precision='round_trip').merge(pd.read_csv('values.csv.gz').query("status=='used'"),on=['date','filefracday'])
dy,dx=np.mgrid[-32:33,-32:33]*.25
v=[]
for r in t.itertuples():
    p=Path('ztf',f'ek_{r.filefracday}_diff.fits')
    assert hashlib.sha256(p.read_bytes()).hexdigest()==r.sha256
    with fits.open(p) as h:
        hd=next(a for a in h if a.data is not None)
        im=hd.data.astype(float)
        w=WCS(hd.header)
    im[im< -1000]=np.nan
    x,y=w.all_world2pix(r.pta+dx/3600/np.cos(np.deg2rad(r.ptd)),r.ptd+dy/3600,0)
    val=(map_coordinates(gaussian_filter(im,1.1),[y,x],order=1,cval=np.nan)-r.background)/r.sigma
    assert abs(val[32,32]-r.t0)<1e-5
    v.append(val)
v=np.clip(v,-4,4)
years=t.date.str[:4].astype(int)
out=[]; fields=[]
for year in list(np.unique(years))+[0]:
    sub=v[years==year] if year else v
    zz=np.nanmean(sub,axis=0)
    zz[np.isfinite(sub).mean(axis=0)<.9]=np.nan
    j,i=np.unravel_index(np.nanargmax(zz),zz.shape)
    out.append(dict(year=year,n=len(sub),east=dx[j,i],north=dy[j,i],delta=np.hypot(dx[j,i],dy[j,i]),on=zz[32,32],peak=zz[j,i]))
    fields.append(zz)
z=pd.DataFrame(out);z.to_csv('peaks.csv',index=False)
print(z.round(3).to_string(index=False))
np.savez_compressed('maps.npz',means=np.array(fields,dtype='f4'))
