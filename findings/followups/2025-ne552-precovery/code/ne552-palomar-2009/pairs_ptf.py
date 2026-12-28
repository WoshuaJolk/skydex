"""Do near-contemporaneous images show light at a fixed position after the object moves away?"""
from ptfmeasure import *
from functools import lru_cache
from scipy.ndimage import gaussian_filter,map_coordinates
@lru_cache(None)
def getpic(k):
 f=Path('ptf',str(k)+'.fits')
 im,h=fits.getdata(f,header=True)
 return gaussian_filter(im.astype(float),1,truncate=3.5),WCS(h)
v=np.array([(0,0)]+[(i,j) for i in range(-16,17,4)for j in range(-16,17,4)if np.hypot(i,j)>7])
def run():
 q=pd.read_csv('ptf_scores.csv').set_index('exposure')
 rows=[];fields=[]
 for g in a.itertuples():
  ra=g.pra+v[:,0]/3600/np.cos(np.radians(g.pde))
  de=g.pde+v[:,1]/3600
  for f in a.itertuples():
   sep=np.hypot((g.pra-f.pra)*np.cos(np.radians(g.pde)),g.pde-f.pde)*3600
   if g.expid!=f.expid and (f.date==g.date or abs(f.mjd-g.mjd)>7 or not 10<=sep<=50):continue
   im,w=getpic(f.expid)
   x,y=w.all_world2pix(ra,de,0)
   t=map_coordinates(im,[y,x],order=1,cval=np.nan)
   xx,yy=w.all_world2pix(f.pra+shifts[:,0]/3600/np.cos(np.radians(f.pde)),f.pde+shifts[:,1]/3600,0)
   c=map_coordinates(im,[yy,xx],order=1,cval=np.nan)
   norm=(t-np.nanmedian(c))/(1.4826*np.nanmedian(abs(c-np.nanmedian(c))))
   if g.expid==f.expid:assert abs(norm[0]-q.loc[f.expid,'score'])<1e-6
   rows.append([g.expid,g.date,f.expid,f.date,sep,norm[0]]);fields.append(norm)
 p=pd.DataFrame(rows,columns='target date sampled image_date separation value'.split())
 p.to_csv('pairs_ptf.csv',index=False)
 np.savez_compressed('pairs_ptf.npz',values=fields)
def check():
 p=pd.read_csv('pairs_ptf.csv');Z=np.load('pairs_ptf.npz')['values'] if Path('pairs_ptf.npz').exists() else np.loadtxt('offgrid.csv',delimiter=',');v=np.clip(Z,-4,4)
 c=p.target.to_numpy()==p.sampled.to_numpy();d=p[c].copy().set_index('target')
 b=pd.DataFrame(v[c],index=p.target[c])
 off=pd.DataFrame(v[~c],index=pd.MultiIndex.from_arrays([p.target[~c],p.image_date[~c]])).groupby(level=[0,1]).mean().groupby(level=0).mean()
 d=d.loc[off.index];b=b.loc[off.index]
 x=b.groupby(d.date).mean();y=off.groupby(d.date).mean()
 print(pd.concat([x[0],y[0]],axis=1).round(2).to_string())
 rows=[]
 for tag,ix in [('all',x.index!=''),('2009',x.index.str.startswith('2009')),('exclude July 22',x.index!='2009-07-22'),('2009 excluding July 22',x.index.str.startswith('2009')&(x.index!='2009-07-22'))]:
  u=(x[ix]-y[ix]);m=u.mean().where(u.count()>=.9*len(u))
  rows.append([tag,len(u),sum(u[0]>0),x[ix][0].mean(),y[ix][0].mean(),m[0],m.iloc[1:].max(),sum(m.iloc[1:]>=m[0]),m.iloc[1:].count()])
 a1=pd.DataFrame(rows,columns='test nights positive here off difference max_control as_high controls'.split());print(a1.round(3).to_string(index=False));a1.to_csv('pairs_check.csv',index=False)
if __name__=='__main__':
 if 'extract' in sys.argv:run()
 check()
