import numpy as np,glob
from scipy.spatial import cKDTree
A=[]
for f in sorted(glob.glob('data/*-*.npy')):
    a=np.load(f); m=(a['COADD_FIBERSTATUS']&~np.int32(8)==0)&(a['COADD_EXPTIME']>60)
    b=np.empty(m.sum(),dtype=a.dtype.descr+[('SURV','S14')])
    for n in a.dtype.names: b[n]=a[n][m]
    b['SURV']=f.split('/')[-1][:-4]; A.append(b)
a=np.concatenate(A); print('obs',len(a))
r,d=np.radians(a['TARGET_RA']),np.radians(a['TARGET_DEC'])
xyz=np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
t=cKDTree(xyz); p=t.query_pairs(1.0/206265,output_type='ndarray'); print('pairs',len(p))
i,j=p.T; sw=a['MEAN_MJD'][i]>a['MEAN_MJD'][j]; i,j=np.where(sw,j,i),np.where(sw,i,j)
dt=a['MEAN_MJD'][j]-a['MEAN_MJD'][i]; dz=abs(a['Z'][i]-a['Z'][j])/(1+a['Z'][i])
ok=(dz<0.003); 
for lo,hi in [(0,1),(1,30),(30,90),(90,180),(180,365),(365,600)]:
    m=(dt>=lo)&(dt<hi); mm=m&ok
    print(lo,hi,m.sum(),mm.sum(),'uniq',len(np.unique(np.minimum(i[mm],j[mm]))),'QSO either',((a['SPECTYPE'][i]==b'QSO')|(a['SPECTYPE'][j]==b'QSO'))[mm].sum(), 'type flip',((a['SPECTYPE'][i]!=a['SPECTYPE'][j]))[mm].sum())
np.savez('data/pairs.npz',i=i,j=j,dt=dt,dz=dz); np.save('data/obs.npy',a)
