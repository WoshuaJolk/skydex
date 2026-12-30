# mass and period: affine-invariant sampler on the likelihood of orb.py, priors of the entry. run: mc.py free|tied
import sys,json,numpy as np, orb as O
from multiprocessing import Pool
MODE=sys.argv[1]; tied=MODE=='tied'; NW,NS=48,3000
def lp(q): return lnL_(q) if O.pri(q) else -np.inf
def lnL_(q):
    try: return O.lnL(q,tied)
    except np.linalg.LinAlgError: return -np.inf
def chain(seed):
    h=np.random.default_rng(seed); X=[]
    while len(X)<NW:       # wide start over the prior range
        q=np.array([h.uniform(1.,2.6),h.uniform(.2,2.2),h.uniform(0,.8),h.uniform(0,6.28),h.uniform(-1,1),h.uniform(0,6.28),h.uniform(0,6.28),h.uniform(-5,-2.5),h.uniform(1.8,2.8)]); 
        if np.isfinite(lp(q)): X.append(q)
    X=np.array(X); L=np.array([lp(q) for q in X]); out=[]; acc=0
    for s in range(NS):
        for a in (0,1):
            I=np.arange(a,NW,2); J=np.arange(1-a,NW,2)
            for i in I:
                if h.random()<.5: z=(1+h.random())**2/2; j=h.choice(J); q=X[j]+z*(X[i]-X[j]); lz=(8)*np.log(z)
                else: j,k=h.choice(J,2,replace=False); g=1. if h.random()<.1 else 2.38/np.sqrt(18)*h.uniform(.3,1.2); q=X[i]+g*(X[j]-X[k])+h.normal(0,1e-4,9); lz=0
                l=lp(q)
                if np.log(h.random())<l-L[i]+lz: X[i],L[i]=q,l; acc+=1
        if s>=NS//2 and s%10==0: out.append(np.c_[X,L])
    return np.concatenate(out),acc/NS/NW
if __name__=='__main__':
    with Pool(5) as p: R=p.map(chain,range(5))
    A=np.concatenate([r[0] for r in R]); P=10**A[:,0]; m=10**A[:,1]; np.save('mc_%s.npy'%MODE,A)
    f=lambda x:' '.join('%.2f'%z for z in np.percentile(x,[2.5,16,50,84,97.5]))
    print(MODE,'accept',np.round([r[1] for r in R],2)); print('period, years',f(P)); print('mass, Jupiters',f(m)); print('eccentricity',f(A[:,2])); print('below 13: %.3f'%(m<13).mean())
    for r in R: print('  chain: period %.0f mass %.2f best lnL %.2f'%(np.median(10**r[0][:,0]),np.median(10**r[0][:,1]),r[0][:,-1].max()))
