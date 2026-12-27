"""Link tracklets from two or more nights into bound orbits. sign=-1: mirrored-parallax control run through identical steps."""
import sys; sys.path.insert(0,'src'); import numpy as np,pandas as pd,trk; from trk import uv,AS; from orbits import *; from scipy.optimize import least_squares; from scipy.spatial import cKDTree
RG=1/np.linspace(1/200,1/24,60); QMAX=16.
def geo(t,sign):
    ut,iv=np.unique(np.round(t,5),return_inverse=True); O=observer_bary(ut,'cfht'); V=(observer_bary(ut+.02,'cfht')-observer_bary(ut-.02,'cfht'))/.04; return O[iv]*sign,V[iv]*sign
def rates(P,V,o,vo,u,e,n):
    d=P-o; D=np.linalg.norm(d,axis=-1); w=V-vo; return (w*e).sum(-1)/D*AS/24,(w*n).sum(-1)/D*AS/24
def pairs(R,sign,dtmax):
    """R tracklets; returns index pairs with rate-consistency chi2 and best r"""
    t=R.t.values; O,VO=geo(t,sign); u=uv(R.ra.values,R.dec.values); ra=np.radians(R.ra.values); e=np.c_[-np.sin(ra),np.cos(ra),np.zeros(len(ra))]; n=np.cross(u,e); T=cKDTree(u); out=[]
    ns=np.unique(R.night.values); vx,vy,sv=R.vx.values,R.vy.values,np.hypot(R.sv.values,.03)
    for a in ns:
        I=np.where(R.night.values==a)[0]
        for b in ns[(ns>a)&(ns<=a+dtmax)]:
            J=np.where(R.night.values==b)[0]; dt=t[J[0]]-t[I[0]]; nb=cKDTree(u[I]).query_ball_tree(cKDTree(u[J]),min(trk.RMAX_AS_H*24*dt,3.0*3600)/AS); pr=[(x,y) for x,l in enumerate(nb) for y in l]
            if not pr: continue
            pr=np.array(pr); A,B=I[pr[:,0]],J[pr[:,1]]; best=np.full(len(A),1e9); br=np.zeros(len(A))
            for r in RG:
                f=[]
                for q in (A,B): bb=(O[q]*u[q]).sum(1); D=-bb+np.sqrt(bb*bb-(O[q]**2).sum(1)+r*r); f.append(O[q]+D[:,None]*u[q])
                dT=(t[B]-t[A])[:,None]; V=(f[1]-f[0])/dT; acc=-GMB/r**3
                VA=V-.5*acc*f[0]*dT; VB=V+.5*acc*f[1]*dT; sp=(V**2).sum(1)<2*GMB/r*1.02
                x1,y1=rates(f[0],VA,O[A],VO[A],u[A],e[A],n[A]); x2,y2=rates(f[1],VB,O[B],VO[B],u[B],e[B],n[B])
                c=((x1-vx[A])**2+(y1-vy[A])**2)/sv[A]**2+((x2-vx[B])**2+(y2-vy[B])**2)/sv[B]**2; c=np.where(sp,c,1e9); k=c<best; best[k]=c[k]; br[k]=r
            k=best<QMAX; out+=list(zip(A[k],B[k],best[k],br[k]))
    return out
def fit(D,g0,sign=1):
    F=_fit(D,g0,sign)
    if F['bound'] and F['r']<=220: return F
    best=None
    for r in (28,32,36,40,44,49,55,62,70,80,95,115,140,170,200):
        q=_fit(D,1/r,sign,fix=True)
        if q['bound'] and (best is None or q['chi']<best['chi']): best=q
    if best is None: return F
    best['sr']=F['sr']; best['free_chi']=F['chi']; return best
def _fit(D,g0,sign=1,fix=False):
    """barycentric two-body fit to all detections: 5 params + weakly constrained radial rate"""
    ra,de=D.ra.values,D.dec.values; u=uv(ra,de); c=u.mean(0); c/=np.linalg.norm(c); e=np.array([-c[1],c[0],0]); e/=np.linalg.norm(e); n=np.cross(c,e); X=(u@e)/(u@c)*AS; Y=(u@n)/(u@c)*AS; t=D.tm.values+.0008; tm=t.mean(); ob,_=geo(D.tm.values,sign); sig=np.hypot(D.sig.values,.03)
    def st(p): r=1/p[4]; return (c+p[0]/AS*e+p[1]/AS*n)*r,(p[2]/AS*e+p[3]/AS*n+p[5]*1e-5*c)*r
    def f(p):
        R0,V0=st(p); a,d,_,_=ephem(R0[None],V0[None],np.array([tm]),t,ob,GMB); w=uv(np.degrees(a[0]),np.degrees(d[0])); return np.r_[((w@e)/(w@c)*AS-X)/sig,((w@n)/(w@c)*AS-Y)/sig,p[5]/3.]
    P=ob+((-(ob*u).sum(1)+np.sqrt((ob*u).sum(1)**2-(ob**2).sum(1)+1/g0**2)))[:,None]*u; P=P*g0; px=(P@e)/(P@c)*AS; py=(P@n)/(P@c)*AS; k=t-tm; A=np.c_[np.ones(len(t)),k]; ax=np.linalg.lstsq(A,px,rcond=None)[0]; ay=np.linalg.lstsq(A,py,rcond=None)[0]
    s=least_squares(f,np.array([ax[0],ay[0],ax[1],ay[1],g0,0.]),x_scale=[1,1,.1,.1,1e-4,1],bounds=([-np.inf]*4+([g0*.9999,-1e-3] if fix else [1/600,-np.inf]),[np.inf]*4+([g0*1.0001,1e-3] if fix else [1/12,np.inf])),max_nfev=30 if fix else 80); p=s.x; r=f(p)[:-1]; m=len(t); R0,V0=st(p); J=s.jac; 
    try: sg=np.sqrt(np.linalg.inv(J.T@J)[4,4])
    except Exception: sg=np.nan
    en=(V0@V0)/2-GMB*p[4]; return dict(chi2=(r**2).sum()/max(1,2*m-5),chi=(r**2).sum(),r=1/p[4],sr=sg/p[4]**2,bound=en<0,a=-GMB/2/en,R0=R0,V0=V0,tm=tm,rms=np.sqrt(((r*np.r_[sig,sig])**2).sum()/m))
def link(R,M,D,sign=1,dtmax=60,chimax=3.,cut=None):
    """returns list of links (>=2 nights) after orbit fit; greedy, best chi2 first; merges >2 nights"""
    if len(R)<2: return []
    P=pairs(R,sign,dtmax); res=[]
    for a,b,q,r in P:
        na,nb=R.n.values[a],R.n.values[b]
        if abs(R.mag.values[a]-R.mag.values[b])>1.9 or max(na,nb)<3: continue
        if min(na,nb)==2 and (R.snr.values[a] if na>nb else R.snr.values[b])<8: continue
        idx=np.r_[M[a],M[b]]; F=fit(D.loc[idx],1/r,sign)
        if F['chi2']>chimax or not F['bound'] or F['r']>220: continue
        res.append(dict(tr=(a,b),ns=(int(na),int(nb)),cls='3+3' if min(na,nb)>=3 else '3+2',q=q,**F,minsnr=min(R.snr.values[a],R.snr.values[b]),sgsum=(R.n.values[a]*R.snr.values[a]**2+R.n.values[b]*R.snr.values[b]**2)**.5,dt=R.t.values[b]-R.t.values[a],syn=(R.syn.values[a],R.syn.values[b]),mags=(R.mag.values[a],R.mag.values[b]),bands=(R.bands.values[a],R.bands.values[b]),ra=R.ra.values[a],dec=R.dec.values[a],ids=idx))
    return sorted(res,key=lambda x:-x['minsnr'])
