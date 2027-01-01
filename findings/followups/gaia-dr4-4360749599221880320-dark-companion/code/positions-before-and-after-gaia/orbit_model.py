"""Independent orbit sampler: physical parameters, affine-invariant ensemble, linear terms marginalised analytically.
theta=[lnP, e, tp, lnM2, cosi, w, O, plx, lnjit]   (M1 from a table of M_G; blend light optional)"""
import sys
import os
import numpy as np
ABS=os.environ.get('ABSMAG','../../../../code/gaia-dr4-4360749599221880320-dark-companion/absolute_magnitude.csv')
from gaia_transits import load
KEP=1.0
def kep(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(12):
        E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    for _ in range(12):
        E=np.where(abs(E)>np.pi,M,E);E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
class Data:
    """rows: t, ce (east coefficient), cn (north coefficient), plx factor, y, sigma, group; L = extra linear columns with prior widths"""
    def __init__(s,t,ce,cn,pf,y,sig,L,wid,isg):
        s.t,s.ce,s.cn,s.pf,s.y,s.sig,s.L,s.wid,s.isg=map(np.asarray,(t,ce,cn,pf,y,sig,L,wid,isg))
def gaia_data(d,extra=None,ew=None):
    t=d['t']-2017.5;s,c=np.sin(d['th']),np.cos(d['th'])
    L=np.column_stack([s,c,t*s,t*c]);wid=[100,100,50,50.]
    if extra is not None:L=np.column_stack([L,extra]);wid=wid+list(ew)
    return Data(t,s,c,d['pf'],d['w'],d['s'],L,wid,np.ones(len(t),bool))
def m1_of(plx,G=18.67422,AG=1.42):
    MG=G-AG+5*np.log10(np.maximum(plx,.02))-10
    return np.interp(MG,[3.6,4.2,4.7,5.0,5.6,6.1,6.5,7.0,7.5,8.2],[1.1,.968,.88,.836,.7656,.6864,.6424,.5984,.5544,.5016])
def signal(th,D,k=1.0,m1=None):
    P,e,tp,M2,ci,w,O,plx=np.exp(th[:,0]),th[:,1],th[:,2],np.exp(th[:,3]),th[:,4],th[:,5],th[:,6],th[:,7]
    m1=m1_of(plx) if m1 is None else m1
    a=plx*k*M2*((m1+M2)*P*P)**(1/3)/(m1+M2)
    E=kep(2*np.pi*(D.t[None]-tp[:,None])/P[:,None],e[:,None]);X=np.cos(E)-e[:,None];Y=np.sqrt(1-e*e)[:,None]*np.sin(E)
    cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
    A,B,F,G=a*(cw*cO-sw*sO*ci),a*(cw*sO+sw*cO*ci),a*(-sw*cO-cw*sO*ci),a*(-sw*sO+cw*cO*ci)
    return (A[:,None]*X+F[:,None]*Y)*D.cn+(B[:,None]*X+G[:,None]*Y)*D.ce+plx[:,None]*D.pf
def lnpost(th,D,prior,plxp=(None,None),nu=None,noise=None):
    ok=(th[:,0]>np.log(.5))&(th[:,0]<np.log(300))&(th[:,1]>=0)&(th[:,1]<.98)&(th[:,3]>np.log(.05))&(th[:,3]<np.log(1000))&(abs(th[:,4])<1)&(th[:,7]>.05)&(th[:,7]<5)&(th[:,8]>-7)&(th[:,8]<2)&(abs(th[:,2]+1.2)<np.minimum(np.exp(th[:,0]),300)/2)&(abs(th[:,5])<np.pi*2)&(abs(th[:,6])<np.pi*2)
    lp=np.full(len(th),-np.inf)
    if not ok.any():return lp
    q=th[ok];r=D.y-signal(q,D);jit=np.exp(q[:,8])[:,None]*D.isg
    v=D.sig**2+jit**2
    iv=1/v;L=D.L;H=np.einsum('ni,ij,ik->njk',iv,L,L)+np.diag(1/np.asarray(D.wid)**2);b=np.einsum('ni,ni,ij->nj',iv,r,L)
    sol=np.linalg.solve(H,b[...,None])[...,0]
    c2=(r*r*iv).sum(1)-(b*sol).sum(1)
    ll=-.5*c2-.5*np.log(v).sum(1)-.5*np.linalg.slogdet(H)[1]
    lp[ok]=ll+prior(q);return lp
_g=np.genfromtxt(ABS,delimiter=',',names=True);_x=_g['MG_plus_AG'];_y=np.log(_g['density']/_g['density'].max()+1e-12)
def LOC(m):return np.interp(m,_x,_y)      # brightness density of field stars of the same observed colour and distance (giants kept)
def prior0(q):
    # flat lnP, e, tp phase, lnM2, cosi, angles; exponential jitter prior scale .1 mas; space-density volume prior on distance x dust-free
    P=np.exp(q[:,0]);j=np.exp(q[:,8]);pl=q[:,7]
    MG=18.67422-1.42+5*np.log10(pl)-10
    return -np.log(P)-j/.1+q[:,8]+LOC(MG+1.42)-4*np.log(pl)
def stretch(f,p,n,rng,thin=5):
    N=len(p);l=f(p);out=[];ol=[];acc=0
    for it in range(n):
        for h in(0,1):
            idx=np.arange(h,N,2);oth=np.arange(1-h,N,2)
            if rng.random()<.5:
                z=((rng.random(len(idx))+1)**2)/2;c=p[rng.choice(oth,len(idx))];q=c+z[:,None]*(p[idx]-c);lf=(p.shape[1]-1)*np.log(z)
            else:
                a,b=p[rng.choice(oth,len(idx))],p[rng.choice(oth,len(idx))];g=2.38/np.sqrt(2*p.shape[1])*(1 if rng.random()<.8 else 1/.55)
                q=p[idx]+g*(a-b)*rng.choice([1,.3])+1e-5*rng.normal(size=a.shape);lf=0
            lq=f(q);t=np.log(rng.random(len(idx)))<lq-l[idx]+lf;p[idx[t]]=q[t];l[idx[t]]=lq[t];acc+=t.mean()/2
        if it%thin==0:out.append(p.copy());ol.append(l.copy())
    return np.array(out),np.array(ol),acc/n
def start(D,f,rng,N=80,seeds=4000,fix=None):
    """broad random start -> keep best -> polish by sampling; not seeded from the published solution"""
    n=seeds*8;P=np.exp(rng.uniform(np.log(1),np.log(60),n))
    th=np.column_stack([np.log(P),rng.uniform(0,.95,n),-1.2+P*rng.uniform(-.5,.5,n),np.log(10**rng.uniform(-1,2,n)),rng.uniform(-1,1,n),rng.uniform(-np.pi,np.pi,n),rng.uniform(0,np.pi,n),rng.uniform(.4,1.3,n),rng.uniform(-6,-1,n)])
    l=np.concatenate([f(th[i:i+1000]) for i in range(0,n,1000)]);l[~np.isfinite(l)]=-1e300;return th[np.argsort(-l)[:N]].copy()
def run(D,prior=prior0,seed=1,N=80,burn=6000,n=12000,f=None):
    rng=np.random.default_rng(seed);f=f or (lambda q:lnpost(q,D,prior))
    p=start(D,f,rng,N)
    s,l,_=stretch(f,p,burn//2,rng,50)          # first stage; then resample walkers stuck in worse modes
    L=l[-1];p=s[-1].copy();good=np.flatnonzero(L>L.max()-15);p=p[rng.choice(good,N)]+1e-4*rng.normal(size=p.shape)
    s,l,_=stretch(f,p,burn//2,rng,50)
    s,l,a=stretch(f,s[-1].copy(),n,rng,10);return s,l,a
def rhat(s):
    # split-chain over walkers for lnM2
    h=len(s)//2;x=np.stack([s[:h,:,3].mean(1),s[h:2*h,:,3].mean(1)]);
    a,b=s[:h,:,3].ravel(),s[h:2*h,:,3].ravel();return abs(a.mean()-b.mean())/s[:,:,3].std()
Q=[2.5,16,50,84,97.5]
def show(name,s,l,a):
    f=s.reshape(-1,s.shape[-1]);i=np.degrees(np.arccos(f[:,4]))
    q=lambda x:' '.join('%.2f'%v for v in np.percentile(x,Q))
    print(f'{name}: acc {a:.2f} drift {rhat(s):.2f} lnpmax {l.max():.1f}\n   P[{q(np.exp(f[:,0]))}] e[{q(f[:,1])}] i[{q(i)}]\n   M2[{q(np.exp(f[:,3]))}] plx[{q(f[:,7])}] jit[{q(np.exp(f[:,8]))}] P(M2<3)={np.mean(f[:,3]<np.log(3)):.4f} P(<2.2)={np.mean(f[:,3]<np.log(2.2)):.5f}',flush=True)
