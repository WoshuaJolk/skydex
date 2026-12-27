"""Compare separate colours with a shared sinusoid, leaving out each year.
At the Gaia period, estimate all sinusoid terms on the other years. Fit the
test offsets only, both for baseline and for shifted predictions. Require
three points per object ID in a test year. Values are weighted SSE reductions.
"""
from pathlib import Path
import numpy as np,csv,json
from astropy.time import Time
def calc(d):
 f=json.loads((d/'input.json').read_text(encoding='utf8'))['fold_cpd']
 a=[r for r in csv.DictReader(open(d/'ztf.csv')) if r['band'] in ('g','r')]
 t,y,e,mjd=np.array([[r[k]for k in ['hjd_minus_2458500','mag','err','mjd']]for r in a],float).T
 oid=np.array([r['oid'] for r in a]);g=np.array([r['band']=='g' for r in a]);yr=Time(mjd,format='mjd').ymdhms.year
 w=1/e**2
 A=np.stack([np.cos(2*np.pi*t*f),np.sin(2*np.pi*t*f)],1);B=np.column_stack([g[:,None]*A,(~g)[:,None]*A])
 def subtract(x,q):
  z=np.zeros_like(x)
  for k in np.unique(oid[q]):
   m=q&(oid==k)
   if m.sum()>=3:z[m]=x[m]-np.average(x[m],weights=w[m],axis=0)
  return z
 losses=[]
 for j in np.unique(yr):
  test=yr==j;true=subtract(y,test);u=subtract(y,~test)
  row=[np.sum(w*true**2)]
  for x in (A,B):
   coef=np.linalg.lstsq(subtract(x,~test)/e[:,None],u/e,rcond=None)[0]
   predicted=subtract(x@coef,test)
   row.append(np.sum(w*(true-predicted)**2))
  if row[0]>0:losses.append([int(j),*row])
 z=np.array(losses)[:,1:]
 return {'loss_year_null_shared_separate':losses,'n_better_separate_than_shared':int((z[:,2]<z[:,1]).sum()),'reduction_shared_vs_constant':1-z[:,1].sum()/z[:,0].sum(),'reduction_separate_vs_constant':1-z[:,2].sum()/z[:,0].sum(),'reduction_separate_vs_shared':1-z[:,2].sum()/z[:,1].sum()}
if __name__=='__main__':print(json.dumps(calc(Path(__file__).parent),indent=2))

