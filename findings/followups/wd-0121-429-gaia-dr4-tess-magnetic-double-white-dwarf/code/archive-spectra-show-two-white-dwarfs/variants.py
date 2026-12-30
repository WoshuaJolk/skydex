"""Speeds of both stars with many starting points and several line shapes (one narrow, one broad core). Clock held at Gaia's or free."""
import sys,numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import least_squares
from two import Q,N,PH,COR,E
Q={k:Q[k] for k in Q.files}; X=Q['X']; G=lambda x,s:np.exp(-.5*(x/s)**2); Lz=lambda x,s:1/(1+(x/s)**2)
def solve(a):
    nights,core,wide,clock,W,K=a
    k=abs(X)<W; x=X[k]; Y={n:Q[n][0][k] for n in N}; ph=np.array([PH[N.index(m)] for m in nights]); so=np.array([('Nov' in m) for m in nights]); c_=G if core=='gauss' else Lz
    def model(p):
        o=[]
        for i,m in enumerate(nights):
            c=np.cos(2*np.pi*(ph[i]+p[4]*clock)); vA=p[0]+p[1]*c+p[5]*so[i]; vB=p[2]-p[3]*c+p[5]*so[i]
            w=p[10]/2*(G(x-vA,p[12])+G(x-vB,p[12])) if wide=='shared' else p[10]*G(x-vA,p[12])+p[11]*G(x-vB,p[13])
            t=1-(p[6]*c_(x-vA,p[8])+p[7]*c_(x-vB,p[9])+w); A=np.c_[t,t*x/W,t*(x/W)**2]; o.append((A@np.linalg.lstsq(A,Y[m],rcond=None)[0]-Y[m])/E[m]/np.sqrt(COR[m]))
        return o
    lo=[-300,-10,-300,-10,-.12,-100,0,0,25,25,0,0,200,200];hi=[300,250,300,250,.12,130,.4,.4,110,350,.3,.3,1500,1500]
    rng=np.random.default_rng(5); R=[]
    for j in range(14):
        p0=[rng.uniform(-150,-50),rng.uniform(5,90),rng.uniform(-120,20),rng.uniform(5,90),rng.uniform(-.03,.03),45 if so.any() else 0,.07,.07,rng.uniform(50,100),rng.uniform(70,250),.05,.05,400,400]
        if K is not None: lo[1],hi[1]=K-.01,K+.01; p0[1]=K
        try: r=least_squares(lambda p:np.concatenate(model(p)),p0,bounds=(lo,hi),x_scale=[30,30,30,30,.03,30,.03,.03,30,30,.03,.03,200,200],max_nfev=60); R.append((2*r.cost,r.x,r))
        except Exception: pass
    R.sort(key=lambda q:q[0]); c,p,r=R[0]
    return a,c,p,[float((q**2).sum()) for q in model(p)],[(round(q[0]),round(q[1][1]),round(q[1][3])) for q in R[:6]],np.sqrt(np.diag(np.linalg.pinv(r.jac.T@r.jac)))
if __name__=='__main__':
    jobs=[(tuple(n),c,w,cl,W,None) for n in(N[:3],N) for c in('gauss','lorentz') for w in('shared','own') for cl in(0,1) for W in(1200,)]
    with ProcessPoolExecutor(8) as ex:
        for a,c,p,cc,alt,e in ex.map(solve,jobs): print(f"{'VLT ' if len(a[0])==3 else 'all5'} {a[1]:7s} wide {a[2]:6s} clock {'free' if a[3] else 'Gaia'}: chi2 {c:4.0f} | narrow K {p[1]:5.1f}±{e[1]:.1f} mean {p[0]:6.1f} width {p[8]:3.0f} depth {p[6]:.3f} | broad K {p[3]:5.1f}±{e[3]:.1f} mean {p[2]:6.1f} width {p[9]:3.0f} depth {p[7]:.3f} | sum {p[1]+p[3]:.0f}, shift {p[4]*a[3]:+.3f}; other minima (chi2,K,K) {alt[1:]}",flush=True)
