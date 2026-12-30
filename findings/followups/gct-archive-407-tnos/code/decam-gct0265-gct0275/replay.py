"""Offline replay of rankings, offsets, and leave-out predictions from supplied tables."""
import pandas as pd,numpy as np
from pathlib import Path
root=Path(__file__).resolve().parent
read=lambda file:pd.read_csv(root/file)
m=read('measurements.csv');o=read('orbit-tests.csv');r=read('residuals.csv')
g=pd.read_csv(root/'controls.csv',header=None).values
assert g.shape==(len(m),81) and np.allclose(g[:,0],m.score)
assert np.array_equal((g[:,1:]>=g[:,:1]).sum(1),m.better)
a=m[m.src=='DECam'].copy()
assert len(a)==14 and a.key.nunique()==14 and len(read('exposures.csv'))==16
dates=['2021-04-16','2023-01-11','2024-03-01']
s=a[a.date.isin(dates)]
assert len(s)==6 and s.better.eq(0).all() and s.score.min()>3.97
assert np.allclose(np.hypot(s.east,s.north),s.offset) and max(s.offset)<.47
for date,k in zip(dates,[1,3,2]):
 b=m[(m.src=='PS1')&(m.date==date)]
 assert len(b)==4*k and b.score.max()<2
 print(date,k,'DECam images, PS1 maximum',round(b.score.max(),3))
assert m.loc[(m.date=='2023-10-23')&(m.src=='ls-dr10'),'score'].max()>20
for t in o.itertuples():
 q=r[(r.obj==t.obj)&(r.model==t.model)&(r.test==t.test)&(r.sigma==t.sigma)]
 assert len(q)==t.n
 e=np.hypot(q.east,q.north)
 assert np.isclose(e.max(),t.max_err) and np.isclose(np.sqrt(np.mean(e**2)),t.rms)
for name,old,new,arc in [('GCT0265',1.9565,.6209,11.0586),('GCT0275',1.4678,.9506,17.2915)]:
 p=o[(o.test=='ITF')&(o.obj==name)&(o.sigma==.2)].set_index('model')
 assert np.allclose([p.loc['S5'].max_err,p.loc['add both bands'].max_err,p.loc['add both and ITF'].span],[old,new,arc],atol=.0001)
 print(name,'max error before and after in arcsec',old,new,'conditional arc',arc)
print('Selection used the ITF positions. No individual position is certified.')
