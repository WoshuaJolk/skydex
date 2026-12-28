import json,multiprocessing as mp,sys
from tri import *
n=len(T)
def go(a):
    i,p=a;g=np.random.default_rng(i);t=time.time();f=lambda p:res(p);c0=np.sum(f(p)**2);best=(1e9,p);q=p.copy()
    while time.time()-t<45:
        try:
            r=least_squares(f,np.clip(q,lo+1e-9,hi-1e-9),bounds=(lo,hi),x_scale='jac',max_nfev=8,diff_step=1e-7);v=np.sum(r.fun**2)
            if v<best[0]:best=(v,r.x)
        except Exception as e:pass
        q=best[1]+SC*g.normal(size=13)*g.choice([0,.1,.3])
    r=f(best[1]);return c0,best[0],(r[:n]**2).sum(),abs(r[:n]*T.et.values).max(),best[1]
if __name__=='__main__':
    S=json.load(open('solutions.json'));J=[(i,np.array(s['p'])) for i,s in enumerate(S)][:9]
    with mp.Pool(5) as P_:
        for c0,c,t,m,p in P_.imap(go,J):print('start %.0f fit %.0f P2 %.1f mass %.2f e %.2f times chi2 %.0f worst %.2f min'%(c0,c,p[7],p[6],np.hypot(p[8],p[9]),t,m),flush=True)
