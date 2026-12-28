from pathlib import Path
from astropy.io import fits
from astropy.wcs import WCS
import numpy as np,pandas as pd
from scipy.ndimage import map_coordinates,gaussian_filter,maximum_filter
x,y=np.mgrid[-10:11,-10:11]*4.5
ok=np.hypot(x,y)>6.
grid=np.r_[[[0.,0.]],np.stack([x[ok],y[ok]],1)]
def read(r):
 p=Path('ztf')/('D'+str(r.filefracday)+'.fits')
 if not p.exists():return
 with fits.open(p) as h:
  z=next(m for m in h if m.data is not None);w=WCS(z.header)
  d=z.data.astype(float);s=float(z.header.get('SEEING',r.seeing))/2.355
  if d.ndim!=2 or not .4<s<1.5:return
  bad=~np.isfinite(d)|(abs(d)>1.e5)
  if bad.mean()>.1:return
  a=gaussian_filter(np.where(bad,0,d),s)
  a[maximum_filter(bad,size=9)]=np.nan
  X,Y=w.all_world2pix([r.pta,r.ptd]+grid/[np.cos(np.deg2rad(r.ptd))*3600,3600],0).T
  val=map_coordinates(a,[Y,X],order=1,cval=np.nan)
  if not np.isfinite(val[0]) or np.isfinite(val).mean()<.8:return
  med=np.nanmedian(val[1:]);sig=np.nanmedian(abs(val[1:]-med))*1.482602
  if not (np.isfinite(sig) and sig>0):return
  return (val-med)/sig
q=pd.read_csv('ztf_plan.csv')
scores=[];rows=[]
for r in q.itertuples():
 v=read(r)
 if v is not None:scores.append(v);rows.append(r.filefracday)
q=q[q.filefracday.isin(rows)].copy()
a=np.stack(scores)
q['s']=a[:,0];q.to_csv('points.csv',index=False)
np.savetxt('controls.csv',a,delimiter=',',fmt='%.8g')
years=q.date.str[:4].to_numpy().astype(int)
for tag,m in [('all',years>0),('2020',years==2020),('other',years!=2020),('2025+',years>=2025)]+[(str(y),years==y) for y in np.unique(years) if y!=2020]:
 if not m.sum():continue
 t=a[m];c=np.isfinite(t).sum(0)
 h=np.nansum(np.clip(t,-3.5,3.5),0)/np.sqrt(np.maximum(c,1))
 v=h[1:][c[1:]>=.8*len(t)]
 print(tag,len(t),'positive',(t[:,0]>0).sum(),'score',round(h[0],3),'controls',len(v),'max',round(abs(v).max(),3),'higher',sum(abs(v)>=abs(h[0])))
