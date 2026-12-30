"""Verify the frozen trajectory predictions without network access."""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from orbit import *
states=pd.read_csv('states.csv').values
obs=pd.read_csv('observer.csv')
g=pd.read_csv('orbit-inputs.csv')
tests=pd.concat([pd.read_csv('data15.csv'),pd.read_csv('data17.csv')])
assert obs.key.tolist()==g.key.tolist()+tests.key.tolist()
for j,(a,b) in enumerate([('oldra','oldde'),('pra','pde')]):
 u=pred(states[j],obs.tdb.values,obs[['ox','oy','oz']].values)
 diff=norm(u[:len(g)]-axes(g.ra.values,g.dec.values)[0])*sec
 use=slice(0 if j else 2,None)
 chi=np.sum((diff[use]/g.sigma.values[use])**2)
 err=norm(u[len(g):]-axes(tests[a].values,tests[b].values)[0])*sec
 print(29+j*2,'positions, chi-square',chi,'largest change in predicted angle, arcsec',err.max())
 assert abs(chi-[69.68,72.34][j])<.05 and err.max()<.003
