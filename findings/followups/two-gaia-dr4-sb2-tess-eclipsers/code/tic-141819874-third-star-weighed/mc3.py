"""Fakes: spectra built from the solution (or with star 3 missing), real noise level; refit"""
from prof import *
import sys
bq=np.array([81.238,81.111,-15.939,.753,.403,.167]);bp=tied(bq);Q,S,VC=like(bp,out=True)
def build(p,s,seed):
    g=np.random.default_rng(seed);v=vels(p);L=(1-p[5]-p[6],p[5],p[6]);y=np.zeros_like(Y)
    for k in range(len(T)):
        for j in range(3):i,f=lin(v[j][k]);i=np.clip(i,0,N-2);y[k]+=L[j]*(s[i]*(1-f)+s[i+1]*f)
    return np.where(OK,y+g.standard_normal(Y.shape)*np.where(OK,E0,0)*np.sqrt(VC)[:,None],0)
p2=np.array([83.98,75.03,-15.363,9.408,0,.517,0])
def two(Yd):return opt(('',p2,[0,1,2,3,5],[2,2,1,2,.05]),Yd=Yd)[1]
def three(Yd):return opt(('',bp,[0,1,2,3,4,5,6],[2,2,1,2,.4,.05,.05]),Yd=Yd)[1]
def job(a):
    k,s=a
    if k=='full':return a,optt(('',bq,list(range(6)),[2,2,1,.08,.05,.05]),Yd=build(bp,S,s))[2]
    Yd=build(p2,like(p2,out=True)[1],1000+s);return a,two(Yd)-three(Yd)
if __name__=='__main__':
    with Pool(5) as p:R=p.map(job,[(sys.argv[1],s) for s in (range(20) if len(sys.argv)<3 else range(int(sys.argv[2]),int(sys.argv[2])+9))],1)
    if sys.argv[1]=='full':A=np.array([r[1] for r in R]);M=np.array([[*masses(tied(q))[:2],q[3],tied(q)[3],q[5]] for q in A]);print('input',np.round([*masses(bp)[:2],bq[3],bp[3],bq[5]],3));print('fakes mean',M.mean(0).round(3),'spread',M.std(0,ddof=1).round(3))
    else:print('no third star in the fakes: gain of adding one',np.sort([r[1] for r in R]).round(1))
