from analysis import *
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.optimize import least_squares
from astropy.io import fits
from astropy.wcs import WCS
import warnings
warnings.filterwarnings('ignore')
q=pd.read_csv('points.csv')
x,T,C=load('decam')
delays=np.array([0.,-.06,.06,-.12,.12,-.24,.24,-.45,.45])
t=(q.mjd.values[:,None]+delays[None,:]).ravel()
m=Motion(T,*sky(t,['I41']*len(t))[:2],step=3)
ra,de=ang(m.path(x))
alt=np.stack([ra,de],-1).reshape(len(q),len(delays),2)
yy,xx=np.mgrid[-32:33,-32:33]*.4
out=[];images=[]
for j,r in enumerate(q.itertuples()):
 with fits.open('ztf/D'+str(r.filefracday)+'.fits') as h:
  z=next(hh for hh in h if hh.data is not None)
  a=z.data.astype(float);w=WCS(z.header);s=z.header['SEEING']/2.355
  med=np.nanmedian(a);rms=1.4826*np.nanmedian(abs(a-med))
  ref=np.array([r.pta,r.ptd]);sc=np.array([np.cos(np.radians(r.ptd)),1])*3600
  v=np.where(np.isfinite(a),np.clip((a-med)/rms,-6,6),0)
  P=w.all_world2pix(ref+np.stack([-xx,yy],2).reshape(-1,2)/sc,0)
  images.append(map_coordinates(v,P.T[::-1],order=3,cval=np.nan).reshape(xx.shape))
  sm=gaussian_filter(v,s);scale=np.median(abs(sm-np.median(sm)))*1.4826
  u=w.all_world2pix(alt[j],0)
  scores=map_coordinates(sm,u.T[::-1],order=1,cval=np.nan)/scale
  out.append(scores)
a=np.stack(images);t=np.stack(out)
np.savez_compressed('stamps.npz',images=a,delays=delays,scores=t)
pd.DataFrame(t,columns=delays).to_csv('time-controls.csv',index=False)
print('delays',delays,'counts',np.isfinite(t).sum(0),'scores',(np.nansum(np.clip(t,-3.5,3.5),0)/np.sqrt(np.isfinite(t).sum(0))).round(2))
def solve(z):
 img=np.mean(z,0)
 cen=(xx**2+yy**2)<16
 def fun(p):return (img-p[0]*np.exp(-.5*((xx+p[1])**2+(yy-p[2])**2)/p[3]**2)-p[4])[cen]
 p=least_squares(fun,[.45,0,0,1.,0],bounds=([0,-1.5,-1.5,.55,-1],[4,1.5,1.5,2,1])).x
 return p
v=solve(a)
rng=np.random.default_rng(5057)
p=np.array([solve(a[rng.integers(0,len(a),len(a))]) for i in range(500)])
print('fit',v,'bootstrap',p.std(0),'offset arcsec',np.hypot(*v[1:3]),'FWHM',v[3]*2.355,'median seeing',q.seeing.median())
for choose in [q.date.str.startswith('2020'),~q.date.str.startswith('2020')]:print('split',solve(a[choose]))
np.savetxt('bootstrap.csv',p,delimiter=',',fmt='%.6g')
