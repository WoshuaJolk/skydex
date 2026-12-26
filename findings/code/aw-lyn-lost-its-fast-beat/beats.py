import numpy as np
TP=2*np.pi; yr=lambda t:2000+(t-51544.5)/365.25
def design(t,g,f0,f1,K0,K1,mix):
    ng=g.max()+1; c=[(g==i).astype(float) for i in range(ng)]; F=[k*f0 for k in range(1,K0+1)]+[k*f1 for k in range(1,K1+1)]+([f0+f1,f1-f0] if mix else [])
    for f in F: c+=[np.cos(TP*f*t),np.sin(TP*f*t)]
    return np.array(c).T,ng
def solve(t,y,e,g,f0,f1,K0,K1,mix):
    A,ng=design(t,g,f0,f1,K0,K1,mix); q,*_=np.linalg.lstsq(A/e[:,None],y/e,rcond=1e-9); r=y-A@q; return q,ng,r,A
chi=lambda r,e: float(((r/e)**2).sum())
def fit(t,y,e,g,P0,P1,w0=.0015,w1=.0025,clip=4.5,K=None):
    """both beats together; frequencies free within the fractions w0, w1. returns dict; swing = full height of the main sine of the beat"""
    g=np.unique(g,return_inverse=True)[1]; tm=t.mean(); t=t-tm; n=len(t); K0,K1,mix=K or ((6,2,True) if n>300 else (5,2,True) if n>120 else (4,1,True) if n>70 else (3,1,False)); f0,f1=1/P0,1/P1; T=max(np.ptp(t),20); k=np.ones(n,bool)
    for it in range(4):
        for which in (0,1):
            st=.1/T; w,fc=((w0,1/P0),(w1,1/P1))[which]; G=fc+np.arange(-np.ceil(w*fc/st),np.ceil(w*fc/st)+1)*st; G=G[abs(G-fc)<=w*fc]
            if len(G)<2: continue
            b=min((chi(solve(t[k],y[k],e[k],g[k],*((f,f1) if which==0 else (f0,f)),K0,K1,mix)[2],e[k]),f) for f in G)[1]
            if which==0: f0=b
            else: f1=b
        q,ng,_,_=solve(t[k],y[k],e[k],g[k],f0,f1,K0,K1,mix); A,_=design(t,g,f0,f1,K0,K1,mix); r=y-A@q; s=1.4826*np.median(abs(r[k])); k2=abs(r)<clip*np.sqrt(s*s+e*e)
        if it>1 and (k2==k).all(): break
        k=k2
    q,ng,r,A=solve(t[k],y[k],e[k],g[k],f0,f1,K0,K1,mix); C=np.linalg.pinv((A/e[k][:,None]).T@(A/e[k][:,None])); sc=max(chi(r,e[k])/max(k.sum()-A.shape[1]-2,1),1); i0=ng; i1=ng+2*K0; a=lambda i:2*float(np.hypot(q[i],q[i+1])); er=lambda i:2*float(np.sqrt(sc*(C[i,i]+C[i+1,i+1])/2))
    return dict(n=int(k.sum()),t0=float(yr(t.min()+tm)),t1=float(yr(t.max()+tm)),P0=1/f0,P1=1/f1,slow=a(i0),eslow=er(i0),fast=a(i1),efast=er(i1),sd=float(r.std()),K=(K0,K1,mix),keep=k,f0=f0,f1=f1)
def wrong(t,y,e,g,R,N=100,seed=1):
    """same data and terms, the fast beat put at N wrong frequencies 0.03 to 0.6 per day away, clear of side waves and one-day repeats of either beat"""
    rng=np.random.default_rng(seed); k=R['keep']; g=np.unique(g[k],return_inverse=True)[1]; t=t[k]-t[k].mean(); y=y[k]; e=e[k]; f0,f1=R['f0'],R['f1']; bad=[a+d for a in (f0,2*f0,3*f0,f1,f0+f1,f1-f0,2*f1-f0,2*f1,2*f0-f1+0) for d in (-3,-2,-1,0,1,2,3)]; bad+=[-b for b in bad]; out=[]
    i=0
    while len(out)<N and i<N*50:
        i+=1; f=f1+rng.choice([-1,1])*rng.uniform(.03,.6)
        if min(abs(f-b) for b in bad)<.012: continue
        q,ng,r,A=solve(t,y,e,g,f0,f,*R['K']); C=np.linalg.pinv((A/e[:,None]).T@(A/e[:,None])); j=ng+2*R['K'][0]; s=np.sqrt((C[j,j]+C[j+1,j+1])/2)
        out.append((2*np.hypot(q[j],q[j+1]),s))
    a=np.array(out); a=a[a[:,1]<2.5*np.median(a[:,1])]; return float(np.median(a[:,0])),float(np.percentile(a[:,0],99))
def seasons(t):
    d=np.sort(t%365.25); g=np.diff(np.r_[d,d[0]+365.25]); i=g.argmax(); cut=d[i]+g[i]/2; return np.floor((t-cut)/365.25).astype(int)
def show(lab,R,w): print(f"{lab} {R['t0']:.2f}-{R['t1']:.2f} n {R['n']:4d} | slow {R['P0']:.5f} d {R['slow']:.3f} +- {R['eslow']:.3f} | fast {R['P1']:.5f} d {R['fast']:.3f} +- {R['efast']:.3f} | wrong places median {w[0]:.3f} 99% {w[1]:.3f} | fast/slow {R['fast']/R['slow']:.3f} left {R['sd']:.3f}",flush=True)
