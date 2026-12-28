import numpy as np, pandas as pd
from lib import *
BL=['Hb','Hg','Hd','CaK']; FLOOR=0.004; oa=off('Ha'); SIGC=1.5
def load(which):
    z=np.load(f'data/prof_{which}.npz'); s=pd.read_parquet(f'data/{which}.parquet').set_index('TARGETID').reindex(z['tid']); d={k:z[k].astype('f8') for k in z.files if k not in('tid','survey')}
    ok=np.all([np.isfinite(d[l]).all(1)&((d[l+'_v']<1e5).mean(1)>.95) for l in LINES],axis=0); d={k:v[ok] for k,v in d.items()}; return s[ok].reset_index(),d
def cat(d): return np.concatenate([d[l] for l in BL],1),np.concatenate([d[l+'_v'] for l in BL],1)+FLOOR**2
class Pred:
    """latent description of the blue lines (noise aware), then quadratic ridge to H-alpha"""
    def __init__(s,X,V,Y,YV,good,hi,fold,K=14,lam=1e-3,nf=10):
        s.K=K; s.mu=np.average(X[hi],axis=0,weights=1/np.maximum(V[hi],3e-5)); U,S,Vt=np.linalg.svd(X[hi]-s.mu,full_matrices=False); s.W=Vt[:K].T
        s.L=S[:K]**2/hi.sum(); s.sc=np.sqrt(s.L); s.nf=nf; s.lam=lam; Z=s.lat(X,V); s.Z=Z; F=s.feat(Z); w=1/(np.nanmedian(YV,1)+0.006**2); s.B=[]
        for k in range(nf):
            m=good&(fold!=k); A=F[m]*w[m,None]; R=np.eye(F.shape[1])*lam*w[m].sum(); R[0,0]=0
            s.B.append(np.linalg.solve(A.T@F[m]+R,A.T@Y[m]))
    def lat(s,X,V):
        iv=1/V; G=np.einsum('pi,np,pj->nij',s.W,iv,s.W,optimize=True)+np.diag(1/s.L); h=((X-s.mu)*iv)@s.W; return np.linalg.solve(G,h[...,None])[...,0]
    def feat(s,Z):
        q=np.clip(Z/s.sc,-6,6); i,j=np.triu_indices(s.K); return np.concatenate([np.ones((len(q),1)),q,q[:,i]*q[:,j]],1)
    def pred(s,Z,fold):
        F=s.feat(Z); P=np.empty((len(Z),len(oa)))
        for k in range(s.nf): m=fold==k; P[m]=F[m]@s.B[k]
        return P
def rotk(vs,eps=.6):
    n=int(np.ceil(vs/C*6564.6/STEP))+1; x=np.arange(-n,n+1)*STEP/(vs/C*6564.6); y=np.where(abs(x)<1,2*(1-eps)*np.sqrt(np.clip(1-x*x,0,1))+np.pi*eps/2*(1-x*x),0); return y/y.sum()
def core(Y,YV,P,sig=SIGC,rot=False,cen=None,dil=True):
    """residual = dilution + constant + tilt + velocity shift + core light; returns coefficients, formal errors (last = core)"""
    R=Y-P; iv=1/(YV+FLOOR**2); T=[np.ones_like(P),np.broadcast_to(oa/32,P.shape),np.gradient(P,STEP,axis=1)]
    if dil: T.insert(0,1-P)
    if rot:
        k=rotk(200.); e=len(k)//2; Q=np.pad(P,((0,0),(e,e)),mode='edge'); T.append(np.array([np.convolve(q,k,'valid') for q in Q])-P)
    g=np.exp(-.5*((oa[None]-(0 if cen is None else np.asarray(cen)[:,None]))/sig)**2); T.append(np.broadcast_to(g,P.shape)); T=np.stack(T,2)
    G=np.einsum('npi,np,npj->nij',T,iv,T,optimize=True)+1e-9*np.eye(T.shape[2]); h=np.einsum('npi,np->ni',T,iv*R); Ci=np.linalg.inv(G); b=np.einsum('nij,nj->ni',Ci,h)
    ch=np.einsum('np,np->n',iv,(R-np.einsum('npi,ni->np',T,b))**2); return b,np.sqrt(np.einsum('nii->ni',Ci)),ch
def local_sigma(df,c,use,k=250):
    """centre and lower-side spread of c among the k most similar stars (temperature, gravity, S/N): the lower side is not inflated by real emission"""
    from scipy.spatial import cKDTree
    q=np.c_[df.TEFF/350,df.LOGG/.35,np.log(df.SN_R)/.25]; u=np.where(use)[0]; t=cKDTree(q[u]); _,i=t.query(q,k=k+1,workers=2); X=c[u][i]; X[u[i]==np.arange(len(c))[:,None]]=np.nan
    m=np.nanmedian(X,1); return m,np.maximum(m-np.nanpercentile(X,15.87,axis=1),1e-6)
