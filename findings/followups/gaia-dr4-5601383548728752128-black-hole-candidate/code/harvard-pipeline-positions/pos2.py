from load import load
import pandas as pd,numpy as np
R=load();TG=5601383548728752128
def av(q):
    o=[]
    for c,s in(('dx','sx'),('dy','sy')):
        w=1/q[s]**2;m=np.average(q[c],weights=w)
        for _ in range(15):z=(q[c]-m)/q[s];ww=w/(1+(z/2)**2);m=np.average(q[c],weights=ww)
        o+=[m,1.1/np.sqrt(w.sum())]
    return o

R=R[(R.sx<1.6)&(R.sy<1.6)]
for nm,S in(() if __name__!="__main__" else (('a',['a']),('b,bi',['b','bi']),('mf',['mf']),('rb,am,ax,dsb,ac',['rb','am','ax','dsb','ac','dsy']))):
    for lo,hi in((1885,1912),(1912,1930),(1930,1955),(1955,1992)):
        q=R[R.series.isin(S)&R.yr.between(lo,hi)];t=q[q.src==TG]
        if len(t)<3:continue
        a=av(t);N=np.array([av(x) for s,x in q[(q.src!=TG)&~q.blend].groupby('src') if len(x)>=max(3,.5*len(t))]);sx,sy=[1.4826*np.median(abs(N[:,k]-np.median(N[:,k]))) for k in(0,2)]
        r=np.hypot(N[:,0]-np.median(N[:,0]),N[:,2]-np.median(N[:,2]));me=np.hypot(a[0],a[2]);print(f'{nm:16s} {t.yr.mean():.1f} plates {len(t):3d} east {1e3*a[0]:6.0f} north {1e3*a[2]:6.0f}; formal {1e3*a[1]:.0f}; {len(N)} neighbours scatter {1e3*sx:.0f}/{1e3*sy:.0f}, mean {1e3*N[:,0].mean():.0f}/{1e3*N[:,2].mean():.0f}; target {1e3*me:.0f}, farther neighbours {(r>=me).sum()}, max {1e3*r.max():.0f}')
