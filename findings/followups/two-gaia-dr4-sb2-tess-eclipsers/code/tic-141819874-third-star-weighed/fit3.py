from orb3 import *
from scipy.optimize import minimize
import sys
from multiprocessing import Pool
def opt(a,Yd=None,use=None):
    n,p0,free,sc=a;p0=np.array(p0,float);free=np.array(free)
    def f(q):
        p=p0.copy();p[free]=q*np.array(sc)+p0[free]
        if p[5]<0 or p[6]<0 or p[5]+p[6]>.95 or p[4]<0 or p[4]>12:return 1e9
        return like(p,Yd=Yd,use=use)
    z=np.zeros(len(free));S=np.vstack([z,np.eye(len(free))]);r=minimize(f,z,method='Nelder-Mead',options=dict(maxfev=700,maxiter=700,initial_simplex=S,xatol=.01,fatol=.05,adaptive=True));p=p0.copy();p[free]=r.x*np.array(sc)+p0[free];return n,r.fun,p,r.nfev
g=[*[G['P'],G['e']*np.cos(G['w']),G['e']*np.sin(G['w']),G['tp']]]
J=[('two stars, no third',[80,78,-16,0,0,.5,0],[0,1,2,5],[2,2,1,.05]),
('two stars, pair swings, dark third',[80,78,-16,17,0,.5,0],[0,1,2,3,5],[2,2,1,2,.05])]+[('three stars, start K3/Kpair %.1f'%r,[80,78,-16,17,r,.42,.16],[0,1,2,3,4,5,6],[2,2,1,2,.4,.05,.05]) for r in(1,1.8,3,5)]+[('three stars, outer orbit free',[80,78,-16,17,1.8,.42,.16]+g,list(range(11)),[2,2,1,2,.4,.05,.05,1.5,.05,.05,8])]
if __name__=='__main__':
    import time;t=time.time();like(np.array(J[2][1],float));print('one fit %.3f s'%(time.time()-t),flush=True)
    with Pool(7) as pool:
        for n,q,p,k in pool.imap(opt,J):print('%-36s %.1f'%(n,q),k,p.round(3),'masses',np.round(masses(p),3) if p[4]>0 else '','visit chi2 %.3f'%like(p,out=True)[2].mean(),flush=True)
