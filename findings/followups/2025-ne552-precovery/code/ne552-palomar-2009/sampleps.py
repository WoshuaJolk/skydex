"""Measure PS1 warps on a prescribed trajectory. Missing pixels are never filled."""
from pathlib import Path
import json
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,gaussian_filter
import numpy as np,pandas as pd
def mad(x):return 1.4826*np.nanmedian(abs(x-np.nanmedian(x)))
def measure(r):
 fn=Path('warps',r.shortname+'.npz')
 if not fn.exists():return 'unavailable'
 z=np.load(fn);a=z['stamp'].astype(float);m=json.loads(str(z['row']))
 w=WCS(fits.Header.fromstring(str(z['hdr'])));w.wcs.crpix-=[m['i0'],m['j0']]
 x,y=w.all_world2pix([[r.ra_both,r.dec_both]],0)[0]
 if min(x,y,a.shape[1]-x,a.shape[0]-y)<25:return 'edge'
 b=gaussian_filter(a,2,truncate=3.5)
 grid=np.array([(u,v) for u in range(-10,11) for v in range(-10,11) if np.hypot(u,v)>1.7]) # east / north
 ra=np.r_[r.ra_both,r.ra_w,r.ra_both+grid[:,0]*2.25/3600/np.cos(np.deg2rad(r.dec_both))]
 de=np.r_[r.dec_both,r.dec_w,r.dec_both+grid[:,1]*2.25/3600]
 xx,yy=w.all_world2pix(ra,de,0)
 t=map_coordinates(b,[yy,xx],order=1,cval=np.nan)
 def zscore(t):return (t-np.nanmedian(t[2:]))/mad(t[2:])
 if not np.isfinite(t[0]):return 'masked'
 if np.isfinite(t[2:]).sum()<100 or mad(t[2:])<=0:return 'few controls'
 score=zscore(t)
 off=np.arange(-8,9);v,u=np.meshgrid(off,off);rad=np.hypot(u,v)
 s=map_coordinates(a,[yy[:,None,None]+v,xx[:,None,None]+u],order=1,cval=np.nan)
 ap=np.mean(s[:,rad<=3],1)-np.median(s[:,(rad>=5)&(rad<=8)],1)
 ygrid,xgrid=np.mgrid[-20:21,-20:21]
 xh,yh=w.all_world2pix(r.ra_both-xgrid*.25/3600/np.cos(np.deg2rad(r.dec_both)),r.dec_both-ygrid*.25/3600,0)
 tile=map_coordinates(b,[yh,xh],order=1,cval=np.nan)
 return (score,zscore(ap)[0],(tile-np.nanmedian(t[2:]))/mad(t[2:]))
def run(d):
 S=[];T=[];M=[]
 for r in d.itertuples():
  out=measure(r)
  if isinstance(out,str):M.append([r.shortname,out,np.nan,np.nan,np.nan]);continue
  score,ap,tile=out
  M.append([r.shortname,'usable',score[0],score[1],ap]);S.append([r.shortname,*score[2:]]);T.append([r.shortname,*tile.ravel()])
 q=pd.DataFrame(M,columns=['shortname','status','on','w84','aperture'])
 return d.merge(q,on='shortname'),pd.DataFrame(S,columns=['file']+['c%d'%i for i in range(432)]),pd.DataFrame(T,columns=['file']+['p%d'%i for i in range(41**2)])
if __name__=='__main__':
 d=pd.read_csv('pan.csv',float_precision='round_trip');a,b,c=run(d)
 print(a.status.value_counts())
 print(a[a.status=='usable'][['mid','on','w84','aperture']].round(2).to_string(index=False))
