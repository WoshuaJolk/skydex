"""All Gaia visit spectra of a faint star at once: orbit amplitude K along the known transit clock (circular orbit).
For each visit k and each velocity v: N=line pattern x data, D=line pattern x pattern (level and slope removed). A shared line strength S gives the
gain in chi2 of any orbit in closed form: G = (sum N)^2 / sum D."""
import numpy as np,sys
from scipy.ndimage import gaussian_filter1d as gf
C=299792.458;V=np.arange(-300,300.1,1.);q0=np.loadtxt('pat.txt');gx=q0[:,0];TP=dict(zip(open('pat.txt').readline().split()[2:],q0[:,1:].T));dv=(gx[1]-gx[0])*C
def load(s):
    z=np.load(f'npz/{s}.npz');return z['lam'],z['F'].astype(float),z['E'].astype(float),z['T'],z['I']
class S:
    def __init__(z,s,t='HD192310',blur=0.,Y=None,clip=True):
        lam,F,E,z.T,z.I=load(s);x=np.log(lam);m=(lam>847)&(lam<869.2);z.ok=np.isfinite(F)&np.isfinite(E)&(E>0)&m
        if Y is not None:F=Y
        lev=np.array([np.sum(f[o]/e[o]**2)/np.sum(1/e[o]**2) for f,e,o in zip(F,E,z.ok)])
        r=np.where(z.ok,(F-lev[:,None])/np.where(z.ok,E,1),0);z.sc=np.array([1.4826*np.median(abs(a[o])) for a,o in zip(r,z.ok)])   # real scatter / quoted error
        if clip:z.ok&=abs(r)<5*z.sc[:,None]
        z.lam,z.F,z.E,z.lev,z.x=lam,F,E,lev,x;W=np.where(z.ok,1/np.where(z.ok,E*z.sc[:,None],1)**2,0);z.W=W;T=gf(TP[t],max(blur,1e-3)/dv);X=(x-x.mean())/(x[-1]-x.mean())
        M=np.array([np.interp(x-np.log1p(v/C),gx,T) for v in V]);M2=M*M;z.N=np.zeros((len(F),len(V)));z.D=z.N.copy()
        for k in range(len(F)):
            w=W[k];A=np.c_[np.ones(len(x)),X];Q=np.linalg.inv(A.T@(A*w[:,None]));y=np.where(z.ok[k],F[k],0);B=M@(A*w[:,None]);z.D[k]=(M2@w-((B@Q)*B).sum(1))*lev[k]**2;z.N[k]=(M@(w*y)-B@Q@(A.T@(w*y)))*lev[k]
        z.good=(lev>.3)&(lev<3)&np.isfinite(z.N).all(1)
    def gain(z,ph,K,g,use=None):   # K grid x gamma grid ; ph = velocity shape at each visit
        use=np.flatnonzero(z.good) if use is None else np.asarray(use);K=np.atleast_1d(K);n=np.zeros((len(K),len(g)));d=n.copy();r=np.arange(len(K))[:,None]
        for k in use:   # one visit at a time keeps the arrays small
            i=g[None]+K[:,None]*ph[k]-V[0];j=np.clip(i.astype(int),0,len(V)-2);f=i-j;a=z.N[k];b=z.D[k];n+=a[j]*(1-f)+a[j+1]*f;d+=b[j]*(1-f)+b[j+1]*f
        return (n+A0)**2/(d+A0)-A0,(n+A0)/(d+A0)   # line strength 1.0 +- 0.15 expected (all well-measured stars lie in 0.75-1.25)
def shape(T,P,T0):return -np.sin(2*np.pi*((T-T0)/P))
A0=.15**-2
KG=np.arange(-80,80.1,.5);
def fit(z,P,T0,use=None,g=None):
    ph=shape(z.T,P,T0);use=np.flatnonzero(z.good) if use is None else use
    if g is None:
        a,_=z.gain(ph,[0.],np.arange(-200,200.1,1.),use);b=np.arange(-200,200.1,1.)[a[0].argmax()];g=np.arange(b-60,b+60.1,1.)
    a,s=z.gain(ph,KG,g,use);p=a.max(1);i=p.argmax();j=a[i].argmax();ok=KG[p>p[i]-1];w=np.exp((p-p[i])/2);mu=(w*KG).sum()/w.sum();sd=((w*(KG-mu)**2).sum()/w.sum())**.5
    return dict(K=KG[i],mu=mu,sd=sd,gam=g[j],S=s[i,j],gain=p[i],gain0=p[len(KG)//2],prof=p-p[i],n=len(use),lo=KG[np.cumsum(w)/w.sum()>.0013][0],hi=KG[np.cumsum(w)/w.sum()>.9987][0])
