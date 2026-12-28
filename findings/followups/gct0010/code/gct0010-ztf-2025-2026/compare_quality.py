import pandas as pd,numpy as np
q=pd.read_csv('quality.csv')
z=np.loadtxt('controls.csv',delimiter=',')
dates=q.date.str[:4]
out=[]
for k,good in [('all',q.mad>0),('tail1pct',q.lo>=-5000),('ordinary',q.lo>=-500),('noise',q.mad.between(2,30)),('combined',(q.lo>=-500)&q.mad.between(2,30))]:
 for key,m in [('all',dates>='2018'),('late',dates>='2025'),('2025',dates=='2025'),('2026',dates=='2026')]:
  a=z[m&good];c=np.isfinite(a).sum(0)
  g=np.nansum(np.clip(a,-3.5,3.5),0)/np.sqrt(np.maximum(1,c))
  v=g[1:][c[1:]>=.8*len(a)]
  out.append(dict(cut=k,sample=key,n=len(a),positive=sum(a[:,0]>0),score=g[0],max_abs=np.abs(v).max(),beats=sum(abs(v)>=abs(g[0])),nctrl=len(v)))
d=pd.DataFrame(out)
print(d.round(3).to_string(index=False))
d.to_csv('sensitivity.csv',index=False)
