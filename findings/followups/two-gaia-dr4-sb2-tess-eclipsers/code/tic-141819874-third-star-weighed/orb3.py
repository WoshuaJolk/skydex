"""Three stars fitted straight to all 28 Gaia spectra. One unknown shared line pattern, three moving copies. No visit velocities from Gaia are used.
p = K1 K2 gamma Kpair r3 light2 light3 [P2 ecosw esinw tp]; r3 = K3/Kpair (star 3 moves opposite); outer orbit from Gaia positions unless given"""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from tripl import kep,G,P,T0,KO
Z=np.load('spec.npz');lam=Z['lam'];F0=Z['F']-1;E0=Z['E'];T=Z['T'];C=299792.458
m=(lam>847)&(lam<869.2);DV=np.log(lam[-1]/lam[0])/960*C;gx=np.arange(np.log(846.2),np.log(870.),DV/C);N=len(gx);x=np.log(lam)
OK=np.isfinite(F0)&np.isfinite(E0)&(E0>0)&m;W=np.where(OK,1/np.where(OK,E0,1)**2,0);Y=np.where(OK,F0,0)
d=np.arange(N);KP=.15**2*np.exp(-.5*((d[:,None]-d)/1.4)**2)+1e-7*np.eye(N);KI=np.linalg.inv(KP);LK=np.linalg.slogdet(KP)[1]
def vels(p,t=None):
    t=T if t is None else t;s=np.sin(2*np.pi*(t-T0)/P)
    o=kep(t,p[7],np.clip(np.hypot(p[8],p[9]),0,.9),np.arctan2(p[9],p[8]),p[10]) if len(p)>7 else kep(t,G['P'],G['e'],G['w'],G['tp'])
    return p[2]-p[0]*s+p[3]*o,p[2]+p[1]*s+p[3]*o,p[2]-p[3]*p[4]*o
def lin(v):
    q=(x-np.log1p(v/C)-gx[0])/(gx[1]-gx[0]);i=np.floor(q).astype(int);return i,q-i
def like(p,use=None,out=False,Yd=None,jit=1.,v=None):
    Yd=Y if Yd is None else Yd;v=vels(p) if v is None else v;L=(1-p[5]-p[6],p[5],p[6]);use=range(len(T)) if use is None else use;I,V_,y,w,k_=[],[],[],[],[]
    for k in use:
        o=OK[k];I_,Q=[],[]
        for j in range(3):
            i,f=lin(v[j][k]);i,f=i[o],f[o];I_+=[i,i+1];Q+=[L[j]*(1-f),L[j]*f]
        I.append(np.array(I_));V_.append(np.array(Q));y.append(Yd[k][o]);w.append(W[k][o]/jit**2);k_.append(np.full(o.sum(),k))
    I=np.concatenate(I,1);Q=np.concatenate(V_,1);y,w,k_=map(np.concatenate,(y,w,k_));q4=Q*w
    A=np.bincount((I[:,None]*N+I[None]).ravel(),(Q[:,None]*q4[None]).ravel(),N*N).reshape(N,N);b=np.bincount(I.ravel(),(q4*y).ravel(),N);c=(w*y*y).sum()
    A+=KI;cf=cho_factor(A,lower=True,overwrite_a=True,check_finite=False);s=cho_solve(cf,b);q=c-b@s+2*np.log(np.diag(cf[0])).sum()+LK
    if not out:return q
    r=y-(Q*s[I]).sum(0);return q,s,np.array([(r*r*w)[k_==k].mean() for k in use])
def masses(p):
    """K1,K2 -> pair masses times sin^3(i1); outer mass from Kpair and r3"""
    M1=1.0361e-7*(p[0]+p[1])**2*P;m1,m2=M1*p[1],M1*p[0]
    P2,e=(p[7],np.hypot(p[8],p[9])) if len(p)>7 else (G['P'],G['e']);k=1.0361e-7*(p[3]*(1+p[4]))**2*P2*(1-e*e)**1.5/np.sin(G['i'])**3
    return m1,m2,k*p[3]*p[4],k*p[3]   # last two: pair total and star 3 from the outer orbit alone
