import numpy as np
a=np.load('data/obs.npy'); P=np.load('data/pairs.npz'); ag=np.load('data/agn.npy')
i,j,dt,dz=P['i'],P['j'],P['dt'],P['dz']
sa=ag['HALPHA_BROAD_FLUX']*np.sqrt(ag['HALPHA_BROAD_FLUX_IVAR']);sb=ag['HBETA_BROAD_FLUX']*np.sqrt(ag['HBETA_BROAD_FLUX_IVAR'])
g=((sa>8)&(ag['HALPHA_BROAD_SIGMA']>500)|(sb>6)&(ag['HBETA_BROAD_SIGMA']>500))
ids=np.unique(ag['TARGETID'][g]); print('broad ids',len(ids))
isb=np.isin(a['TARGETID'],ids)|(a['SPECTYPE']==b'QSO')
m=(dz<0.003)&(isb[i]|isb[j]); print('agn pairs',m.sum())
i,j,dt=i[m],j[m],dt[m]
# one object = connected by position; label
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
n,l=connected_components(coo_matrix((np.ones(len(i)),(i,j)),shape=(len(a),)*2),directed=False)
for lo,hi in [(0,30),(30,90),(90,180),(180,365),(365,600)]:
    q=(dt>=lo)&(dt<hi); print(lo,hi,q.sum(),len(np.unique(l[i[q]])))
L=dt>=90; objs=np.unique(l[i[L]]); S=(dt<30)
keep=np.isin(l[i],objs)
obs=np.unique(np.r_[i[keep],j[keep]]); print('long-gap objs',len(objs),'their obs',len(obs),'files',len(np.unique(np.c_[a['TILEID'][obs],a['PETAL_LOC'][obs]],axis=0)))
# null-control objects: only short pairs
so=np.setdiff1d(np.unique(l[i[S]]),objs); rs=np.random.default_rng(1); print('short only objs',len(so)); so=rs.choice(so,min(6000,len(so)),False)
ob2=np.unique(np.r_[i[S&np.isin(l[i],so)],j[S&np.isin(l[i],so)]])
allo=np.union1d(obs,ob2); print('total obs',len(allo),'files',len(np.unique(np.c_[a['TILEID'][allo],a['PETAL_LOC'][allo]],axis=0)))
np.savez('data/sel.npz',obs=allo,lab=l[allo],long=np.isin(l[allo],objs))
z=a['Z'][obs]; print('z pct',np.percentile(z,[5,25,50,75,95])); print('surv',np.unique(a['SURV'][obs],return_counts=True))
