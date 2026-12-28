"""WISE light by half year (each satellite and period on its own level), day from the eclipse"""
import numpy as np,pandas as pd
f=lambda v:np.nan if v=='null' else float(v)
R=[]
for fn in('mep.tbl','neowise.tbl'):
    L=[l.split() for l in open(fn) if l[0] not in'\\|'];a=np.array([[f(v) for v in l[4:9]] for l in L]);k=np.floor(a[:,0]/60)
    for u in sorted(set(k)):
        q=a[k==u];n=len(q)
        if n<4:continue
        R.append((fn[:3],q[:,0].mean(),n,np.nanmedian(q[:,1]),1.25*np.nanstd(q[:,1])/n**.5,np.nanmedian(q[:,3]),1.25*np.nanstd(q[:,3])/n**.5))
R=pd.DataFrame(R,columns='set mjd n w1 e1 w2 e2'.split());R['day']=(((R.mjd-59441.5)/492.3+.5)%1-.5)*492.3;print(R.round(3).to_string());R.round(4).to_csv('wise_visits.csv',index=False)
