from analysis import *
from scipy.ndimage import gaussian_filter
import sep
from types import SimpleNamespace
q=pd.read_csv('potential.csv').query('mjd>60600').sort_values('mjd')
ga=pd.concat([pd.read_csv(p) for p in Path().glob('gaia?.csv')]).drop_duplicates('source_id').dropna(subset=['pmra','pmdec'])
q=project(*load('nsc'),q.copy())
m=sky(q.mjd.to_numpy(),['W84']*len(q))[1]
out=[]
for r,ob in zip(q.itertuples(),m):
 with fits.open(path(r)) as h:
  w=WCS(h[1].header);scale=np.array([np.cos(np.deg2rad(r.pde)),1])*3600
  x,y=w.all_world2pix([[r.pra,r.pde]],0)[0]
  v=h[1].data.astype('f4');v[~np.isfinite(v)]=0
  bg=sep.Background(v);bg.subfrom(v)
  t=SimpleNamespace(key=r.key,hdu=r.hdu,ra=r.pra,dec=r.pde,x=x,y=y,mjd=r.mjd,ox=ob[0],oy=ob[1],oz=ob[2])
  tt=tie(t,ga)
  print(r.key, 'Gaia',tt[2],np.round(tt[3:],3))
  origin=np.array([r.pra,r.pde])+tt[3:5]/scale
  # The two November and December peaks motivate a common offset for the remaining two checks.
  xy=w.all_world2pix([origin+np.array([1.46,1.0])/scale],0)[0]
  yy,xx=np.mgrid[-8:9,-8:9]
  X,Y=np.rint(xy).astype(int)
  a=v[yy+Y,xx+X]
  stars=sep.extract(v,12.,err=bg.globalrms,minarea=6)
  mask=(stars['flag']==0)&(stars['peak']<15000)&(stars['b']>.75*stars['a'])&(stars['a']<6)&(stars['peak']>22*bg.globalrms)
  width=np.median((stars['a']*stars['b'])[mask]**.5)
  def model(x,y):
   u=np.exp(-((xx-x)**2+(yy-y)**2)*.5/width**2)
   return (u-u.mean())/np.linalg.norm(u-u.mean())
  def fun(p):return (p[2]*model(*p[:2])+p[3]-a).ravel()/bg.globalrms
  ps=xy-[X,Y]
  forced=np.sum(a*model(*ps))/bg.globalrms
  z=least_squares(fun,[*ps,forced*bg.globalrms,np.median(a)],bounds=([ps[0]-2,ps[1]-2,0.,-np.inf],[ps[0]+2,ps[1]+2,np.inf,np.inf])) if forced>0 else None
  if not z:print('negative');continue
  x1,y1,s,j=z.x
  ra,de=w.all_pix2world([[X+x1,Y+y1]],0)[0]-tt[3:5]/scale
  val=s/bg.globalrms;off=([ra,de]-np.array([r.pra,r.pde]))*scale
  field=gaussian_filter(v,width)[max(0,Y-100):Y+100,X-100:X+100];scat=np.nanmedian(abs(field-np.nanmedian(field)))*1.4826
  emp=gaussian_filter(v,width)[Y,X]/scat
  print('PSF width',width,'score',np.round([forced,val,emp],2),'offset',np.round(off,3),'limit',np.max(abs(z.x[:2]-ps)))
  out.append(dict(mjd=r.mjd,key=r.key,date=r.date,ra=ra,dec=de,sigma=np.hypot(.095,.75/max(val,1.)),gaia=tt[2],forced=forced,snr=val,emp=emp,limit=np.max(abs(z.x[:2]-ps)),east=off[0],north=off[1]))
d=pd.DataFrame(out);d.to_csv('decam24.csv',index=False)
prior=pd.read_csv('nsc.csv')
keep=d[(d.snr>5)&(d.limit<1.98)&(d.gaia>=10)]
print('keep',len(keep))
if len(keep)<2:raise RuntimeError
cat=pd.concat([prior,keep],ignore_index=True)
x,T,C=fit(cat,*load('nsc')[:2],'decam')
for j in keep.index:
 chk=d.loc[[j]];b=cat[cat.key!=d.loc[j].key];fit0=fit(b,x,T)
 a=project(*fit0,chk).iloc[0];print('held out',a.date,round(a.sep*3600,3),round(a.major,3))
