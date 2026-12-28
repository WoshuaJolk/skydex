"""Compare the periods allowed by two J1804 Gaia recoveries on the four original TESS sectors.
Run after check_tess.py. No new observations are used.
"""
import csv, sys
import numpy as np, pandas as pd
from pathlib import Path
here=Path(__file__).resolve().parent
from check_tess import check
root=Path(sys.argv[1] if len(sys.argv)>1 else 'cutouts')
table=pd.read_csv(here/'J1804_egress.csv',float_precision='round_trip')
times=[]
for transit,sel in table.groupby('transit_id'):
    f=sel.relative_flux.to_numpy()
    t=sel.bjd_tdb.to_numpy()
    # Estimate the time at 72% of median by interpolating the two clean egresses.
    times.append(np.interp(.72,np.maximum.accumulate(f),t))
    print(transit,times[-1])
delta=(times[1]-times[0])*1440
print('time difference',delta,'min, predicted cycles',delta/118.712721)
cycles=np.arange(int(np.ceil(delta/1440)),int(delta/60)+1)
u=np.array([-.2,-.1,0,.1,.2])
period=(delta+u[:,None])/cycles[None,:]
W=1.67
scores=[]
for row in csv.DictReader((here/'tess_checks.csv').open()):
    if 'J1804' not in row['star'] or row['sample']!='fit':continue
    t,f=check(row,root/('J1804_s'+row['sector']+'.zip'),series=True)
    t=(t-times[0])*1440+.55
    f=(f-f.mean())/f.std()
    z=[]
    for p in np.array_split(period.ravel(),500):
        x=t[None,:]/p[:,None]
        off=abs(x-np.rint(x))*p[:,None]
        h=np.clip((W+200/60)/2-off,0,W)
        h-=h.mean(1)[:,None]
        z.extend((h*f).sum(1)/np.linalg.norm(h,axis=1))
    scores.append(np.array(z).reshape(period.shape))
Z=np.array(scores)
score=Z.sum(0)/2
best=score.argmax(0)
order=np.argsort(score.max(0))[::-1]
print('cycle counts',len(cycles),'folds',score.size,'scores std',score.std())
for j in order[:12]:
    i=best[j]
    print('cycles',cycles[j], 'min',period[i,j], 'score',score[i,j], 'sector scores',Z[:,i,j].round(2))
