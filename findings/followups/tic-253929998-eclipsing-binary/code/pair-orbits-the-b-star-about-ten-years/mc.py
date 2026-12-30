# posterior of the joint orbit: affine-invariant walkers written out by hand, wide start
import sys,json
import numpy as np, joint as J
from runs import mb
from multiprocessing import Pool
def lp(q):   # q: 8 orbit numbers + light share F
    P=np.exp(q[0])
    if not(3<P<100 and 0<=q[1]<.98 and .01<q[8]<.2 and -2<q[6]<4.1 and -2<q[7]<4.1): return -np.inf
    a,b=mb(q[:8],q[8]); 
    if a<=0 or b<=.3: return -np.inf
    r,p=J.solve(q[:8],'GEH',True)
    if p[4]<=0: return -np.inf
    # linear unknowns are integrated only at their best values; isotropic tilt; B star 4.0+-0.6
    return -.5*(r**2).sum()-.5*((a-4)/.6)**2+np.log(abs(np.sin(q[5]))+1e-9)-.5*((q[8]-.06)/.03)**2
def chain(a):
    seed,N,st=a; r=np.random.default_rng(seed); W=36; 
    x=np.array([np.r_[st[r.integers(len(st))]+r.normal(0,1,8)*[.03,.01,.01,.05,.05,.05,.03,.03],r.uniform(.02,.12)] for _ in range(W)]); l=np.array([lp(q) for q in x]); out=[]
    for i in np.where(l<l.max()-25)[0]: j=r.choice(np.where(l>l.max()-25)[0]); x[i]=x[j]+r.normal(0,1,9)*[.002,.001,.001,.01,.01,.01,.004,.004,.002]; l[i]=lp(x[i])
    for k in range(N):
        if k in(60,150,300):
            for i in np.where(l<l.max()-15)[0]: j=r.choice(np.where(l>l.max()-15)[0]); x[i]=x[j]+r.normal(0,1,9)*[.002,.001,.001,.01,.01,.01,.004,.004,.002]; l[i]=lp(x[i])
        for h in (0,1):
            I=np.arange(h*W//2,(h+1)*W//2); K=np.arange((1-h)*W//2,(2-h)*W//2)
            for i in I:
                if r.random()<.7: z=(1+r.random())**2/2; j=r.choice(K); y=x[j]+z*(x[i]-x[j]); c=8*np.log(z)
                else: j,m=r.choice(K,2,replace=False); y=x[i]+(1. if r.random()<.1 else .56)*(x[j]-x[m])+r.normal(0,1e-4,9); c=0
                n=lp(y)
                if np.log(r.random())<n-l[i]+c: x[i],l[i]=y,n
        if k>N//2 and k%5==0: out.append(np.c_[x,l])
    return np.concatenate(out)
if __name__=='__main__':
    N=int(sys.argv[1]); 
    from runs import job
    with Pool(9) as p:
        o=[x for _,x in p.map(job,[('s',u,4.,None,s,3) for u in('GEH','GE') for s in range(18)]) if x is not None and x[0]<75]
        st=[np.array(x[1:]) for x in o]; print('starts',len(st),sorted({(round(x[0],0),round(np.exp(x[1]),1)) for x in o}))
        R=p.map(chain,[(k,N,st) for k in range(9)],chunksize=1)
    q=np.array([np.percentile(np.exp(c[:,0]),[16,50,84]) for c in R]); print('period per chain\n',q.round(1))
    X=np.concatenate(R); print('stuck',(X[:,9]<X[:,9].max()-20).mean()); np.save('mc.npy',X); a,b=np.array([mb(z[:8],z[8]) for z in X]).T; P=np.exp(X[:,0]); Tp=2017.5+((X[:,2]*P+P/2)%P)-P/2
    Rr=(np.exp(X[:,6])+np.exp(X[:,7]))/(1-X[:,8]); inc=np.degrees(np.arccos(abs(np.cos(X[:,5]))))
    for n,v in dict(P=P,e=X[:,1],Tp=Tp,tilt=inc,MB=a,Mpair=b,a=Rr,peri=Rr*(1-X[:,1]),chi=X[:,9]).items(): print('%-6s'%n,np.percentile(v,[2.5,16,50,84,97.5]).round(2))
