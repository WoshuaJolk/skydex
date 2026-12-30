import csv,numpy as np,orbit as O
R=list(csv.DictReader(open('ea.csv'))); print('G',R[3]['g_mag']); d=O.reduce_epochs(R); w=1/np.hypot(d['s'],.0); n=len(d['y']); print('visits',n,d['t'].min()+2017.5,d['t'].max()+2017.5,'median error',np.median(d['s']))
for f in (0,.05,.08):
    w=1/np.hypot(d['s'],f); print('floor',f,[round(O.lsq(O.base(d,o),d['y'],w)[1],1) for o in(1,2,3)],{k:round(float(v),3) for k,v in O.fit(d,w).items() if k!='lin'})
