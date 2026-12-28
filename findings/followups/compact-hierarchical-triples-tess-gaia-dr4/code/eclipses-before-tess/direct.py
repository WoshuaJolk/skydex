"""Eclipses of TIC 93124397 in ASAS-3 without a three-body model."""
from model import *;
a=asas3();a['yr']=2000+(a.t-2451544.5)/365.25;rng=np.random.default_rng(1)
t,m=a.t.values-2453500,a.dm.clip(-.3,1).values;e=.068
def scan(M,per,w=.025):
    """M: brightness series (k,n). Best S/N of a box of width w at any phase, per series and period"""
    M=np.atleast_2d(M);out=np.empty((len(M),len(per)));n=M.shape[1];i=np.arange(n)
    for q,P in enumerate(per):
        x=(t/P)%1;o=np.argsort(x);p=x[o];j=np.searchsorted(np.r_[p,p+1],p+w);y=M[:,o];c=np.cumsum(np.c_[np.zeros(len(M)),y,y],axis=1)
        out[:,q]=((c[:,j]-c[:,i])/np.sqrt(j-i)).max(1)/e
    return out
per=1/np.arange(1/40,1/2,.3*.025/3200);M=np.array([m]+[rng.permutation(m) for _ in range(10)]);M-=np.median(m)
import multiprocessing as mp
with mp.Pool(4) as po:s=np.concatenate(po.starmap(scan,[(M,x) for x in np.array_split(per,40)]),axis=1)
k=np.argsort(-s[0]);print('ASAS-3 alone, %d periods from 2 to 40 d'%len(per));print('best period %.4f d, S/N %.1f'%(per[k[0]],s[0].max()))
r=per/per[k[0]];far=np.ones(len(per),bool)
for q in(1/3,.5,2/3,1,1.5,2,3,4,5):far&=abs(r/q-1)>.004
print('best unrelated period: S/N %.1f'%s[0][far].max());print('ten shuffled copies: best S/N',np.round(s[1:].max(1),1))
