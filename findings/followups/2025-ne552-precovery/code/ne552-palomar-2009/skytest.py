from pan import *
import json
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter,map_coordinates,maximum_filter
grid=np.array([(u,v) for u in range(-10,11) for v in range(-10,11) if np.hypot(u,v)>1.7])
east,north=np.vstack([[0,0],grid*2.25]).T
def std(z):return (z-np.nanmedian(z[1:]))/(1.4826*np.nanmedian(abs(z[1:]-np.nanmedian(z[1:]))))
def mask(r):
 f=Path('legacy',r.date+'.fits')
 if not f.exists():return np.full((3,433),np.nan),np.full((3,433),np.nan)
 with fits.open(f) as h:
  im=h[0].data;w=WCS(h[0].header).celestial
  x,y=w.all_world2pix(r.ra_both+east/3600/np.cos(np.radians(r.dec_both)),r.dec_both+north/3600,0)
  x0=[];x1=[]
  for b in im:
   if not np.nanstd(b)>0:continue
   q=gaussian_filter(b.astype(float),1.8,truncate=4)
   vals=map_coordinates(q,[y,x],order=1,cval=np.nan)
   if np.nanmedian(abs(vals-np.nanmedian(vals)))==0:continue
   x0.append(std(vals))
   sm=maximum_filter(abs(q-np.nanmedian(vals[1:])),size=7)
   x1.append(map_coordinates(sm,[y,x],order=1,cval=np.nan)/(1.4826*np.nanmedian(abs(vals[1:]-np.nanmedian(vals[1:])))))
  if len(x0)<2:return np.full((3,433),np.nan),np.full((3,433),np.nan)
  return np.array(x0),np.array(x1)
def extract():
 vals=[mask(r)for r in d.itertuples()]
 basic=np.stack([np.max(abs(m),axis=0)for m,n in vals]);wide=np.stack([np.max(n,axis=0)for m,n in vals])
 np.savez_compressed('veto.npz',basic=basic,wide=wide)
def check():
 masks=(np.load('veto.npz') if Path('veto.npz').exists() else {k:np.loadtxt(k+'.csv',delimiter=',') for k in ['basic', 'wide']});a=spat.clip(-4,4)
 rows=[]
 for tag,cut in [('basic',3),('wide',3),('basic',2),('wide',2),('basic',4),('all',1)]:
  mask=(masks[tag]<=cut) if tag in masks else np.ones_like(a,dtype=bool)
  y=a.where(mask).groupby(level=0).mean()
  v=y.center.dropna()
  for mode,limit in [('common',max(1,int(np.ceil(.90*len(v))))),('same count',len(v))]:
   b=y.mean().where(y.count()>=limit)
   rows.append([tag,cut,mode,int(mask[:,0].sum()),len(v),sum(v>0),v.mean(),b.iloc[1:].count(),sum(b.iloc[1:]>=v.mean()),b.iloc[1:].max()])
  sky=im.where(np.broadcast_to(mask[:,0,None],im.shape)).clip(-4,4).groupby(level=0).mean()
  sky=sky.mean().where(sky.count()>=.9*len(v)).to_numpy().reshape(41,41)
  if tag=='basic' and cut==3:
   j,i=np.unravel_index(np.nanargmax(sky),sky.shape)
   print('after masking peak E/N',(20-i)*.25,(20-j)*.25)
 out=pd.DataFrame(rows,columns='mask threshold mode images nights positive mean controls as_high strongest_control'.split())
 print(out.round(3).to_string(index=False));out.to_csv('masked.csv',index=False)
 z=d[['date','mid','filter','on','aperture']].copy();z['legacy_max']=masks['basic'][:,0];z['legacy_wide']=masks['wide'][:,0]
 z.to_csv('foreground.csv',index=False);print(z.groupby('date').mean(numeric_only=True).round(2).to_string())
if __name__=='__main__':extract();check()
