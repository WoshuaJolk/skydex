"""Reintegrate the saved draws with WHFast. Compare with encounters.csv."""
import csv,sys,os
from pathlib import Path
import numpy as np
from back import run
os.chdir(Path(__file__).resolve().parent)
def read(fn):return list(csv.DictReader(open(fn)))
def simulate(tag):
 s=[r for r in read('samples.csv') if r['case']==tag]
 target=[r for r in read('encounters.csv') if r['case']==tag]
 param=next(r for r in read('pairs.csv') if r['case']==('Alemran' if tag=='Alemran' else 'PT25'))
 s.sort(key=lambda r:(r['member'],int(r['draw'])))
 assert len(s)==192 and len(target)==96
 x=np.array([[float(r[k]) for k in 'x y z vx vy vz'.split()] for r in s])
 da=np.array([float(r['drift']) for r in s])
 years=int(param['horizon_yr'])
 res=run(x,da,[(i,i+96) for i in range(96)],years,dt=6,nb=int(years/25),outdt=years/5)
 for a,b in [(1,1),(5,2),(10,4),(20,8)]:
  passed=(res['bd']<a*float(param['hill_km'])) & (res['bv']<b*float(param['escape_m_s']))
  t=np.where(passed.any(1),(passed.argmax(1)+.5)*res['bw'],0.)
  ref=np.array([float(r['yr_'+str(a)] or 0) for r in target])
  print(tag,a,b,'passes',np.count_nonzero(t),'different bins vs saved run',np.count_nonzero(ref!=t),flush=True)
if __name__=='__main__':
 for tag in sys.argv[1:] or ['PT25','Alemran','replace24','replaceBoth']:simulate(tag)
