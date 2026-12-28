"""Masses straight from all raw spectra (two copies of one unknown line pattern); clock from TESS, no Gaia velocities. usage: specfit.py d|e"""
import sys,numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import minimize,brentq
from multiprocessing import Pool
K_=sys.argv[1];P,T0,PH,Z0=dict(d=(12.3304462,3196.10163,.73114,[67.7,67.2,.424,np.radians(31.3),7.,.5]),e=(8.1443231,3382.25149,.60181,[66.,60.2,.152,np.radians(5),-61.9,.45]))[K_]
Z=np.load(K_+'/spec.npz');lam=Z['lam'];F0=Z['F']-1;E0=Z['E'];T=Z['T'];C=299792.458;m=(lam>847)&(lam<869.2);DV=np.log(lam[-1]/lam[0])/960*C;gx=np.arange(np.log(846.2),np.log(870.),DV/C);N=len(gx);x=np.log(lam)
OK=np.isfinite(F0)&np.isfinite(E0)&(E0>0)&m;W=np.where(OK,1/np.where(OK,E0,1)**2,0);Y=np.where(OK,F0,0);d=np.arange(N);KI=np.linalg.inv(.15**2*np.exp(-.5*((d[:,None]-d)/1.4)**2)+1e-7*np.eye(N))
def vel(p):   # K1 K2 e w gamma light2 ; T0 = moment star SIDE in line (nu+w=+-90)
    e,w=p[2],p[3];f=SG*np.pi/2-w;E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(f/2));M=E-e*np.sin(E)+2*np.pi*(T-T0)/P;M=(M+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(50):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));a=np.cos(n+w)+e*np.cos(w);return p[4]+p[0]*a,p[4]-p[1]*a
SG=1
def like(p,Yd=None,out=False,use=None):
    Yd=Y if Yd is None else Yd;v=vel(p);L=(1-p[5],p[5]);A=KI.copy().ravel();b=np.zeros(N);c=0;S=[]
    for k in(range(len(T)) if use is None else use):
        o=OK[k];I,Q=[],[]
        for j in(0,1):q=(x[o]-np.log1p(v[j][k]/C)-gx[0])/(gx[1]-gx[0]);i=np.floor(q).astype(int);f=q-i;I+=[i,i+1];Q+=[L[j]*(1-f),L[j]*f]
        I,Q=np.array(I),np.array(Q);w=W[k][o];A+=np.bincount((I[:,None]*N+I[None]).ravel(),(Q[:,None]*(Q*w)[None]).ravel(),N*N);b+=np.bincount(I.ravel(),(Q*w*Yd[k][o]).ravel(),N);c+=(w*Yd[k][o]**2).sum();S.append((k,o,I,Q))
    cf=cho_factor(A.reshape(N,N));s=cho_solve(cf,b);r=c-b@s+2*np.log(np.diag(cf[0])).sum();return (r,s,S) if out else r
STEP=np.array([1.5,1.5,.01,.03,.7,.03])
def fit(a,z0=None,nf=450):
    Yd,use=a;z0=np.array(Z0) if z0 is None else z0
    def f(z):p=z0+z*STEP;return like(p,Yd,use=use) if 0<p[2]<.8 and .05<p[5]<.95 else 1e9
    r=minimize(f,np.zeros(6),method='Nelder-Mead',options=dict(maxfev=nf,xatol=.01,fatol=.05,initial_simplex=np.vstack([np.zeros(6),np.eye(6)]),adaptive=True));return r.fun,z0+r.x*STEP
def mass(p):m=1.0361e-7*(1-p[2]**2)**1.5*(p[0]+p[1])**2*P;return m*p[1],m*p[0]
def fk(s):
    g=np.random.default_rng(s);_,tm,S=like(BEST,out=True);y=np.zeros_like(Y)
    for k,o,I,Q in S:y[k][o]=(tm[I]*Q).sum(0)+g.normal(size=o.sum())*E0[k][o]*.85
    return fit((y,None),BEST+STEP*.3*g.normal(size=6),260)[1]
if __name__=='__main__':
    q=[]
    for SG in(1,-1):q.append((like(np.array(Z0)),SG))
    SG=min(q)[1];print(K_,len(T),'spectra, side',SG)
    if len(sys.argv)<3:
        with Pool(3) as p:R=p.map(fit,[(None,None),(None,list(range(0,len(T),2))),(None,list(range(1,len(T),2)))],1)
        for n,(c,z) in zip(('all','even','odd'),R):print(n,'%.1f'%c,z.round(4),'w %.2f'%np.degrees(z[3]),'masses %.3f %.3f'%mass(z))
        sys.exit()
    # fakes around the solution: usage specfit.py d K1 K2 e w gamma light2
    BEST=np.array([float(v) for v in sys.argv[2:]])
    with Pool(9) as p:F=np.array(p.map(fk,range(18),1))
    M=np.array([mass(z) for z in F]);print('18 fakes: mean masses',M.mean(0).round(3),'spread',M.std(0,ddof=1).round(3),'K spread',F[:,:2].std(0,ddof=1).round(2),'e spread',F[:,2].std(ddof=1).round(4))
