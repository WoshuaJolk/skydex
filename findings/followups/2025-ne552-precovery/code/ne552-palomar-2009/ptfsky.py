import warnings
warnings.filterwarnings("ignore")
from ptfmeasure import *
from astropy.wcs import WCS
from scipy.ndimage import maximum_filter
pdir=Path('ptflegacy');pdir.mkdir(exist_ok=True)
def legacy(r):
 url=f'https://www.legacysurvey.org/viewer/fits-cutout?ra={r.pra:.7f}&dec={r.pde:.7f}&layer=ls-dr10&pixscale=0.262&size=401&bands=grz'
 f=pdir/(str(r.expid)+'.fits')
 try:
  if not f.exists():
   z=requests.get(url,timeout=55);z.raise_for_status()
   if z.content[:6]!=b'SIMPLE':raise ValueError(z.content[:64])
   f.write_bytes(z.content)
  v,h=fits.getdata(f,header=True);w=WCS(h).celestial
  dx,dy=offsets[:433].T
  x,y=w.all_world2pix(r.pra+dx/3600/np.cos(np.radians(r.pde)),r.pde+dy/3600,0)
  arr=[]
  for t in v:
   im=gaussian_filter(t.astype(float),4.0)
   u=map_coordinates(im,[y,x],order=1,cval=np.nan)
   med=np.nanmedian(u[1:]);scale=1.4826*np.nanmedian(abs(u[1:]-med))
   if scale>0:arr.append(abs((u-med)/scale))
  if len(arr)<2:raise ValueError('coverage')
  return [r.expid,url,hashlib.sha256(f.read_bytes()).hexdigest(),*np.max(arr,axis=0)]
 except Exception as e:
  print(r.expid,str(e)[:80],flush=True);return [r.expid,url,'',*np.full(433,np.nan)]
def check():
 q=pd.read_csv('ptf_scores.csv');z=pd.read_csv('ptf_fg.csv').set_index('expid').loc[q.exposure].iloc[:,2:].to_numpy()
 v=np.load('ptf_values.npz')['scores'] if Path('ptf_values.npz').exists() else np.loadtxt('ptf_grid.csv',delimiter=',');res=[]
 for k,ok in [('drop July 22',np.broadcast_to((q.date!='2009-07-22').to_numpy()[:,None],v.shape)),('LS3',z<=3),('LS2',z<=2),('LS4',z<=4)]:
  for label,i in [('all',q.mjd>0),('2009',q.date.str.startswith('2009'))]:
   s=pd.DataFrame(np.where(ok,np.clip(v,-4,4),np.nan),index=q.date)[i.to_numpy()].groupby(level=0).mean()
   t=s.mean().where(s.count()>=.9*s[0].count())
   res.append([k,label,sum(ok[i,0]),s[0].count(),sum(s[0]>0),t[0],t.iloc[1:].count(),sum(t.iloc[1:]>=t[0]),t.iloc[1:].max()])
 print(q.assign(fg=z[:,0])[['date','score','fg']].head(6))
 f=pd.DataFrame(res,columns='mask sample images nights positive mean controls as_high max_control'.split())
 print(f.round(3).to_string(index=False));f.to_csv('ptf_fgtests.csv',index=False)
if __name__=='__main__':
 if 'fetch' in sys.argv:
  with cf.ThreadPoolExecutor(1) as pool:rows=list(pool.map(legacy,a.itertuples()))
  pd.DataFrame(rows,columns=['expid','url','hash']+['v%d'%i for i in range(433)]).to_csv('ptf_fg.csv',index=False,float_format='%.7g')
 check()
