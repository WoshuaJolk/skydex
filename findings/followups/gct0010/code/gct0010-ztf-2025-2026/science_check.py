"""Post hoc matched filter check on original ZTF science frames."""
from pathlib import Path
import pandas as pd,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates
import warnings
warnings.filterwarnings('ignore')
x,y=np.mgrid[-10:11,-10:11]*4.5
keep=np.hypot(x,y)>6.
grid=np.r_[[[0.,0.]],np.stack([x[keep],y[keep]],1)]
a=pd.read_csv('points.csv')
a=a[a.date.str[:4]>='2025']
rows=[];scores=[];stamps=[]
for r in a.itertuples():
 p=Path('ztf')/('S'+str(r.filefracday)+'.fits')
 if not p.exists():continue
 with fits.open(p) as f:
  z=next(h for h in f if h.data is not None)
  w=WCS(z.header)
  v=z.data.astype(float)
  med=np.nanmedian(v);mad=np.nanmedian(abs(v-med))*1.4826
  sigma=r.seeing/2.355
  im=np.clip((v-med)/mad,-5,5)
  im=gaussian_filter(im,sigma)-gaussian_filter(im,3*sigma)
  loc=np.array([r.pta,r.ptd]);fac=np.array([np.cos(np.deg2rad(r.ptd)),1])*3600
  co=w.all_world2pix(loc+grid/fac,0)
  val=map_coordinates(im,co.T[::-1],order=1,cval=np.nan)
  if not np.isfinite(val[0]) or np.isfinite(val).mean()<.8:continue
  center=np.nanmedian(val[1:]);scale=np.nanmedian(abs(val[1:]-center))*1.4826
  if not scale>0:continue
  g=(val-center)/scale
  y,x=np.mgrid[-32:33,-32:33]*.4
  img=w.all_world2pix(loc+np.stack([-x,y],axis=2).reshape(-1,2)/fac,0)
  cut=map_coordinates((im-center)/scale,img.T[::-1],order=1,cval=np.nan).reshape(x.shape)
  stamps.append(cut)
  scores.append(g);rows.append(dict(date=r.date,md=r.mjd,score=g[0],base=r.s,sky=med,mad=mad))
d=pd.DataFrame(rows)
d.to_csv('science-dates.csv',index=False)
z=np.stack(scores)
np.savetxt('science-grid.csv',z,delimiter=',',fmt='%.8g')
years=d.date.str[:4].to_numpy()
out=[]
for label,m in [('all',years>='2025'),('2025',years=='2025'),('2026',years=='2026')]:
 if not m.sum():continue
 good=z[m];n=np.isfinite(good).sum(0);h=np.nansum(np.clip(good,-3.5,3.5),0)/np.sqrt(np.maximum(n,1))
 v=h[1:][n[1:]>=.8*len(good)]
 print(label,len(good),'positive',sum(good[:,0]>0),'score',h[0],'max',abs(v).max(),'beats',sum(abs(v)>=abs(h[0])))
 out.append(dict(group=label,n=len(good),positive=sum(good[:,0]>0),score=h[0],max_abs=abs(v).max(),beats=sum(abs(v)>=abs(h[0])),nctrl=len(v)))
pd.DataFrame(out).to_csv('science-summary.csv',index=False)
np.savez_compressed('science-stacks.npz',tiles=stamps,year=years.astype(int))
