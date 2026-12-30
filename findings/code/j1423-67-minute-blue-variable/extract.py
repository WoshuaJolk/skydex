from pathlib import Path
import numpy as np
from scipy.signal import savgol_filter
from astropy.io import fits
from astropy.wcs import WCS
import pandas as pd
from types import SimpleNamespace
import sys

def prep(file,row):
 h=fits.open(file,memmap=False)
 x,y=map(float,WCS(h[2].header).world_to_pixel_values(row.RA,row.Dec));d=h[1].data
 t=d.TIME.astype(float);F=d.FLUX.astype(float);k=(d.QUALITY==0)&np.isfinite(t)&np.isfinite(F).all(axis=(1,2))
 ny,nx=F.shape[1:];yy,xx=np.mgrid[:ny,:nx];r=np.hypot(xx-x,yy-y).ravel()
 F=F[k].reshape(sum(k),-1);t=t[k];cad=np.median(np.diff(t));h.close()
 # reject common outliers and high background
 bg=np.median(F,axis=1);mask=bg<np.median(bg)+8*np.median(abs(bg-np.median(bg)))
 t=t[mask];F=F[mask];t0=t.copy()
 R=np.zeros_like(F)
 for v in np.split(np.arange(len(t)),np.where(np.diff(t)>max(3*cad,.08))[0]+1):
  if len(v)<9:continue
  a=F[v];win=int(.35/cad)//2*2+1;win=min(win,(len(v)-1)//2*2+1)
  a=a-savgol_filter(a,win,2,axis=0);sigma=1.4826*np.median(abs(a-np.median(a,axis=0)),axis=0)
  R[v]=np.clip(a,-6*sigma,6*sigma)
 good=np.any(R!=0,axis=1);t=t[good];R=R[good]
 V=R[:,r>2.25];V=V/np.maximum(V.std(axis=0),1e-9)
 q=np.linalg.eigh(V.T@V)[1][:,-4:];Z=np.column_stack((np.ones(len(t)),V@q))
 D=R-Z@np.linalg.lstsq(Z,R,rcond=None)[0]
 wt=np.exp(-.5*(r/.78)**2);wt[r>1.85]=0;wt/=wt.sum()
 return t,D,wt,R,x,y,r,nx,cad

if __name__ == '__main__':
    loc = SimpleNamespace(RA=215.976751, Dec=-51.002507)
    t,D,weight,R,x,y,r,nx,cad=prep(sys.argv[1],loc)
    print('Zero-based detector coordinates within cutout',x,y)
    pd.DataFrame(dict(btjd=t,psf=D@weight,center=D[:,r.argmin()],raw=R@weight)).to_csv(sys.argv[2],index=False,float_format='%.7f')
