"""Compare fixed positions and derive local centroids from DECam and reference images."""
from pathlib import Path
import json,hashlib,io
import numpy as np,pandas as pd
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.optimize import least_squares
from astropy.io import fits
from astropy.wcs import WCS
def measure(im,center,D,seeing):
 im=im.astype(float);im[~np.isfinite(im)]=np.nanmedian(im)
 s=seeing/2.355
 v=gaussian_filter(im,s)-gaussian_filter(im,3*s)
 a=np.mgrid[-4:5,-4:5].reshape(2,-1).T*4
 offs=np.vstack([[0,0],a[np.linalg.norm(a,axis=1)>0]])
 z=map_coordinates(v,(offs@D+center).T[::-1],order=1,cval=np.nan)
 med=np.nanmedian(z[1:]);mad=1.4826*np.nanmedian(abs(z[1:]-med))
 if not mad>0 or not np.isfinite(z[0]):raise ValueError('mask')
 z=(z-med)/mad
 i,j=np.rint(center).astype(int)
 cut=im[j-10:j+11,i-10:i+11].copy()
 y,x=np.mgrid[-10:11,-10:11];cut-=np.median(cut);sd=1.4826*np.median(abs(cut))
 def cost(t):
  amp,cx,cy,w,h,b=t
  return ((amp*np.exp(-.5*(((x-cx)/w)**2+((y-cy)/h)**2))+b-cut)/sd).flatten()
 t=least_squares(cost,[3*sd,center[0]-i,center[1]-j,s,s,0],bounds=([0,-5,-5,.5*s,.5*s,-5*sd],[np.inf,5,5,2*s,2*s,5*sd]),loss='soft_l1')
 e,n=np.linalg.solve(D.T,[i+t.x[1]-center[0],j+t.x[2]-center[1]])
 # Resample a sky-aligned square with east to the left. Only for display.
 gy,gx=np.mgrid[-60:61,-60:61];pix=-np.stack([gx,gy],axis=-1)@D*.22+center
 stamp=map_coordinates(gaussian_filter(im,1.15),pix.transpose(2,0,1)[::-1],order=1,cval=np.nan)
 stamp-=np.nanmedian(stamp);stamp/=1.4826*np.nanmedian(abs(stamp))
 return dict(score=z[0],better=(z[1:]>=z[0]).sum(),n=np.isfinite(z[1:]).sum(),east=e,north=n,offset=np.hypot(e,n),fwhm=seeing,wx=t.x[3]*2.355,wy=t.x[4]*2.355),z,stamp
