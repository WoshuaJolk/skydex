# what a real planet would score: records of quiet peers, scaled so that noise is 6.2 m/s, plus one orbit of the Gaia set with the entry's node
from peers2 import *
SKIP=set(l.strip() for l in open('skip.txt')) if __import__('os').path.exists('skip.txt') else set()
def job3(a):
    n,sd=a; rng=np.random.default_rng(sd); d=np.array(sorted(D[n])); k=abs(d[:,1]-np.median(d[:,1]))<6*max(1.4826*np.median(abs(d[:,1]-np.median(d[:,1]))),1); d=d[k]; best=None
    L=[]
    for lag in np.arange(-1500,1501,15):
        p=pick2(d[:,0]+lag); m=(d[p,0]+lag<2457800).sum()
        if len(p)>=17 and m>=6: L.append((lag,p))
    if not L: return None
    lag,p=L[rng.integers(len(L))]; t,v,s=d[p,0]+lag,d[p,1],d[p,2]; v=(v-v.mean())*6.2/v.std(ddof=1)*rng.choice([-1,1]); i=rng.choice(np.where(NODE)[0]); a=test(t,v+curves(t,Q[i:i+1])[0][0],s); b=test(t,v,s); return a[0],a[1],b[0],b[1]
if __name__=='__main__':
    N=sorted({r['star'] for r in csv.DictReader(open('peers2.csv'))}-SKIP)
    with ProcessPoolExecutor(9) as ex: W=np.array([w for w in ex.map(job3,[(n,s) for n in N for s in range(5)]) if w])
    print('stars',len(N),'planted',len(W),'| odds >= 4.6: %.2f, node >= 6.4: %.2f, both %.2f, node right (>0) %.2f | medians %.1f %.1f'%((W[:,0]>=4.6).mean(),(W[:,1]>=6.37).mean(),((W[:,0]>=4.6)&(W[:,1]>=6.37)).mean(),(W[:,1]>0).mean(),*np.median(W[:,:2],0)),'| same records without the planet: both %.3f'%((W[:,2]>=4.6)&(W[:,3]>=6.37)).mean())
