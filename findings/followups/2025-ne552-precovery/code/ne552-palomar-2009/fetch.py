from orbit import *
from downps import work,requests,ThreadPoolExecutor
urls={'ps1':'https://ps1images.stsci.edu/cgi-bin/ps1filenames.py'}
from forecast import s
def ask(job):
 name,j,df=job
 out=Path('raw',name+str(j)+'.txt')
 if out.exists():return
 pairs=''.join(f'{v.ra:.7f} {v.de:+.7f}\n' for v in df.itertuples())
 try:
  r=requests.post(urls['ps1'],files={'file':('targets.dat',pairs)},data=dict(type='warp',format='txt'),timeout=65)
  print(name,j,r.status_code,len(r.content),r.content[:65],flush=True)
  if r.ok:out.write_bytes(r.content)
 except Exception as e:print(e)
t=np.arange(55100.,57388.,4.0)
ra,de=ang(predict(s,t,'F51'))
c=(eph[0,3].compute(2400000.5+t)).T
mask=np.einsum('ij,ij->i',axes(ra,de)[0],unit(-c))<.45
df=pd.DataFrame(dict(mjd=t[mask],ra=ra[mask],de=de[mask]))
with ThreadPoolExecutor(2) as p:list(p.map(ask,[('nsc',j,df.iloc[j:j+25]) for j in range(0,len(df),25)]))
d=pd.concat([pd.read_csv(f,sep=' ') for f in Path('raw').glob('nsc*.txt')]).copy()
d=d[d.mjd<57388].drop_duplicates(['filename','ra','dec'])
t,inv=np.unique(d.mjd.values,return_inverse=True);a,b=ang(predict(s,t,'F51'))
d['pta']=a[inv];d['ptd']=b[inv];d['sep']=norm(axes(d.pta,d.ptd)[0]-axes(d.ra,d.dec)[0])*sec
d=d.sort_values('sep').drop_duplicates('mjd')
d=d[d.sep<550].sort_values('mjd')
d.to_csv('ps1warps.csv',index=False);print(len(d),d['filter'].value_counts(),flush=True)
