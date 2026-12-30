# Gaia half: how often does a star with no planet, or with only a slow bend, give an orbit as good as LP 768-113? circular orbits, 700 to 4000 days
import numpy as np
from red import load
from orbit import base
from concurrent.futures import ProcessPoolExecutor
d,_=load(); t=d['t']; S,C=np.sin(d['psi']),np.cos(d['psi']); sj=np.hypot(d['s'],.035); W=1/sj; B={k:base(d,k)*W[:,None] for k in(1,2,3)}; PG=1/np.linspace(365.25/4000,365.25/700,60)
QO=[]
for P in PG:
    c,s=np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P); QO.append(np.linalg.qr(np.c_[B[1],np.c_[S*c,S*s,C*c,C*s]*W[:,None]])[0])
QB={k:np.linalg.qr(B[k])[0] for k in B}; chi=lambda Q,Y:(Y*Y).sum(-1)-((Y@Q)**2).sum(-1)
def gains(Y): o=np.min([chi(Q,Y) for Q in QO],0); return np.array([chi(QB[k],Y)-o for k in(1,2,3)])
y=d['y']*W; g=gains(y); c=[chi(QO[i],y) for i in range(len(PG))]; print('star: best period %.0f d, chi2 %.1f for 60 visits; gain over line %.1f, bend %.1f, bend with change %.1f'%(PG[np.argmin(c)]*365.25,min(c),*g))
rng=np.random.default_rng(1)
for k,nm in((1,'straight line'),(2,'bend'),(3,'bend with change')):
    m=QB[k]@(QB[k].T@y); Y=m+rng.normal(size=(20000,len(y))); G=gains(Y); print('simulated %-17s: gain over that model, 95%% %.1f, highest %.1f of 20000; star %.1f; as good: %d'%(nm,np.percentile(G[k-1],95),G[k-1].max(),g[k-1],(G[k-1]>=g[k-1]).sum()))
