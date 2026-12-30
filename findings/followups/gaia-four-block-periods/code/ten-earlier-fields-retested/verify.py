"""Run with Python 3, NumPy, SciPy, Numba and Astropy. Optional --blind reselects every peak."""
from pathlib import Path
import sys,csv,numpy as np
from astropy.timeseries import LombScargle
root=Path(__file__).resolve().parent
def read(p):
 with (root/p).open(encoding='utf-8-sig') as stream:return list(csv.DictReader(stream))
def fit(t,y,e,f,train,test):
 X=np.column_stack([np.ones(len(t)),np.sin(2*np.pi*f*t),np.cos(2*np.pi*f*t)])
 c=np.linalg.lstsq(X[train]/e[train,None],y[train]/e[train],rcond=None)[0]
 pred=X[test]@c
 null=np.average(y[train],weights=e[train]**-2)
 return 1-np.sum(((y[test]-pred)/e[test])**2)/np.sum(((y[test]-null)/e[test])**2)
def main():
 from collections import defaultdict
 a=defaultdict(list)
 for p in sorted(root.glob('visits*.csv')):
  for r in read(p):a[r['row']].append([float(r[k]) for k in ('days','dmag','sigma')])
 cats=read('catalog.csv')
 assert len(set(r['source_id'] for r in cats))==len(cats)==len(a)
 print(len(cats),'fields,',sum(map(len,a.values())),'G visits')
 nh=n4=0
 if '--blind' in sys.argv:from periodogram import search
 for r in cats:
  t,y,e=np.array(a[r['row']]).T
  f=1440/float(r['test_min'])
  I=np.arange(len(y));A,B=np.array_split(I,2);T=np.ptp(t)
  ls=LombScargle(t,y,e);pp=ls.power(f,method='cython')
  assert abs(pp-float(r['test_power']))<1e-5
  keep=np.argsort(abs(y-np.median(y)))[:-2]
  assert abs(LombScargle(t[keep],y[keep],e[keep]).power(f)-float(r['drop2']))<1e-5
  if '--blind' in sys.argv:
   best,p,_,_=search(t,y,e,.03,800)
   assert abs(best-float(r['full_cpd']))*T<.05
  hits=[];gains=[]
  for j,test in enumerate([B,A,*np.array_split(I,4)]):
   train=np.setdiff1d(I,test);field=['half1','half2','omit1','omit2','omit3','omit4'][j]
   g=float(r[field+'_cpd'])
   if '--blind' in sys.argv:
    v,_,_,_=search(t[train],y[train],e[train],.03,800)
    assert abs(v-g)*np.ptp(t[train])<.05
   hits.append(abs(g-f)*np.ptp(t[train])<=1)
   gains.append(fit(t,y,e,g,train,test))
   assert abs(gains[-1]-float(r[field+'_gain']))<1e-5
   if j>=2:assert fit(t,y,e,f,train,test)>0
  nh+=int(all(hits[:2]) and min(gains[:2])>0)
  n4+=int(all(hits[2:]) and min(gains[2:])>0)
 print(nh,'bidirectional half tests,',n4,'strict four-block recoveries')
 if (root/'lead.csv').exists():
  from periodogram import search
  for b in ['G','g','r']:
   t,y,e=np.array([[float(r[k])for k in ('days','dmag','sigma')]for r in read('lead.csv')if r['band']==b]).T
   f,_,_,_=search(t,y,e,.03,80)
   v=y-LombScargle(t,y,e,nterms=3).model(t,f)
   g,_,_,_=search(t,v,e,.03,80)
   print(b,len(t),round(1440/f,6),round(1440/g,6),'minutes')
   assert abs(f-25.979502)<.0001 and abs(g-26.105827)<.0001
if __name__=='__main__':main()
