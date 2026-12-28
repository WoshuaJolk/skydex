from getptf import *
from scipy.ndimage import gaussian_filter,map_coordinates
import warnings,io
warnings.filterwarnings('ignore')
shifts=np.array([(i,j) for i in range(-10,11) for j in range(-10,11) if np.hypot(i,j)>1.75])*4.
x,y=np.meshgrid(np.arange(-32,33)*-.25,np.arange(-32,33)*-.25)
offsets=np.concatenate([np.zeros((1,2)),shifts,np.stack([x.ravel(),y.ravel()],axis=-1)])
def extract():
 rows=[];maps=[];cols=[]
 for r in a.itertuples():
  f=Path('ptf',str(r.expid)+'.fits')
  if not f.exists():continue
  v,h=fits.getdata(f,header=True)
  assert abs(h['OBSMJD']-r.obsmjd)<.0001
  w=WCS(h)
  z=gaussian_filter(v.astype(float),1,truncate=3.5)
  u,m=w.all_world2pix(r.pra+offsets[:,0]/3600/np.cos(np.radians(r.pde)),r.pde+offsets[:,1]/3600,0)
  t=map_coordinates(z,[m,u],order=1,cval=np.nan)
  q=t[1:433];med=np.nanmedian(q);scale=1.4826*np.nanmedian(abs(q-med))
  if not (np.isfinite(t[0]) and np.isfinite(q).sum()>=250 and scale>0):continue
  T=(t-med)/scale
  rows.append([r.expid,r.date,r.mjd,r.filter,r.seeing,r.infobits,T[0],np.isfinite(q).sum(),hashlib.sha256(f.read_bytes()).hexdigest()])
  maps.append(T[433:].reshape(65,65));cols.append(T[:433])
 d=pd.DataFrame(rows,columns='exposure date mjd band seeing flags score controls hash'.split())
 d.to_csv('ptf_scores.csv',index=False);np.savez_compressed('ptf_values.npz',maps=maps,scores=cols)
def calc():
 d=pd.read_csv('ptf_scores.csv');print('measurements',len(d),'nights',d.date.nunique());data=np.load('ptf_values.npz') if Path('ptf_values.npz').exists() else dict(scores=np.loadtxt('ptf_grid.csv',delimiter=','))
 out=[]
 sets=[('all',np.ones(len(d),bool)),('no flags',d['flags']==0)]
 for q in sorted(d.date.str[:4].unique()):
  sets.extend([(q,d.date.str.startswith(q)),('omit '+q,~d.date.str.startswith(q))])
 for b in sorted(d.band.unique()):sets.append((b,d.band==b))
 for tag,i in sets:
  if not np.any(i):continue
  def mean(k):
   v=data[k][i].reshape(sum(i),-1)
   t=pd.DataFrame(v,index=d.date[i]).clip(-4,4).groupby(level=0).mean()
   return t.mean().where(t.count()>=.90*len(t)).to_numpy()
  t=mean('scores')
  if 'maps' not in data:
   saved=pd.read_csv('ptf_summary.csv').set_index('test').loc[tag]
   assert sum(t[1:]>=t[0])==saved.as_high and abs(t[0]-saved['mean'])<.00001
   print('PTF',tag,sum(i),t[0],sum(t[1:]>=t[0]))
   continue
  u=mean('maps').reshape(65,65)
  j,l=np.unravel_index(np.nanargmax(u),u.shape)
  out.append([tag,sum(i),d[i].date.nunique(),sum(d[i].groupby('date').score.apply(lambda x:x.clip(-4,4).mean())>0),t[0],np.isfinite(t[1:]).sum(),sum(t[1:]>=t[0]),np.nanmax(t[1:]),x[j,l],y[j,l]])
 if not out:return
 e=pd.DataFrame(out,columns='test frames nights positive mean controls as_high strongest east north'.split());e.to_csv('ptf_summary.csv',index=False)
 print(e.round(3).to_string(index=False));print(d.nlargest(3,'score').iloc[:,:8].round(3).to_string(index=False))
if __name__=='__main__':
 if 'extract' in sys.argv:extract()
 calc()
