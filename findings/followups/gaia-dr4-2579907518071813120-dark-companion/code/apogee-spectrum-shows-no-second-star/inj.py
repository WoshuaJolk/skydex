"""Fake companions: added to 20 clean control stars and to the star itself; share found above z = 6"""
from so import *;from multiprocessing import Pool
from scipy.ndimage import gaussian_filter1d as gf
P=pd.read_csv('peaks.csv').groupby('id').z.max();clean=[i for i in range(len(S)) if S.set[i]=='control' and P[S.apogee_id[i]]<5.2][:20];tg=int(np.flatnonzero(S.set=='target')[0]);FR=[.0025,.005,.0075,.01,.015,.02,.03,.05];V=[-160,-110,-70,-40,-25,-12,0,12,25,40,70,110,160]
def job(i):
    o=[];st=Star(i)
    for t,m in T.items():
        for bl in(0,15,30):        # extra broadening from rotation, km/s (Gaussian sigma ~ bl/1.8)
            q=gf(m,bl/1.8/KMS) if bl else m
            for f in FR:
                for v in V:
                    y=np.where(OK,(1-f)*O[i]+f*np.roll(q,round(v/KMS))-M[i],0);a,z=st.search(hp(np.clip(y,-.15,.15)));k=np.unravel_index(z.argmax(),z.shape);o.append((S.set[i],t,bl,f,v,z.max(),abs(SH[k[1]]*KMS-v)<10,a[k]))
    return o
if __name__=='__main__':
    import sys
    with Pool(9) as p:r=pd.DataFrame(sum(p.map(job,[tg]+clean[:8],1),[]),columns='set type bl f v z near a'.split())
    r.assign(near=r.near.astype(int),z=r.z.round(2)).drop(columns='a').to_csv('inj.csv',index=False)
