from getptf import *
import json,time
july=a[a.date=='2009-07-22']
base=july.iloc[0]
def collect(r):
 p=Path(str(r.expid)+'.fits')
 if p.exists():return
 data=requests.get(roots[0]+r.pfilename,params=dict(center=f'{r.pra:.7f},{r.pde:.7f}',size='0.35deg'),timeout=50)
 data.raise_for_status()
 print(r.expid,len(data.content),r.pra,r.pde,flush=True)
 p.write_bytes(data.content)
def refs():
 params={'-source':'I/355/gaiadr3','-c':f'{base.pra:.7f} {base.pde:+.7f}','-c.rm':'10.0','-out':'Source,RA_ICRS,DE_ICRS,pmRA,pmDE,Plx,Gmag,RUWE','Gmag':'14..20.6','-out.max':1600}
 for host in ['vizier.cfa.harvard.edu','vizier.cds.unistra.fr']:
  try:
   x=requests.get(f'https://{host}/viz-bin/asu-tsv',params=params,timeout=18)
   if x.ok and 'RA_ICRS' in x.text and len(x.content)>2100:Path('july.tsv').write_bytes(x.content);print(host,len(x.content),flush=True);break
  except Exception as e:print(str(e)[:65],flush=True)
with cf.ThreadPoolExecutor(2) as p:
 c=p.submit(refs);list(p.map(collect,july.itertuples()))
