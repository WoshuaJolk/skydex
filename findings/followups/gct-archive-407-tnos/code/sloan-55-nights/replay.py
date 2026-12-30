"""Offline checks from the supplied measurements. No downloads or writes."""
import numpy as np,pandas as pd
from pathlib import Path
import warnings
warnings.filterwarnings('ignore',message='Mean of empty slice')
root=Path(__file__).resolve().parent
def read(name):return pd.read_csv(root/name)
def compare(u):
 c=u[1:];med=np.nanmedian(c);v=(u-med)/(1.4826*np.nanmedian(abs(c-med)))
 return [v[0],np.nanmax(abs(v[1:])),int((abs(v[1:])>=abs(v[0])).sum()),int(np.isfinite(c).sum())]
def stat(q,fraction):
 m=np.nanmean(q,axis=0);m[np.isfinite(q).sum(0)<fraction*len(q)]=np.nan
 return compare(m)
d=read('paired.csv')
assert len(d)==250 and d.id.is_unique
assert read('ref-score.csv').groupby('id').size().eq(3).all()
for key in ['direct','diff']:
 y=np.concatenate([pd.read_csv(root/f'{key}{j}.csv',header=None).values for j in range(5)])/1000
 assert y.shape==(250,1024)
 assert np.allclose(y[:,0],d['score' if key=='direct' else 'diff'],atol=.00051)
 results=read(key+'-results.csv')
 for row in results.itertuples():
  sub=d[(d.target==row.target)&(d['sample']==row.sample)]
  if row.year!='all':sub=sub[sub.date.str.startswith(str(row.year))]
  a=np.clip(y[sub.index],-4,4)
  res=stat(a,.8)
  assert [len(a),sub.run.nunique()]==[row.frames,row.runs]
  assert np.isclose(res[0],row.score,atol=.05),(row,res)
  if row.target in ['GCT0290','GCT0275'] and row.year=='all':
   assert res[2]==0
   print(key,row.target,row.sample,row.runs,round(row.score,2),'strongest absolute control',round(row.maximum,2))
   if row.sample=='other':
    assert len(sub)==2*sub.run.nunique()
    assert (pd.Series(a[:,0]).groupby(sub.run.values).sum()>0).all()
    for r in sub.run.unique():
     assert stat(a[sub.run.values!=r],.8)[2]==0
    flagged=sub.loc[sub.sky.abs()>3,'run'].unique()
    assert len(flagged)==(2 if row.target=='GCT0290' else 0)
    assert stat(a[~sub.run.isin(flagged).values],.8)[2]==0
    for b in 'ri':assert stat(a[sub.band.values==b],.8)[2]==0
  if key=='diff' and row.target=='GCT0232' and row.sample=='orig':assert res[0]<0
a=read('independent.csv')
assert len(a)==24 and a[a.test=='other'].beat.eq(0).all()
for k in ['joint','prior']:
 a=read('ps/result.csv')
 x=pd.read_csv(root/'ps'/(k+'.csv'),header=None).values/1000
 assert x.shape==(148,441)
 assert np.allclose(x[:,0],a[k],atol=.00051)
 for row in read('ps/summary.csv').itertuples():
  if row.fit!=k or row.sample!='all':continue
  v=a[a.target==row.target]
  b=pd.DataFrame(np.clip(x[v.index],-4,4)).groupby(v.date.values).mean().values
  score,maximum,beat,n=stat(b,.72)
  assert np.isclose(score,row.score,atol=.05) and len(b)==row.dates
  if k=='joint':
   assert beat==0 and score>4
   print('PS1',row.target,len(v),len(b),round(row.score,2),round(row.max,2))
assert read('signed.csv')['sample'].eq('orig').all()

# Fixed-sky check
p=read('ps/final.csv')
g=pd.read_csv(root/'ps'/'reference-grid.csv',header=None).values/1000
x=pd.read_csv(root/'ps'/'joint.csv',header=None).values/1000
assert g.shape==x.shape and np.allclose(g[:,0],p.off,atol=.00051,equal_nan=True)
assert p.file.equals(read('ps/result.csv').file)
assert p.off.notna().sum()==134
for target,n,dates,positive,value,maxval in [('GCT0290',25,11,10,4.30,3.17),('GCT0275',17,8,6,2.52,3.31)]:
 v=p[(p.target==target)&p.off.notna()]
 z=np.clip(x[v.index]-g[v.index],-4,4)
 b=pd.DataFrame(z).groupby(v.date.values).mean().values
 res=stat(b,.72)
 print('PS1 same sky',target,len(v),len(b),np.sum(b[:,0]>0),res)
 assert len(v)==n and len(b)==dates and (b[:,0]>0).sum()==positive
 assert abs(res[0]-value)<.04 and abs(res[1]-maxval)<.04
 assert (res[2]==0)==(target=='GCT0290')
nights=d[(d.target.isin(['GCT0290','GCT0275']))&(d['sample']=='other')]
assert len(nights)==148 and nights.date.nunique()==55
print('Verified. Scores use empirical scatter. Selection and shared exposures preclude interpreting ranks as discovery probabilities.')
