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
a=pd.read_csv("ps1warps.csv")
a=a[a["filter"].isin(list("griz"))].copy()
df=a.rename(columns={'ra':'oldra','dec':'olddec','pta':'ra','ptd':'de'})
with ThreadPoolExecutor(2) as p:list(p.map(ask,[('ref',j,df.iloc[j:j+20]) for j in range(0,len(df),20)]))
d=pd.concat([pd.read_csv(f,sep=' ') for f in Path('raw').glob('ref*.txt')]).copy()
z=a[['mjd','pta','ptd']].merge(d,on="mjd")
z["sep"]=norm(axes(z.pta,z.ptd)[0]-axes(z.ra,z.dec)[0])*sec
z=z.sort_values('sep').drop_duplicates('mjd')
z=z[z.sep<3]
print('Exact warp lookup',len(z),sum(z.shortname.isin(a.shortname)),flush=True)
d=pd.concat([z,a]).drop_duplicates('mjd').sort_values('mjd')
d.to_csv('jobs.csv',index=False)
with ThreadPoolExecutor(2) as p:list(p.map(work,d.itertuples(index=False)))
