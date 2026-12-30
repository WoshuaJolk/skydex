# does the "node" test need the speeds to agree with the sky?  run: node.py entry|own
import json,numpy as np, prof as F
from multiprocessing import Pool
D={(a,b):(c,q) for a,b,c,q in json.load(open('prof2_%s.json'%F.SET))}; v0=F.v.copy()
def fit(a):
    P,seed,mode=a; g=np.random.default_rng(100+seed); F.v=v0.copy()
    if mode=='reversed': F.v=-v0
    if mode=='shuffled':
        for k in F.eras: i=np.where(F.ins==k)[0]; F.v[i]=v0[i][g.permutation(len(i))]
    q0=np.array(D[P,.75][1]); q1=q0.copy(); q1[3]+=np.pi; q1[4]+=np.pi
    r=F.pol((P,.75,[q0,q1])); q=np.array(r[4]); f=q.copy(); f[4]+=np.pi; return P,mode,r[3],(F.res(f)**2).sum()
if __name__=='__main__':
    js=[(P,0,m) for P in(13,16,20,32) for m in('real','reversed')]+[(P,s,'shuffled') for P in(16,) for s in range(40)]
    with Pool(9) as p: o=p.map(fit,js,chunksize=1)
    for r in o[:8]: print('P %d speeds %-9s best chi2 %.1f, node turned by 180 deg: worse by %.1f'%(r[0],r[1],r[2],r[3]-r[2]))
    d=np.array([r[3]-r[2] for r in o[8:]]); print('40 shuffles of the speeds, P 16: node turned is worse by',np.percentile(d,[0,16,50,84,100]).round(1))
