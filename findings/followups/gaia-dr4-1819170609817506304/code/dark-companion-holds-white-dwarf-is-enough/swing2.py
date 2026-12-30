"""Size K of the speed swing from all spectra at once. One smooth rest spectrum (a cubic spline) is fitted to the untouched pixels of all visits, each at its own speed K*h(t).
No pixel is resampled, so the noise is the same for every K. Orbit shape h(t) from the raw Gaia passes alone."""
import sys,numpy as np,jf
from multiprocessing import Pool
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix
from scipy.linalg import cho_factor,cho_solve
from spec import load,prep,CK
from swing import skyfit,shape
KN={'one':14.,'two':14.,'three':14.,'tyc':30.,'leo':12.}      # km/s between the knots of the spline: finer than the lines
def basis(x,lo,hi,dk):
    n=int((hi-lo)/dk);kn=np.r_[[lo]*3,np.linspace(lo,hi,n+1),[hi]*3];return BSpline.design_matrix(np.clip(x,lo,hi-1e-12),kn,3)
def setup(x,F,E,n,vmax):
    return dict(x=x,F=F,W=1/E,lo=x[0]-vmax/CK,hi=x[-1]+vmax/CK,dk=KN[n]/CK)
def cost(S,s,idx=None,out=False,cont=None):
    x,F,W=S['x'],S['F'],S['W'];idx=range(len(F)) if idx is None else idx;z=(x-x.mean())/(x[-1]-x[0])*2;N=0;b=0;yy=0;Bs=[]
    C=np.ones_like(F) if cont is None else cont
    for i in idx:
        B=basis(x-s[i]/CK,S['lo'],S['hi'],S['dk']);D=B.multiply((W[i]*C[i])[:,None]).tocsr();y=F[i]*W[i];N=N+(D.T@D);b=b+D.T@y;yy+=y@y;Bs.append(D)
    N=N.toarray();N[np.diag_indices(len(N))]+=1e-3;c=cho_solve(cho_factor(N),b);m=yy-b@c
    return (m,c,Bs) if out else m
def conts(S,s):       # smooth level of each visit against the common spectrum
    x=S['x'];z=(x-x.mean())/(x[-1]-x[0])*2;C=np.ones_like(S['F'])
    for _ in range(3):
        m,c,Bs=cost(S,s,out=True,cont=C)
        for i in range(len(C)):
            t=(Bs[i]@c)/(S['W'][i]*C[i]);A=np.array([t,t*z,t*z*z]).T*S['W'][i][:,None];p=np.linalg.lstsq(A,S['F'][i]*S['W'][i],rcond=None)[0];C[i]=p[0]+p[1]*z+p[2]*z*z
        C/=C.mean(0)
    return C
def par(K,c):
    c=np.asarray(c);j=int(np.clip(c.argmin(),2,len(K)-3));p=np.polyfit(K[j-2:j+3]-K[j],c[j-2:j+3],2);return K[j]-p[1]/2/p[0],1/np.sqrt(abs(p[0]))
def scan(S,h,Ks,idx=None,C=None):return np.array([cost(S,K*h,idx,cont=C) for K in Ks])
def job(a):
    kind,S,h,Ks,C,arg=a
    if kind=='idx':return par(Ks,scan(S,h,Ks,arg,C))[0]
    if kind=='hh':return par(Ks,scan(S,arg,Ks,None,C))[0]
    K,seed,c,ns,jit=arg;r=np.random.default_rng(seed);S=dict(S);F=[]
    for i in range(len(h)):
        t=(basis(S['x']-(K*h[i]+r.normal(0,jit))/CK,S['lo'],S['hi'],S['dk'])@c)*C[i];F.append(t+r.normal(0,1,len(t))*ns/S['W'][i])
    S['F']=np.array(F);return par(Ks,scan(S,h,Ks,None,C))[0]
if __name__=='__main__':
    n=sys.argv[1];drop=[int(i) for i in sys.argv[2:]];Ks={'tyc':np.arange(-6,18.1,1.5),'leo':np.arange(20,80.1,4.)}[n];d,q,Ksky=skyfit(n);t,v,ev,lam,F,E=load(n);x,F,E=prep(lam,F,E);h=shape(q,t);k=np.isfinite(v)&~np.isin(np.arange(len(t)),drop)
    if n=='leo':w=1/ev**2;c=np.polyfit(h[k],v[k],1,w=1/ev[k]);k&=abs(v-np.polyval(c,h))<60
    F,E,h,t,v,ev=F[k],E[k],h[k],t[k],v[k],ev[k];S=setup(x,F,E,n,120.);A=np.c_[np.ones(len(h)),h]/ev[:,None];co=np.linalg.inv(A.T@A);p=co@A.T@(v/ev);print('=====',n,'visits',len(h),'| K if dark %.2f | Gaia speed table K %.2f +- %.2f, chi2 %.1f/%d'%(Ksky,p[1],co[1,1]**.5,np.sum((v/ev-A@p)**2),len(h)-2),flush=True)
    C=conts(S,p[1]*h);c=scan(S,h,Ks,None,C);K0,e0=par(Ks,c);C=conts(S,K0*h);c=scan(S,h,Ks,None,C);K0,e0=par(Ks,c);m,co_,Bs=cost(S,K0*h,out=True,cont=C);npx=np.sum(E<100)-len(co_);print('  spectra: K %.2f +- %.2f, chi2/pixel %.2f, flat orbit costs %.1f, dark costs %.1f'%(K0,e0,m/npx,np.interp(0,Ks,c)-c.min(),np.interp(Ksky,Ks,c)-c.min()),'| curve',(c-c.min()).round(1).tolist(),flush=True)
    r=np.random.default_rng(1);hs=[r.permutation(h) for _ in range(40)];L=len(h);J=[('idx',S,h,Ks,C,r.integers(0,L,L)) for _ in range(120)]+[('idx',S,h,Ks,C,i) for i in(np.arange(0,L,2),np.arange(1,L,2),np.arange(L//2),np.arange(L//2,L))]+[('hh',S,h,Ks,C,x_) for x_ in hs]
    PL={'tyc':(Ksky,5.43),'leo':(44.,50.)}[n];J+=[('pl',S,h,Ks,C,(K,s,co_,np.sqrt(m/npx),0.)) for K in PL for s in range(40)]
    with Pool(8) as pp:Z=np.array(pp.map(job,J,chunksize=4))
    print('  redrawn visits: scatter %.2f'%Z[:120].std(),'| even, odd visits %.2f %.2f; first, second half %.2f %.2f'%tuple(Z[120:124]),'| shuffled dates mean %.1f scatter %.1f'%(Z[124:164].mean(),Z[124:164].std()));print('  planted %.2f: found %.2f scatter %.2f; planted %.2f: found %.2f scatter %.2f'%(PL[0],Z[164:204].mean(),Z[164:204].std(),PL[1],Z[204:].mean(),Z[204:].std()))
