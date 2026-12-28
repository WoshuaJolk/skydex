from pathlib import Path
import requests,time,pandas as pd
f=Path('large.tsv')
r=pd.read_csv('scores.csv').iloc[0]
params={'-source':'I/355/gaiadr3','-c':f'{r.pta:.7f} {r.ptd:+.7f}','-c.rm':'10.0','-out':'Source,RA_ICRS,DE_ICRS,pmRA,pmDE,Plx,Gmag,RUWE','Gmag':'14..20.6','-out.max':1600}
for host in ['vizier.cds.unistra.fr','vizier.cfa.harvard.edu','vizier.u-strasbg.fr']:
 try:
  x=requests.get(f'https://{host}/viz-bin/asu-tsv',params=params,timeout=20)
  if x.ok and 'RA_ICRS' in x.text and len(x.content)>2100:f.write_bytes(x.content);print(host,len(x.content),flush=True);break
  else:print(host,x.status_code,x.text[:60],flush=True)
 except Exception as e:print(str(e)[:65],flush=True)
 time.sleep(1)
