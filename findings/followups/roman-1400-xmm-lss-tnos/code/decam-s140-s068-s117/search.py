"""Shift-and-stack over all orbits the Roman data allow. Maps live on a tangent-plane grid shared with orb.Obj.proj."""
import sys,glob,pickle,csv,os,time,psutil,numpy as np
psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
import numba as nb; nb.set_num_threads(4)
from orb import *
from astropy.io import fits; from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
import warnings; warnings.simplefilter('ignore')
PX=.27; RATIO={'r':1.0,'i':.72,'g':.75}
def resample(o,f):
    z=np.load(f); w=WCS(fits.Header.fromstring(str(z['hdr']))); ny,nx=z['fl'].shape; x0,y0=int(z['x0']),int(z['y0'])
    s=o.unit(*w.pixel_to_world_values(x0+np.array([0,nx,0,nx]),y0+np.array([0,0,ny,ny]))); c=o.proj(s); lo=np.floor(c.min(0)/PX).astype(int); hi=np.ceil(c.max(0)/PX).astype(int)
    gx,gy=np.arange(lo[0],hi[0]),np.arange(lo[1],hi[1]); 
    def pix(X,Y):
        v=o.h+X[...,None]*PX/206264.806*o.e+Y[...,None]*PX/206264.806*o.n; ra=np.degrees(np.arctan2(v[...,1],v[...,0]))%360; de=np.degrees(np.arctan2(v[...,2],np.hypot(v[...,0],v[...,1]))); x,y=w.world_to_pixel_values(ra,de)
        q=np.stack([np.ones_like(x),x/2000,y/2000],-1); return x+q@z['cx']-x0,y+q@z['cy']-y0
    n=np.unique(np.r_[np.arange(0,len(gx),40),len(gx)-1]); m=np.unique(np.r_[np.arange(0,len(gy),40),len(gy)-1])
    A,B=np.meshgrid(gx[n],gy[m]); xn,yn=pix(A,B)
    from scipy.interpolate import RectBivariateSpline as R
    X=R(gy[m],gx[n],xn,kx=1,ky=1)(gy,gx); Y=R(gy[m],gx[n],yn,kx=1,ky=1)(gy,gx)
    fl=np.where(z['bad'],0,z['fl']); q=map_coordinates(fl,[Y,X],order=1,cval=np.nan).astype('f4'); b=map_coordinates(z['bad'].astype('f4'),[Y,X],order=0,cval=1)>.5; q[b]=np.nan
    return dict(lo=lo,im=q/float(z['sig']),s=10**(.4*(float(z['zp'])-25))*RATIO[str(z['band'])]/float(z['sig']),rel=10**(.4*(float(z['zp'])-25))/float(z['sig']),band=str(z['band']),mjd=float(z['mjd']),night=str(z['caldat']),fwhm=float(z['fwhm'])*.263)
def load(o,files,static=True):
    M=[resample(o,f) for f in files]; M=[m for m in M if m['im'].size]
    lo=np.min([m['lo'] for m in M],0); hi=np.max([m['lo']+m['im'].shape[::-1] for m in M],0)
    if static:
        for b in sorted({m['band'] for m in M}):
            S=[m for m in M if m['band']==b]; num=np.zeros((hi-lo)[::-1],'f4'); den=num.copy(); pn={}
            for m in S:
                a=m['lo']-lo; sl=(slice(a[1],a[1]+m['im'].shape[0]),slice(a[0],a[0]+m['im'].shape[1])); g=np.isfinite(m['im']); v=np.where(g,np.clip(m['im'],-50,1e4),0)*m['rel']; num[sl]+=v; den[sl]+=g*m['rel']**2; m['sl']=sl; m['v']=v; m['d']=g*m['rel']**2
            for n in {m['night'] for m in S}:
                N=[m for m in S if m['night']==n]; u=num.copy(); d=den.copy()
                for m in N: u[m['sl']]-=m['v']; d[m['sl']]-=m['d']
                for m in N:
                    uu,dd=u[m['sl']],d[m['sl']]; ok=dd>2*m['rel']**2; f=np.where(ok,uu/np.where(ok,dd,1),0)*m['rel']  # static flux in units of this map's sigma
                    q=m['im']-f; q[f>4]=np.nan; m['new']=q; m['var']=np.where(ok,1+m['rel']**2/np.where(ok,dd,1),1)
            for m in S: m['im']=m.pop('new')/np.sqrt(m.pop('var')); [m.pop(k) for k in('v','d','sl')]
    for m in M:
        v=m['im'][np.isfinite(m['im'])]
        if v.size>200: k=np.median(v); r=1.4826*np.median(abs(v-k)); m['im']=(m['im']-k)/r; m['s']/=max(r,1)
        m['im']=np.where(np.isfinite(m['im']),np.clip(m['im'],-3.5,3.5),0).astype('f4'); m['ok']=m['im']!=0
    return M
def pack(M):
    T=sorted({m['mjd'] for m in M}); off=[];buf=[];n=0;meta=[]
    for m in M: meta.append([T.index(m['mjd']),m['lo'][0],m['lo'][1],m['im'].shape[1],m['im'].shape[0],n]); buf.append(m['im'].ravel()); n+=m['im'].size
    return np.array(T),np.concatenate(buf),np.array(meta,np.int64),np.array([m['s'] for m in M])
class Track:
    """fast predictor: polynomial in (gamma,gdot) times exposures, plus two fit-error directions"""
    def __init__(s,o,F,t,dch=11.8):
        s.o=o; c=np.array([x[1] for x in F]); s.c0=c.min(); b=F[c.argmin()]; F=[x for x in F if x[1]<s.c0+dch+4]; s.b=b
        s.t=t; s.ob=obs_ctio(t); s.td=utc2tdb(t); G=np.array([[x[0][4],x[0][5]] for x in F]); s.mu=G.mean(0); s.sc=np.abs(G-s.mu).max(0); s.sc[s.sc==0]=1
        P=np.array([o.proj(o.sky(x[0],s.td,s.ob)[0]).ravel() for x in F]); A=s.poly(G); s.K,*_=np.linalg.lstsq(A,P,rcond=None); s.res=np.abs(A@s.K-P).max()
        C=np.array([x[1] for x in F]); s.kc,*_=np.linalg.lstsq(A,C,rcond=None); s.gl=(G[:,0].min(),G[:,0].max()); s.vl=(G[:,1].min(),G[:,1].max())
        f=lambda p:o.proj(o.sky(p,s.td,s.ob)[0]); p=b[0]; f0=f(p); J=np.stack([(f(p+np.eye(6)[k]*.05)-f0)/.05 for k in range(4)],-1).reshape(-1,4); U,S,V=np.linalg.svd(J@np.linalg.cholesky(b[2]),full_matrices=False); s.D=(U[:,:2]*S[:2]).T
        s.G=G; s.dch=dch
    def poly(s,G):
        a,b=((np.atleast_2d(G)-s.mu)/s.sc).T; return np.stack([a**i*b**j for i in range(6) for j in range(6-i)],1)
    def grid(s,step=.45):
        f=np.abs(s.o.proj(s.o.sky(s.o.fit4(s.b[0][4]*1.001,s.b[0][5],s.b[0])[0],s.td,s.ob)[0])-s.o.proj(s.o.sky(s.b[0],s.td,s.ob)[0]))
        g=np.arange(s.gl[0],s.gl[1],s.b[0][4]*1e-4); v=np.arange(s.vl[0],s.vl[1],step/.56*1e-5); A,B=np.meshgrid(g,v,indexing='ij'); Q=np.c_[A.ravel(),B.ravel()]
        from scipy.spatial import Delaunay
        k=Delaunay((s.G-s.mu)/s.sc).find_simplex((Q-s.mu)/s.sc)>=0; Q=Q[k]; ch=s.poly(Q)@s.kc-s.c0; k=ch<s.dch; return Q[k],ch[k]
    def off(s,step=.45,n=3.2):
        m=np.abs(s.D).max(1); k=[np.arange(-np.ceil(n*q/step),np.ceil(n*q/step)+1)*step/q for q in m]; a,b=np.meshgrid(*k,indexing='ij'); ok=a**2+b**2<n*n+.5; return np.c_[a[ok],b[ok]]
@nb.njit(parallel=True,fastmath=True,cache=True)
def scan(P0,ch,Q,D,buf,meta,s,PX,mins,sx,sy):
    """P0 [node,2T]; Q offsets; returns best score, offset index and used information per node"""
    n=len(P0); best=np.full(n,-9.,np.float32); arg=np.zeros(n,np.int64); W=(s*s)
    for i in nb.prange(n):
        for q in range(len(Q)):
            u=0.;w=0.
            for k in range(len(meta)):
                j=meta[k,0]; X=P0[i,2*j]+Q[q,0]*D[0,2*j]+Q[q,1]*D[1,2*j]+sx; Y=P0[i,2*j+1]+Q[q,0]*D[0,2*j+1]+Q[q,1]*D[1,2*j+1]+sy
                a=int(np.floor(X/PX+.5))-meta[k,1]; b=int(np.floor(Y/PX+.5))-meta[k,2]
                if a>=0 and b>=0 and a<meta[k,3] and b<meta[k,4]:
                    v=buf[meta[k,5]+b*meta[k,3]+a]
                    if v!=0.: u+=v*s[k]; w+=W[k]
            if w>mins:
                z=u/np.sqrt(w)
                if z>best[i]: best[i]=z; arg[i]=q
    return best,arg
def files(i,bands='ri'): return [f for f in sorted(glob.glob(f'cut/{i}_*.npz')) if f.rsplit('_',2)[1] in bands]
if __name__=='__main__':
    i=sys.argv[1]; o=objs([i])[i]; F=pickle.load(open(f'fam_{i}.pkl','rb')); t0=time.time(); M=load(o,files(i)); T,buf,meta,s=pack(M); print(i,'maps',len(M),'exposures',len(T),'nights',len({m['night'] for m in M}),'MB',buf.nbytes>>20,round(time.time()-t0),'s',flush=True)
    K=Track(o,F,T); Q,ch=K.grid(); off=K.off(); print('nodes',len(Q),'offsets',len(off),'poly residual"',round(K.res,3),'max info S/N at mag 24.7',round(10**(-.4*(24.7-25))*np.sqrt((s**2).sum()),1),flush=True)
