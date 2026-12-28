"""Temporal and aperture checks on the track extracted by ztest.py and controls.py."""
from analysis import *
from pathlib import Path
from scipy.ndimage import gaussian_filter, map_coordinates
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.signal import fftconvolve
import warnings
warnings.filterwarnings('ignore')
d=pd.read_csv('points.csv')
stamps=np.load('stamps.npz')
tiles=stamps['images'];s=stamps['scores']
grid=np.loadtxt('controls.csv',delimiter=',')
t0=d.mjd.to_numpy();t,ob=sky(t0,['I41']*len(d))[:2]
xyref=d[['pta','ptd']].to_numpy()
axis=np.stack([np.cos(np.radians(xyref[:,1])),np.ones(len(d))],axis=1)*3600
projects={}
for name in ['nsc','decam']:
 x,T,C=load(name);m=Motion(T,t,ob,step=3.)
 xy=np.stack(ang(m.path(x)),1);off=(xy-xyref)*axis
 projects[name]=off
 U=np.linalg.cholesky(C).T
 v=np.stack([.5*(m.path(x+u)-m.path(x-u)) for u in U],axis=1)*sec
 b,e,n=axes(*xy.T);h=v@np.stack([e,n],axis=-1)
 d[name+'_major']=np.sqrt(np.linalg.eigvalsh(h.transpose(0,2,1)@h)[:,1])
d['shift']=norm(projects['nsc'])
old=[]
for r in d.itertuples():
 with fits.open('ztf/D'+str(r.filefracday)+'.fits') as h:
  z=next(j for j in h if j.data is not None);w=WCS(z.header)
  v=z.data.astype(float)
  med=np.nanmedian(v);rms=1.4826*np.nanmedian(abs(v-med))
  im=gaussian_filter(np.where(np.isfinite(v),np.clip((v-med)/rms,-6,6),0),z.header['SEEING']/2.355)
  scale=1.4826*np.nanmedian(abs(im-np.nanmedian(im)))
  a=w.all_world2pix([xyref[r.Index]+projects['nsc'][r.Index]/axis[r.Index]],0)
  old.append(map_coordinates(im,a.T[::-1],order=1,cval=np.nan)[0]/scale)
d['nsc_score']=old
d.to_csv('projections.csv',index=False)
yy,xx=np.mgrid[-32:33,-32:33]*.4
def solve(img):
 cen=xx**2+yy**2<16
 def fun(p):return (img-p[0]*np.exp(-.5*((xx+p[1])**2+(yy-p[2])**2)/p[3]**2)-p[4])[cen]
 p=least_squares(fun,[.45,0,0,1.,0],bounds=([0,-1.5,-1.5,.55,-1],[4,1.5,1.5,2,1])).x
 return p
def stat(z):
 a=np.isfinite(z).sum(0)
 return np.nansum(np.clip(z,-3.5,3.5),0)/np.sqrt(np.maximum(1,a))
rng=np.random.default_rng(458)
rows=[]
y=d.date.str[:4].astype(int).to_numpy()
pilot=np.isin(d.filefracday,pd.read_csv('first.csv').filefracday)
for k,mask in [('all',y>0),('first',pilot),('replicate',(y<2025)&~pilot),('late',y>=2025)]+[(str(z),y==z) for z in np.unique(y)]:
 z=grid[mask];m=len(z)
 if m==0:continue
 h=stat(z)
 good=np.isfinite(z[:,1:]).mean(0)>=.8;v=h[1:][good]
 images=tiles[mask]
 p=solve(images.mean(0))
 w=stat(s[mask])
 bg=images[:,22:43,22:43]
 vals=[]
 for j in range(150 if k not in ['all','late'] else 400):
  vals.append(solve(images[rng.integers(m,size=m)].mean(0)))
 sig=np.array(vals).std(0)
 data=d[mask]
 row=dict(group=k,n=m,start=data.date.min(),end=data.date.max(),positive=int((z[:,0]>0).sum()),over3=int((z[:,0]>3).sum()),score=h[0],controls=len(v),max_abs=max(abs(v)),beats=int((abs(v)>=abs(h[0])).sum()),e=p[1],n_offset=p[2],sep=np.hypot(*p[1:3]),sigma_e=sig[1],sigma_n=sig[2],fwhm=p[3]*2.355,seeing=np.median(data.seeing),clipped_pixel_score=w[0],earlier_5h46m=w[5],later_5h46m=w[6],max_shifted=max(abs(w[1:])),old_fit=stat(data.nsc_score.to_numpy()),nsc_sep=np.median(data['shift']),new_major=np.median(data.decam_major))
 rows.append(row);print(k,m,'positive',row['positive'],'score',np.round([h[0],max(abs(v)),row['sep'],w[0],row['old_fit']],3),flush=True)
pd.DataFrame(rows).to_csv('summary.csv',index=False)
