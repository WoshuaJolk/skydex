"""Test each quarter against the other three, at the globally fitted frequency."""
import csv
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent
def read(file):
    with (D/file).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
data=read('gaia.csv')
for row in read('catalog.csv'):
    sid=row['source_id']
    t,y,e=np.array([[float(v[k]) for k in ('day','delta_G','sigma_G')] for v in data if v['source_id']==sid]).T
    w=1/e**2
    phase=np.outer(t*1440/float(row['trial_min']),np.arange(1,1+int(row['harmonics'])))*2*np.pi
    mat=np.c_[np.ones(len(t)),np.cos(phase),np.sin(phase)]
    errors=[]
    for j in np.array_split(np.arange(len(t)),4):
        k=np.setdiff1d(np.arange(len(t)),j)
        coef=np.linalg.lstsq(mat[k]/e[k,None],y[k]/e[k],rcond=None)[0]
        baseline=np.average(y[k],weights=w[k])
        errors.append([sum(w[j]*(y[j]-mat[j]@coef)**2),sum(w[j]*(y[j]-baseline)**2)])
    a,b=np.array(errors).T
    print(sid,*[round(v,5) for v in 1-a/b], round(1-sum(a)/sum(b),5))
