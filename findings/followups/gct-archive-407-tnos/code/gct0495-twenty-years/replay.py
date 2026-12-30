"""Run from any directory. Recalculate the image scores and verify the orbit diagnostics."""
from pathlib import Path
import pandas as pd,numpy as np
base=Path(__file__).resolve().parent
def read(name):
 return pd.read_csv(base/(name+'.csv'))
s=read('signal')
g=np.loadtxt(base/'grid.csv',delimiter=',')
assert np.allclose(g[:,0],s.score)
def calc(group):
 a=pd.DataFrame(g[group.index]).clip(-4,4).groupby(group.date.values).mean().values
 x=a.mean(axis=0)
 c=x[1:]
 z=(x-np.median(c))/(1.4826*np.median(abs(c-np.median(c))))
 return [len(group),len(a),int(sum(a[:,0]>0)),z[0],abs(z[1:]).max(),sum(abs(z[1:])>=abs(z[0])),len(c)]
for r in read('stats').itertuples():
 u=s[s.orbit==r.orbit]
 if r.sample.startswith('omit '):u=u[u.date!=r.sample[5:]]
 elif r.sample!='all':u=u[u.date==r.sample]
 result=calc(u)
 assert np.allclose(result,list(r)[4:])
 if r.sample=='all':print(r.orbit,'exposures %d, dates %d, positive %d, score %.3f, strongest control %.3f, %d/%d at least as extreme'%tuple(result))
a=s[s.orbit=='joint']
t=read('trial').set_index('key').loc[a.key]
assert np.allclose(np.hypot(a.east,a.north),a.offset)
assert len(a)==len(a.key.unique()) and (a.offset<.2).all()
assert set(a.date).isdisjoint(read('published').date)
ref=read('refmeasure')
assert np.allclose(np.loadtxt(base/'refgrid.csv',delimiter=',')[:,0],ref.score)
assert ref.groupby('key').size().eq(2).all() and len(ref)==12
print('PS1 r,i control range',ref.score.min(),ref.score.max())
b=read('published');v=read('itf')
assert len(b)==22 and b.date.nunique()==9 and len(v)==2
print('CFHT span, proposed full span in days',b.mjd.max()-b.mjd.min(),v.mjd.max()-b.mjd.min())
print('Subaru separation, arcsec',3600*np.hypot(np.diff(v.ra)[0]*np.cos(np.deg2rad(v.dec.mean())),np.diff(v.dec)[0]))
h=read('held')
for r in h[(h.train=='parent+itf')&h.held&(h.weight==.3)].itertuples():
 assert abs(r.max-a[a.date==r.test].offset.max())<.001
x=h[(h.train=='parent+decam')&(h.test=='itf')]
assert len(x)==3 and x.held.all()
print('Subaru omitted, maximum residual in arcsec by weight')
print(x[['weight','max']].to_string(index=False))
print('Offline checks passed. To refit the trajectories, see README.')
