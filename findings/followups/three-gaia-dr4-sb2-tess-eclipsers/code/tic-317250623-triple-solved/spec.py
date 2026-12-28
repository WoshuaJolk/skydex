"""Is star 3 in Gaia's raw spectra of TIC 317250623? Speeds of all three stars come from the three-body fit; only the light shares are free."""
import os,numpy as np,pickle,joint
from joint import sim,start,mut
from scipy.optimize import minimize
from scipy.linalg import cho_factor,cho_solve
from multiprocessing import Pool
Z=np.load('a/spec.npz');lam=Z['lam'];F0=Z['F']-1;E0=Z['E'];T=Z['T'];C=299792.458
m=(lam>847)&(lam<869.2);DV=np.log(lam[-1]/lam[0])/960*C;gx=np.arange(np.log(846.2),np.log(870.),DV/C);N=len(gx);x=np.log(lam)
OK=np.isfinite(F0)&np.isfinite(E0)&(E0>0)&m;W=np.where(OK,1/np.where(OK,E0,1)**2,0);Y=np.where(OK,F0,0);d=np.arange(N);KI=np.linalg.inv(.15**2*np.exp(-.5*((d[:,None]-d)/1.4)**2)+1e-7*np.eye(N))
p=min(pickle.load(open('scan1.pkl','rb')),key=lambda r:r[1])[2];_,V=sim(p,t0=-20.,tr=T);V=V+p[9];bar=(p[0]*V[:,0]+p[1]*V[:,1])/(p[0]+p[1]);V3=p[9]-(bar-p[9])*(p[0]+p[1])/p[2]
def like(L2,L3,v3=V3,Yd=Y,out=False):
    L=(1-L2-L3,L2,L3);v=(V[:,0],V[:,1],v3);A=KI.copy().ravel();b=np.zeros(N);c=0;S=[]
    for k in range(len(T)):
        o=OK[k];I,Q=[],[]
        for j in range(3):q=(x[o]-np.log1p(v[j][k]/C)-gx[0])/(gx[1]-gx[0]);i=np.floor(q).astype(int);f=q-i;I+=[i,i+1];Q+=[L[j]*(1-f),L[j]*f]
        I,Q=np.array(I),np.array(Q);w=W[k][o];A+=np.bincount((I[:,None]*N+I[None]).ravel(),(Q[:,None]*(Q*w)[None]).ravel(),N*N);b+=np.bincount(I.ravel(),(Q*w*Yd[k][o]).ravel(),N);c+=(w*Yd[k][o]**2).sum();S.append((o,I,Q))
    cf=cho_factor(A.reshape(N,N));s=cho_solve(cf,b);r=c-b@s+2*np.log(np.diag(cf[0])).sum()
    return (r,s,S) if out else r
def best(v3=V3,Yd=Y,third=True):
    f=lambda z:like(z[0],z[1] if third else 0.,v3,Yd) if 0<z[0]<.9 and -.3<z[-1]<.5 else 1e9
    r=minimize(f,[.5,.03] if third else [.5],method='Nelder-Mead',options=dict(xatol=1e-3,fatol=.05,initial_simplex=[[.5,.03],[.45,.03],[.5,.08]] if third else [[.5],[.45]]));return r.fun,r.x
def fk(s):
    g=np.random.default_rng(s);l=best(third=False)[1][0];_,tm,S=like(l,0.,out=True);y=np.zeros_like(Y)
    for k,(o,I,Q) in enumerate(S):y[k][o]=(tm[I]*Q).sum(0)+g.normal(size=o.sum())*E0[k][o]*.85
    a=best(Yd=y);return best(Yd=y,third=False)[0]-a[0],a[1][1]
def job(a):
    if a[0]=='two':return a,best(third=False)
    if a[0]=='three':return a,best()
    if a[0]=='off':return a,best(V3+a[1])
    return a,fk(a[1])
if __name__=='__main__':
    print('visits',T.round(0),'star 3 speeds',V3.round(1))
    J=[('two',0),('three',0)]+[('off',s) for s in(-80,-60,-45,-30,-20,-10,-5,5,10,20,30,45,60,80)]+[('fake',s) for s in range(12)]
    with Pool(10) as q:R=q.map(job,J,1)
    b=R[0][1][0]
    for a,r in R:print(a,('gain %.1f share %.3f'%(b-r[0],r[1][-1])) if a[0]!='fake' else 'gain %.1f share %.3f'%r)
