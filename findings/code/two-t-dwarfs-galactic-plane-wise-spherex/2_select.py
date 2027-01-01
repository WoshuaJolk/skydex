import glob,pandas as pd,numpy as np,os,pickle
from scipy.spatial import cKDTree
from astropy.coordinates import SkyCoord
P='work/agc.pkl'; C=pickle.load(open(P,'rb')) if os.path.exists(P) else {}
for f in glob.glob('work/m/*.pq'):
    if f in C: continue
    try: x=pd.read_parquet(f)
    except Exception: continue
    C[f]=x[(x.W2>8)&(x.pm>0.06)&(x.n>=10)&(x.sn>5)] if len(x) else x
pickle.dump(C,open(P,'wb'))
d=pd.concat([x for x in C.values() if len(x)],ignore_index=True)
ncl=d[d.sn>6].groupby('pix').size()
g=d[(d.n>=12)&(d.n<=18)&(d.sn>5)&(d.rms<0.6)].sort_values('sn',ascending=False).reset_index(drop=True)
v=SkyCoord(g.ra.values,g.dec.values,unit='deg').cartesian.xyz.value.T; T=cKDTree(v); keep=np.ones(len(g),bool)
for i,n in enumerate(T.query_ball_point(v,6/206265.)):
    if min(n)<i and keep[min(n)]: keep[i]=False
g=g[keep].copy(); c=SkyCoord(g.ra.values,g.dec.values,unit='deg').galactic; g['l']=c.l.deg;g['b']=c.b.deg; g['ncl']=g.pix.map(ncl)
g.to_parquet('work/cand5.pq'); print(len(C),len(g)); print(g[['ra','dec','l','b','pmra','pmdec','pm','sn','rms','n','W2','c12','fno1','ncl']].round(3).to_string(index=False))
