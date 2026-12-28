# plain Monte Carlo: fly N random orbits, count real hits, plus a smoothed estimate from near passes
from risk import *
def brute(o,N,b=4,t1=jd(2101),cap_r=6e4,seed=0,chunk=20000):
    rng=np.random.default_rng(seed); w,U=np.linalg.eigh(o.C/np.outer(*(np.sqrt(np.diag(o.C)),)*2)); L=np.sqrt(np.diag(o.C))[:,None]*U*np.sqrt(np.maximum(w,0)); hits=[]; near=[]
    for k in range(0,N,chunk):
        n=min(chunk,N-k); s,A=par2state(o,o.x0+rng.standard_normal((n,len(o.x0)))@L.T); r=run(s,o.t0,A,t1=t1,nth=1,thr=3e5,cap=n*60); r=r[(r['body']==b)&(r['t']<t1)]
        v=np.linalg.norm(r['v'],axis=1)/86400; vi=np.sqrt(np.maximum(v**2-2*MU[b]/r['dmin'],.01)); h=r['dmin']<RAD[b]; hits+=list(zip(r['t'][h],v[h])); bb=r['dmin']*v/vi; q=bb<cap_r; near+=list(zip(r['t'][q],(reff(b,vi[q])/cap_r)**2))
    return np.array(hits).reshape(-1,2),np.array(near).reshape(-1,2)
