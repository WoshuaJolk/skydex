"""Reduce MAST TESScut products to half-hour samples and sky coordinates."""
import numpy as np
import pandas as pd
import io, zipfile, json
from pathlib import Path
from astropy.io import fits
from astropy.wcs import WCS

sectors=[12,13,39,66,93,103,104]
ra,dec=265.539043,-56.025933
def cut(s):
    fn=Path(f's{s}.npz')
    with zipfile.ZipFile(f's{s}.zip') as z:
        name=next(t for t in z.namelist() if t.endswith('.fits'))
        with fits.open(io.BytesIO(z.read(name)),memmap=False) as h:
            w=WCS(h[2].header)
            u,v=w.all_world2pix(ra,dec,0)
            d=h[1].data
            t=np.array(d['TIME'],float)
            f=np.array(d['FLUX'],np.float32)
            # Require valid central pixels and a quality mask of zero.
            q=(d['QUALITY']==0)&np.isfinite(t)
            x,y=round(float(u)),round(float(v))
            cam,ccd=h[0].header['CAMERA'],h[0].header['CCD']
            col,row=h[1].header["1CRV5P"]+u,h[1].header["2CRV5P"]+v
            print(s,cam,ccd,len(t),q.sum(),f.shape, np.round([u,v,col,row],2), np.isfinite(f[q,y,x]).sum(),np.nanmedian(f[q,y,x]),np.round([np.nanmin(t),np.nanmax(t)],3),flush=True)
            print("finite", np.isfinite(f[q]).all((1,2)).sum(), "aperture",np.isfinite(f[q,y-2:y+3,x-2:x+3]).all((1,2)).sum(), flush=True)
            if col < 45 or col > 2092:
                print("Target outside active columns",s,col)
                return
            if not np.isfinite(f[q,y,x]).any() or np.nanmedian(f[q,y,x])==0:
                return
            q &= np.isfinite(f[:,y-2:y+3,x-2:x+3]).all((1,2))&(f[:,y,x]!=0)
            F=f[q].reshape(q.sum(),-1)
            idx,ii,n=np.unique(np.floor(t[q]*48),return_inverse=True,return_counts=True)
            time=np.bincount(ii,t[q])/n
            img=np.column_stack([np.bincount(ii,z)/n for z in F.T]).reshape(-1,*f.shape[1:])
            jac=w.pixel_scale_matrix*3600
            np.savez(fn,t=time,im=img,xy=[u,v],jac=jac,det=[cam,ccd,col,row],n=n,count=len(t),kept=q.sum())
if __name__=='__main__':
    for sector in sectors:cut(sector)
