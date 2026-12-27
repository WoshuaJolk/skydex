from pathlib import Path
import csv
import numpy as np
base=Path(__file__).resolve().parent
def read(name):
    return list(csv.DictReader((base/name).open(encoding='utf8')))
obs=read('photometry.csv')
for row in read('catalog.csv'):
    s=row['id']
    for band in sorted(set(x['band'] for x in obs if x['id']==s)):
        t,y,e=np.array([[float(x[k]) for k in ['t_day','brightness','error']] for x in obs if x['id']==s and x['band']==band]).T
        phase=t*1440/float(row['period_min'])%1
        def fit(p,y,e):
            a=np.stack([np.ones_like(p),np.cos(2*np.pi*p),np.sin(2*np.pi*p)],axis=1)
            b=np.linalg.lstsq(a/e[:,None],y/e,rcond=None)[0]
            return 1-np.sum(((y-a@b)/e)**2)/np.sum(((y-np.average(y,weights=e**-2))/e)**2)
        h=len(y)//2
        print(s,band,len(y),*[round(fit(phase[i],y[i],e[i]),5) for i in [slice(None),slice(h),slice(h,None)]])
