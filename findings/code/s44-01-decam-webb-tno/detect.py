from pathlib import Path
import os,sys,time,warnings
import numpy as np,pandas as pd
from scipy.spatial import cKDTree
from scipy import ndimage as ndi
from astropy.wcs import WCS
import fitsio,sep
warnings.filterwarnings('ignore',category=UserWarning)
root=Path(os.environ.get('IMGTMP','mosaics'))
def openimg(key):
 return fitsio.FITS(str(next(root.glob(key+'.fits.*'))),'r')
def to_w(h):
 return WCS({k:h[k] for k in h.keys() if k not in [None,'','COMMENT','HISTORY','CONTINUE']})
def stats(pic):
 quick=pic[::14,::16];quick=quick[np.isfinite(quick)]
 lo,med,hi=np.percentile(quick,[16,50,84])
 return np.array([lo,med,hi,med-lo])
def gauss(sig,k=4):
 x=np.arange(-k,k+1);k=np.exp(-.5*(x/sig)**2)
 return np.outer(k,k).astype('f4')/np.sum(k)**2
def get(f,i):
 z=f[i];im=z.read();h=z.read_header()
 return im,h,to_w(h)
