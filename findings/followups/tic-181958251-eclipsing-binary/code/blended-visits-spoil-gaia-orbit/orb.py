"""Two moving copies of unknown star spectra fitted straight to all Gaia spectra: K1 K2 e w gamma and light share, no visit velocities used"""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
Z=np.load('spec.npz');lam=Z['lam'];F0=Z['F']-1;E0=Z['E'];T=Z['T'];C=299792.458;P,T0=4.0458068,2705.24363
m=(lam>847)&(lam<869.2);DV=np.log(lam[-1]/lam[0])/960*C;gx=np.arange(np.log(846.4),np.log(869.8),DV/C);N=len(gx);x=np.log(lam)
OK=np.isfinite(F0)&np.isfinite(E0)&(E0>0)&m;W=np.where(OK,1/np.where(OK,E0,1)**2,0);Y=np.where(OK,F0,0)
d=np.arange(N);KP=.15**2*np.exp(-.5*((d[:,None]-d)/1.4)**2)+1e-7*np.eye(N);KI=np.linalg.inv(KP);LK=np.linalg.slogdet(KP)[1]
def kepE(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)+(e>.6)*np.sign(M)*.3*e
    for _ in range(40):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def vels(p,t=None,T0_=T0):
    if len(p)>6:T0_=T0+p[6]/1440
    """w = argument of star 1; at T0 one star is in front of the other: nu+w = 90 deg or 270 deg (sign s)"""
    K1,K2,e,w,g=p[:5];t=T if t is None else t;nu=np.pi/2-w;E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(nu/2));M0=E-e*np.sin(E);E=kepE(2*np.pi*(t-T0_)/P+M0,e);nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));a=np.cos(nu+w)+e*np.cos(w);return g+K1*a,g-K2*a
def lin(v):  # spline-free linear interpolation of the template at shifted wavelengths
    q=(x-np.log1p(v/C)-gx[0])/(gx[1]-gx[0]);i=np.floor(q).astype(int);f=q-i;return i,f
def like(p,use=None,two=False,out=False,jit=1.):
    v1,v2=vels(p);l=p[5];n=N*(2 if two else 1);use=range(len(T)) if use is None else use;I,V_,y,w,k_=[],[],[],[],[]
    for k in use:
        o=OK[k];I_,Q=[],[]
        for j,(v,a) in enumerate(((v1[k],1-l),(v2[k],l))):
            i,f=lin(v);i,f=i[o]+(N*j if two else 0),f[o];I_+=[i,i+1];Q+=[a*(1-f),a*f]
        I.append(np.array(I_));V_.append(np.array(Q));y.append(Y[k][o]);w.append(W[k][o]/jit**2);k_.append(np.full(o.sum(),k))
    I=np.concatenate(I,1);Q=np.concatenate(V_,1);y,w,k_=map(np.concatenate,(y,w,k_));q4=Q*w
    A=np.bincount((I[:,None]*n+I[None]).ravel(),(Q[:,None]*q4[None]).ravel(),n*n).reshape(n,n);b=np.bincount(I.ravel(),(q4*y).ravel(),n);c=(w*y*y).sum()
    if two:A[:N,:N]+=KI;A[N:,N:]+=KI
    else:A+=KI
    cf=cho_factor(A,lower=True,overwrite_a=True,check_finite=False);s=cho_solve(cf,b);q=c-b@s+2*np.log(np.diag(cf[0])).sum()+LK*(2 if two else 1)
    if not out:return q
    r=(y-(Q*s[I]).sum(0));return q,s,np.array([(r*r*w)[k_==k].mean() for k in use])
