from forecast import *
import requests
from pathlib import Path
def tap(n,query):
 r=requests.get('https://irsa.ipac.caltech.edu/TAP/sync',params={'REQUEST':'doQuery','FORMAT':'csv','LANG':'ADQL','QUERY':query},timeout=90)
 Path(n+'.csv').write_bytes(r.content)
 print(r.status_code,len(r.content),r.text[:900],flush=True)

if not Path('ptf_all.csv').exists():
 tap('ptf_all','SELECT expid,obsmjd,exptime,filter,ptfpid,ccdid,vbest,pfilename,infobits,seeing,cra,cdec,ra1,dec1,ra2,dec2,ra3,dec3,ra4,dec4 FROM ptf.ptf_procimg WHERE (ra >= 352.0 or ra <= 3.0) and dec between 2.0 and 11.0')
z=pd.read_csv('ptf_all.csv')
z['mjd']=pd.to_numeric(z.obsmjd)+pd.to_numeric(z.exptime)/172800
z=z[z.mjd.between(54600,58100)].copy()
a,inv=np.unique(z.mjd.to_numpy(),return_inverse=True)
ra,de=ang(predict(s,a,'I41'))
z['pra']=ra[inv];z['pde']=de[inv]
def inside(q):
 p=np.stack([np.c_[((q['ra%d'%i]-q.pra+180)%360-180)*np.cos(np.radians(q.pde)),q['dec%d'%i]-q.pde] for i in [1,2,3,4]],axis=1)
 b=np.roll(p,-1,axis=1)-p
 s=(p[:,:,0]*b[:,:,1]-p[:,:,1]*b[:,:,0])/np.linalg.norm(b,axis=-1)*3600
 return np.maximum(s.min(axis=1),-s.max(axis=1))
z['margin']=inside(z);print(len(z),len(a));z=z[(z.margin>50)&(pd.to_numeric(z.exptime)>=30)].sort_values('mjd')
z['date']=Time(z.mjd.to_numpy(),format='mjd').iso.astype(str);z['date']=z.date.str[:10]
print(z.groupby([z.date.str[:4],'filter']).agg({'expid':'size','date':'nunique','seeing':'median'}))
if len(z)>200:z=z.sort_values('seeing').drop_duplicates('date').sort_values('mjd')
z.to_csv('ptf_target.csv',index=False)
