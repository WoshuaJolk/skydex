"""Optional re-extraction from original 7x7 TESSCut FITS files.
Place one file per sector in the working directory, named S34.fits etc.
Center on 128.102312, -37.194116 degrees using MAST TESSCut.
Writes new tables in the working directory. The offline check uses
the supplied sector tables and does not require a download.
"""
from pathlib import Path
from astropy.io import fits
from astropy.wcs import WCS
import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter1d

def flux(sec):
    with fits.open(f'S{sec}.fits') as h:
        d=h[1].data
        x,y=WCS(h[2].header).all_world2pix([[128.102312,-37.194116]],0)[0]
        t=d['TIME'].astype(float)
        F=d['FLUX'].astype(float)
        use=np.isfinite(t)&np.isfinite(F).all(axis=(1,2))&(d['QUALITY']==0)
        t,F=t[use],F[use]
    iy,ix=np.indices(F.shape[1:])
    D=np.hypot(ix-x,iy-y)
    med=np.median(F,axis=0)
    outer=(D>2.7)&(med<=np.median(med[D>2.7]))
    z=(F-np.median(F[:,outer],axis=1)[:,None,None]).reshape(len(t),-1)
    r=z-gaussian_filter1d(z,.047/np.median(np.diff(t)),axis=0)
    diff=abs(r-np.median(r,axis=0))
    clean=(diff<6*1.4826*np.median(diff,axis=0)).mean(axis=1)>.975
    v=r[clean,D.argmin()]
    return pd.DataFrame(dict(sector=sec,dt=(t[clean]-2200).round(6),flux=(v/v.std()).round(4)))

for i,group in enumerate([[34,35,61],[62,88],[89],[109],[110,111]],1):
    block=pd.concat([flux(s) for s in group],ignore_index=True)
    block.to_csv(Path(f'rebuilt_tess{i}.csv'),index=False)
