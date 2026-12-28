from analysis import *
import sep
p=pd.read_csv('potential.csv')
q=p[p.date.str.startswith('2024')].sort_values('mjd').copy()
s=project(*load('nsc'),q.copy())
d=[]
for r in s.itertuples():
 with fits.open(path(r)) as h:
  w=WCS(h[1].header)
  x,y=w.all_world2pix([[r.pra,r.pde]],0)[0]
  v=h[1].data.astype('f4');v[~np.isfinite(v)]=0
  bg=sep.Background(v);bg.subfrom(v)
  z=sep.extract(v,2.8,err=bg.globalrms,minarea=6)
  sel=(np.hypot(z['x']-x,z['y']-y)<70)
  z=z[sel]
  ra,de=w.all_pix2world(z['x'],z['y'],0)
  off=np.c_[(ra-r.pra)*3600*np.cos(np.deg2rad(de)),(de-r.pde)*3600]
  c=np.array([[r.var_e,r.covar],[r.covar,r.var_n]])+np.eye(2)*.12**2
  for a,o,aa,dd in zip(z,off,ra,de):
   d.append(dict(key=r.key,mjd=r.mjd,date=r.date,hdu=r.hdu,x=a['x'],y=a['y'],snr=a['peak']/bg.globalrms,ra=aa,dec=dd,e=o[0],n=o[1],md=np.sqrt(o@np.linalg.inv(c)@o),mag=h[0].header.get('MAGZERO',0)-2.5*np.log10(max(a['flux'],1)),a=a['a'],b=a['b']))
a=pd.DataFrame(d).sort_values('md')
print(a[['key','snr','e','n','md','mag','a','b']].head(12).round(3).to_string(index=False))
a.to_csv('peaks24.csv',index=False)
