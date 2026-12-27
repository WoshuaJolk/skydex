"""Quick replay from saved measurements and bin records, using only Python 3."""
import csv, math, json
from pathlib import Path
root=Path(__file__).resolve().parent
def read(fn):
 with (root/fn).open(newline='') as f:return list(csv.DictReader(f))
def pct(values,p):
 x=sorted(values);a=p*(len(x)-1);j=math.floor(a)
 return round(x[j]+(x[math.ceil(a)]-x[j])*(a-j),2)
def passes(km,v):return float(km)<7000 and float(v)<=.25
if __name__=='__main__':
 ledger=read('priority.csv');print('Earlier pair reports',sum(x['prior_report']=='yes' for x in ledger),'of',len(ledger))
 assert len(read('pairs.csv'))==2 and len(read('orbits.csv'))==4
 for tag in ('real','phase','scramble'):
  sub=[r for r in read('screen.csv') if r['type']==tag and (not r['gap'] or abs(float(r['gap']))>=.05)]
  print('Initial screen',tag,sum(passes(r['km'],r['m_s']) for r in sub),'of',len(sub))
 for key in ('13','3'):
  sub=[r for r in read('omissions.csv') if r['pair']==key]
  print(sub[0]['object'],'omissions passing',sum(passes(r['d_km'],r['v_ms']) for r in sub),'of',len(sub))
  for r in read('nominal.csv'):
   if r['pair']==key:print('step, years, km, m/s',r['step_days'],r['lookback_yr'],r['closest_km'],r['speed_ms'])
 for r in read('alemran.csv'):
  if float(r['dt_days'])==4:print(r['model'],r['lookback'],r['d_km'],r['v_ms'])
 for case in ['Alemran','PT25','replace24','replaceBoth']:
  rr=[x for x in read('encounters.csv') if x['case']==case]
  assert sorted(int(x['draw']) for x in rr)==list(range(1,97))
  for n,b in [(5,2),(10,4),(20,8)]:
   key='yr_'+str(n);values=[float(x[key]) for x in rr if x[key]]
   print(case,'cut',n,b,'passed',len(values),'of',len(rr),'p05, median, p95',*(pct(values,p) for p in (.05,.5,.95)))
 ps=read('ps.csv')
 assert len(ps)==8 and sum(bool(r['obsid']) for r in ps)==7
 data=read('measured.csv')
 for r in data:
  if not r['forced']:continue
  x,y=float(r['forced']),float(r['sep'])
  accepted=x>=5 and y<.75 and int(r['n_ref'])>=5
  assert (r['status']=='pass')==accepted
  print(r['file'],'forced score',x,'centroid distance',y,'pass',accepted)
 grid=read('offsets.csv')
 assert grid[0]['east']==grid[0]['north']=='0'
 for sel,cut in [(('221020','221023'),4),(('221020','221023'),5),(('2403',),5),(('2403','240416_02'),5),(('2403','240416','240417_00'),5)]:
  ids=[k for k in grid[0] if k.startswith(sel)]
  hits=[sum(float(r[k])>=cut for k in ids) for r in grid if all(r[k] for k in ids)]
  print(sel,'at',cut,hits[0],'of',len(ids),'offsets matching or exceeding',sum(x>=hits[0] for x in hits[1:]),'of',len(hits)-1)
  for k in ids:
   q=next(x for x in data if x['file']==k)
   assert abs(float(q['forced'])-float(grid[0][k]))<.001
 off=read('comparison.csv')
 print('Returns at same position on other dates at score >=4',sum(float(r['forced'])>=4 for r in off),'of',len(off))
 for r in read('trails.csv'):
  print(r['file'],'predicted and measured length and angle',r['pred_arcsec'],r['fit_arcsec'],r['pred_angle'],r['fit_angle'])
 for r in read('replacement.csv'):
  if r['step_days']=='4':
   print(r['variant'],'n, 2022 and 2024 RMS, yr, km, m/s',r['n'],r['ps22_rms'],r['ps24_rms'],r['years'],r['km'],r['m_s'])
