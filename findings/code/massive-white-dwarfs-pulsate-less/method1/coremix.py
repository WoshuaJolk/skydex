"""coremix.py: share of stars with a hidden field in a GROUP, from the summed likelihood (single DESI spectra are too noisy: planted 200 kG found in 13% only). For each star L(B) from the triplet fit;
group likelihood prod[(1-p) L(0) + p <L(B)>], B log-uniform 50-1000 kG. Groups by Gaia strength are formed only here."""
import numpy as np,pandas as pd,pickle; from core import *
O=pd.read_csv(H+'core.csv').set_index('source_id'); d=pd.read_parquet(H+'deep/work2.parquet').set_index('source_id'); T['ag']=d.ag.reindex(T.index); T['lz']=d.lz.reindex(T.index); sig=.85
Bg=DEL/2.01e-2; use=(Bg>=50)&(Bg<=1000); wB=np.gradient(np.log(np.where(Bg>0,Bg,1)))[use]; wB/=wB.sum()
def curve(w,f,n,**k): c,v,dp,nn=fit(w,f,n,sig,**k); s=max(c.min()/(nn-7),1); return -.5*(c-c.min())/s
def share(Ls):
    L=np.array(Ls); l0=np.exp(L[:,0]); l1=(np.exp(L[:,use])*wB).sum(1); P=np.linspace(0,1,201); ll=np.array([np.log((1-p)*l0+p*l1+1e-300).sum() for p in P]); pr=np.exp(ll-ll.max()); pr/=pr.sum(); cs=np.cumsum(pr); return P[ll.argmax()],P[np.searchsorted(cs,.16)],P[np.searchsorted(cs,.84)],P[np.searchsorted(cs,.95)],ll.max()-ll[0]
X={i:coadd(S) for i,S in D.items() if len(S) and i in T.index}; C={i:curve(*X[i]) for i in X}; pickle.dump(C,open(H+'core_curves.pkl','wb')); da=T.desi_type.eq('DA')&T.index.isin(list(X))
xin=T.x.between(-.1,1.1); M7=T.mass_H>=.70; M9=T.mass_H>=.90
G={'normal mass, all':da&(T.grp=='normal'),'massive, all DA':da&M7,'massive outside the strip':da&M7&~xin,'massive in strip, quiet (a<6)':da&M7&xin&(T.ag<6),'massive in strip, varying (a>=6, lnz>2)':da&M7&xin&(T.ag>=6)&(T.lz>2),'massive 0.70-0.95 in strip quiet':da&M7&(T.mass_H<.95)&xin&(T.ag<6),'known magnetic (DAH)':T.desi_type.eq('DAH')&T.index.isin(list(X))}
for k,q in G.items(): ids=[i for i in T.index[q]]; s=share([C[i] for i in ids]); print(f'{k:42s} n {len(ids):3d}  share with hidden field {s[0]:.2f} (68% {s[1]:.2f}-{s[2]:.2f}, 95% upper {s[3]:.2f}), gain in lnL {s[4]:.1f}')
rng=np.random.default_rng(5); nm=[i for i in T.index[G['normal mass, all']]]
def plant(i,Bk):
    w,f,n=X[i]; b,vv,dp,_=fit(w,f,n,sig,DELs=np.array([0.])); v=vv[0]; y=w-L0*(1+v/299792.458); k=(np.abs(y)<32)&(n>0); Y=y[k]; g=lambda q:np.exp(-.5*(q/sig)**2); A=np.c_[np.ones(k.sum()),Y,Y*Y,1/(1+(Y/7)**2),1/(1+(Y/18)**2),-g(Y)]; W=np.sqrt(n[k]); x,*_=np.linalg.lstsq(A*W[:,None],f[k]*W,rcond=None); de=Bk*2.01e-2; f2=f.copy(); f2[k]=f[k]+x[-1]*g(Y)-x[-1]*(g(Y)+g(Y-de)+g(Y+de))/3; return curve(w,f2,n)
for Bk in (60,100,200,400):
    P_={i:plant(i,Bk) for i in nm[:60]}
    for frac in (.5,): 
        r=[share([P_[i] if j<frac*24 else C[i] for j,i in enumerate(rng.permutation(nm[:60])[:24])])[0:5] for _ in range(20)]; r=np.array(r); print(f'planted {Bk} kG in half of 24 comparison stars: share found {np.median(r[:,0]):.2f} (16-84% {np.percentile(r[:,0],16):.2f}-{np.percentile(r[:,0],84):.2f}), median gain {np.median(r[:,4]):.1f}')
r=np.array([share([C[i] for i in rng.permutation(nm)[:24]])[0:5] for _ in range(40)]); print(f'nothing planted, 24 comparison stars: share {np.median(r[:,0]):.2f} (up to {r[:,0].max():.2f}), gain median {np.median(r[:,4]):.1f} max {r[:,4].max():.1f}')
