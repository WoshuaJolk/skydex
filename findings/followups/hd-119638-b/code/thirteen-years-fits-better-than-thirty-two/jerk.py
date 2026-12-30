# how sure is the change of bend in Gaia, and which visits carry it?
import sys,numpy as np, prof as F
for nm in('own','entry'):
    if nm=='entry': 
        import csv; d=F.entry(list(csv.DictReader(open('entry_gaia_transit_astrometry.csv'))))
    else: d=F.d
    S,C,t=np.sin(d['psi']),np.cos(d['psi']),d['t']
    for fl in(0,.02,.03,.05):
        s=np.hypot(d['s'],fl); X=[np.c_[S,C,S*t,C*t,d['f']]]; X+= [np.c_[X[0],S*t**2,C*t**2]]; X+=[np.c_[X[1],S*t**3,C*t**3]]
        Q=[np.linalg.qr(x/s[:,None])[0] for x in X]; y=d['y']/s; c=[((y-q@(q.T@y))**2).sum() for q in Q]; print(nm,len(t),'floor',fl,'chi2 straight %.1f bend %.1f change of bend %.1f'%tuple(c),end=' ')
        r=y-Q[0]@(Q[0].T@y); g=np.random.default_rng(1); sh=np.array([(lambda z:[((z-Q[0]@(Q[0].T@z))**2).sum()-((z-q@(q.T@z))**2).sum() for q in Q[1:]])(r[g.permutation(len(r))]) for _ in range(20000)]); print('| shuffles as good: bend %.2f%%, change of bend %.2f%%'%(100*(sh[:,0]>=c[0]-c[1]).mean(),100*(sh[:,1]>=c[0]-c[2]).mean()))
        if fl==.03:
            L=[]
            for i in range(len(t)):
                k=np.arange(len(t))!=i; cc=[]
                for x in(X[0],X[2]): A=x[k]/s[k][:,None]; cc.append(((y[k]-A@np.linalg.lstsq(A,y[k],rcond=None)[0])**2).sum())
                L.append((cc[0]-cc[1],t[i]+2017.5))
            L.sort(); print('   gain without one visit: smallest',[(round(a,1),round(b,2)) for a,b in L[:4]],'of',round(c[0]-c[2],1))
