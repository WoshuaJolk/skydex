"""Fit the PT25 image alternatives. Run with the original planetary and small-body ephemerides available to fit.py."""
import csv,json,os
import numpy as np
from pathlib import Path
import fit
from back import run
def write(fn,rs):
 with open(fn,'w') as f:
  w=csv.DictWriter(f,fieldnames=rs[0].keys());w.writeheader();w.writerows(rs)
def table(fn):return list(csv.DictReader(open(fn)))
def point(mjd,code):
 j=float(mjd)+2400000.5
 return dict(utc=j,code=code,t=j-2451545+fit.dt_tdb(j),geo=fit.site(code,j))
def residual(x,oo):
 ra,de,_=fit.sky(x,oo)
 return fit.resid(ra[0],de[0],oo)
def rms(res):return np.sqrt((res**2).sum(1).mean())
def main():
 states={r['name']:np.array(r['x']) for r in json.load(open('states.json'))}
 x=states['2025 PT25'];orig=fit.read('2025 PT25')
 assert len(orig)==22
 tt={a['file']:a for a in table('image-inputs.csv')}
 imgs=[]
 for a in table('measured.csv'):
  if a['site']!='W84' or not a.get('forced'):continue
  if a['status']!='pass' and not (a['file'].startswith('22') and float(a['forced'])>=4 and float(a['sep'])<.75): continue
  p=point(tt[a['file']]['mjd'],a['site'])
  p.update(ra=float(a['fit_ra']),de=float(a['fit_dec']),w=.3 if a['status']=='pass' else .5,file=a['file'])
  imgs.append(p)
 weak=[o for o in imgs if o['file'].startswith('22')];strong=[o for o in imgs if o['file'].startswith('24')]
 assert len(strong)==len(weak)==3
 obs22,obs24,new=orig[:4],orig[4:7],orig[7:]
 variants=[('MPC',orig),('Swap 2024',obs22+strong+new),('No 2022',strong+new),('Swap 2022',weak+obs24+new),('Swap both',weak+strong+new),('Oct 23 only and strong',weak[1:]+strong+new),('Oct 20 only and strong',weak[:1]+strong+new),('Add strong',orig+strong),('Add all',orig+imgs)]
 result=[];stateset=[];errs=[];X=[states['2000 QV28']]
 for tag,oo in variants:
  oo=sorted(oo,key=lambda p:p['t'])
  obj=fit.fit(x,oo,rej=None,it=15)
  r=residual(obj['x'],orig[:7])
  r2=residual(obj['x'],imgs)
  for i,(label,e) in enumerate(zip([o['line'][15:32] for o in orig[:7]]+[o['file'] for o in imgs],np.vstack([r,r2]))):
   test=(orig[:7]+imgs)[i]
   errs.append(dict(variant=tag,point_id=label,in_fit=int(any(o is test for o in oo)),east=round(e[0],4),north=round(e[1],4),sep=round(np.linalg.norm(e),4)))
  if tag=='MPC':assert np.linalg.norm(obj['x']-x)<2e-8
  X.append(obj['x']);stateset.append(dict(name=tag,x=obj['x'].tolist(),cov=obj['cov'].tolist()))
  result.append(dict(variant=tag,n=len(oo),fit_rms=round(obj['rms'],4),ps22_rms=round(rms(r[:4]),4),ps24_rms=round(rms(r[4:]),4),dec22_rms=round(rms(r2[:3]),4),dec24_rms=round(rms(r2[3:]),4)))
 ans=[]
 for step in (4,2,6,8):
  R=run(X,[0.]*len(X),[(0,i) for i in range(1,len(X))],15000,dt=step,nb=600,outdt=1500)
  for j,u in enumerate(result):
   ans.append(dict(**u,step_days=step,years=round(R['t'][j],2),km=round(R['d'][j],1),m_s=round(R['v'][j],5)))
   if step==4:print(*ans[-1].values(),flush=True)
 write('replacement.csv',ans);write('residuals.csv',errs)
 json.dump(stateset,open('replacement-states.json','w'),indent=1)
if __name__=='__main__':main()
