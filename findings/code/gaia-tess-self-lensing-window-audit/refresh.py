"""Optional public archive rebuild. Run in a scratch copy. Approximately 500 MB of downloads."""
import os,csv,sys,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np,pandas as pd,requests
os.chdir(Path(__file__).resolve().parent)
def ensure(args):
 p,url,h=args;p.parent.mkdir(exist_ok=True)
 if not p.exists():
  r=requests.get(url,timeout=180);r.raise_for_status()
  assert hashlib.sha256(r.content).hexdigest()==h,url
  p.write_bytes(r.content)
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h,p
 return p
def obtain():
 todo=[]
 if 'gaia' in sys.argv:
  for x in csv.DictReader(open('parquet.csv')):
   todo.append((Path('gaia')/x['url'].split('/')[-1],x['url'],x['sha256']))
 if 'tess' in sys.argv:
  for x in csv.DictReader(open('qlp.csv')):
   todo.append((Path('tess')/x['file'],'https://mast.stsci.edu/api/v0.1/Download/file?uri='+x['uri'],x['sha256']))
 if not todo:raise ValueError('Specify gaia and/or tess')
 with ThreadPoolExecutor(3) as ex:return list(ex.map(ensure,todo))
def gaia(paths):
 import pyarrow.parquet as pq
 old=pd.read_csv('orbits.csv')
 fields=list(old.columns)+['rv_n_good_obs_primary','flags','gof','significance']
 selected=[];long=[]
 for p in paths:
  if p.suffix!='.parquet':continue
  q=pq.read_table(p,columns=fields).to_pandas()
  selected.append(q[q.source_id.isin(old.source_id)])
  g=q.query("solution_type=='SB1' and period>120 and period<550 and significance>20 and rv_n_good_obs_primary>=20 and gof<3")
  g=g[g['flags']==0]
  f=1.036149e-7*g.period*g.semi_amplitude_primary**3*(1-g.eccentricity**2)**1.5
  long.extend(g[f>.24].source_id)
 d=pd.concat(selected);d['correlations']=d.correlations.apply(lambda z:' '.join(str(float(m)) for m in z))
 cols=['source_id','solution_type'];d=d.merge(old[cols],on=cols,how='inner')
 a=old.sort_values(cols).reset_index(drop=True)
 b=d[list(old.columns)].sort_values(cols).reset_index(drop=True)
 pd.testing.assert_frame_equal(a,b,check_dtype=False,check_exact=False,rtol=3e-7)
 assert sorted(long)==sorted(pd.read_csv('long.csv').source_id)
 print(len(b),'orbit solutions checked,',len(long),'external systems recovered')
if __name__=='__main__':
 paths=obtain()
 if 'gaia' in sys.argv:gaia(paths)
 print(len(paths),'files checked.')
