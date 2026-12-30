# joint.py variants, 9 processes: more starts, no mass limit, light share of the pair, and wrong clocks
import sys,itertools,json,time
import numpy as np, joint as J
from multiprocessing import Pool
F=0.05
def mb(q,F=F):
    a,b=np.exp(q[6]),np.exp(q[7]); R=(a+b)/(1-F); mu=1-b/R; M=R**3/np.exp(2*q[0]); return M*(1-mu),M*mu
J.massterm=lambda q:mb(q)[0]
base=J.oc.copy(); ep=np.array([0,0,1,1,2,2,3,3,3,3,4,4])   # five separate dates (95+96 are one)
val=[base[ep==k].mean() for k in range(5)]
def job(a):
    name,use,m,perm,seed,n=a
    if perm is not None: J.oc=base+np.array([val[perm[k]]-val[k] for k in ep])
    else: J.oc=base
    o=J.run(use,n,seed,m); o.sort(key=lambda x:x[0]); return name,(o[0] if o else None)
if __name__=='__main__':
    mode=sys.argv[1]; T=time.time()
    if mode=='main': jobs=[(f'{u} MB={m}',u,m,None,s,3) for u,m in (('GEH',4.),('GEH',None),('GE',4.),('GH',4.)) for s in range(27)]
    else:
        P=[p for p in itertools.permutations(range(5)) if p!=(0,1,2,3,4)]; r=np.random.default_rng(1); P=[P[i] for i in r.permutation(len(P))[:int(sys.argv[2])]]
        jobs=[('perm '+''.join(map(str,p)),'GEH',4.,p,s,3) for p in P for s in range(5)]
    R={}
    with Pool(9) as p:
        for n,o in p.imap_unordered(job,jobs):
            if o is not None: R.setdefault(n,[]).append(o)
    out={}
    for n,v in R.items():
        v.sort(key=lambda x:x[0]); x=v[0]; q=np.array(x[1:]); a,b=mb(q); P=np.exp(q[0]); out[n]=dict(chi2=x[0],q=list(map(float,q)))
        r,p=J.solve(q,'GEH',True)
        print('%-14s chi2 %.1f  P %.1f e %.2f Tp %.2f i %.0f MB %.1f Mpair %.1f plx %.3f  next:'%(n,x[0],P,q[1],2017.5+((q[2]*P+P/2)%P)-P/2,np.degrees(q[5])%180,a,b,p[4]),[round(z[0],1) for z in v[1:4]])
    json.dump(out,open(f'runs_{mode}.json','w'),indent=1,default=float); print('%.0f s'%(time.time()-T))
