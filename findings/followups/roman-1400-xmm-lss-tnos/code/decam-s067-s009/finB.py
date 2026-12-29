"""S067: joint fit of Roman, 2024 and 2015-2018 images; fits without one part, predicting it; planted objects with S067 masked."""
from runB import *; from refine import like; import sys; i='R1400-S067'; RATIO['z']=.65; st=np.array([.01,.01,.01,.01,1e-7,1e-6])
def oldmaps(o,fs,S):
    M=[resample(o,f) for f in fs if np.load(f)['fl'].size]; out=[]
    for m in M:
        c=o.proj(o.unit(S[:,0],S[:,1]))/PX-m['lo']; b={'g':2,'r':3,'i':4,'z':5}[m['band']]; h,w=m['im'].shape; k=(c[:,0]>-20)&(c[:,0]<w+20)&(c[:,1]>-20)&(c[:,1]<h+20)
        for (x,y),mag in zip(c[k],np.minimum(S[k,b],S[k,3])):
            r=(1.0 if mag>23.5 else 1.5 if mag>22 else 2.5 if mag>20 else 4 if mag>18 else 8)/PX; x0,x1=int(max(0,x-r)),int(min(w,x+r+2)); y0,y1=int(max(0,y-r)),int(min(h,y+r+2))
            if x1>x0 and y1>y0: yy,xx=np.mgrid[y0:y1,x0:x1]; q=m['im'][y0:y1,x0:x1]; q[np.hypot(xx-x,yy-y)<r]=np.nan
        v=m['im'][np.isfinite(m['im'])]; z=np.median(v); r=1.4826*np.median(abs(v-z)); m['im']=np.where(np.isfinite(m['im']),np.clip((m['im']-z)/r,-3.5,3.5),0).astype('f4'); m['s']/=max(1,r); out.append(m)
    return out
def fit(o,M,p0,seed=1,N=30000,reps=3):
    T,buf,meta,s=pack(M); td=utc2tdb(T); ob=obs_ctio(T); W=1/np.r_[o.err,o.err]; y=o.obsxy.T.ravel(); fr=lambda p:o.proj(o.sky(p,o.t,o.ob)[0]).T.ravel(); fd=lambda p:o.proj(o.sky(p,td,ob)[0]).ravel(); rng=np.random.default_rng(seed)
    for rep in range(reps):
        R0,D0=fr(p0),fd(p0); JR=np.stack([fr(p0+st*np.eye(6)[k])-R0 for k in range(6)],1); JD=np.stack([fd(p0+st*np.eye(6)[k])-D0 for k in range(6)],1)
        def L(q): u,w=like(D0+JD@q,buf,meta,s,PX); r=(y-R0-JR@q)*W; return .5*max(u,0)**2/max(w,1e-9)-.5*r@r,u/max(w,1e-9)**.5,r@r
        H=(JR*W[:,None]).T@(JR*W[:,None])+JD.T@JD/len(T)*100/.45**2; C=np.linalg.cholesky(np.linalg.inv(H)); x=np.zeros(6); l=L(x); b=(l,x); ch=[]
        for k in range(N):
            xn=x+C@rng.standard_normal(6)*.8; ln=L(xn)
            if np.log(rng.random())<ln[0]-l[0]: x,l=xn,ln
            if l[0]>b[0][0]: b=(l,x)
            if k>N//5 and k%20==0: ch.append(x)
        P=p0+np.array(ch)*st; p0=p0+b[1]*st
    return p0,P,b[0]
SM=GMS*sum(M_ for M_ in M.values()) if False else None
import orb; SM=GMS*sum(orb.M.values())
def bary(o,p): x,v=o.state(p); r=np.linalg.norm(x); a=1/(2/r-v@v/SM); h=np.cross(x,v); e=np.sqrt(1-h@h/SM/a); ep=np.radians(23.4392911); return np.array([a,e,np.degrees(np.arccos((h[2]*np.cos(ep)-h[1]*np.sin(ep))/np.linalg.norm(h))),a*(1-e),r])
def vals(o,p,M):
    T=np.array([m['mjd'] for m in M]); X=o.proj(o.sky(p,utc2tdb(T),obs_ctio(T))[0]); v=np.zeros(len(M))
    for k,m in enumerate(M):
        a,b=np.rint(X[k]/PX).astype(int)-m['lo']; h,w=m['im'].shape; v[k]=m['im'][b,a] if 0<=a<w and 0<=b<h else 0
    return v
def sc(v,M): s=np.array([m['s'] for m in M]); return (v*s).sum()/np.sqrt(((v!=0)*s*s).sum())
if __name__=='__main__':
    o=objB(i); pz,P0=pickle.load(open(f'orbitB_{i}_0.pkl','rb')); A=prep(i)[2]; S=np.load('des_src.npy'); D=oldmaps(o,sorted(glob.glob(f'old/{i}_*.npz')),S)
    # start from the best drawn orbit of the test
    rng=np.random.default_rng(3); C=np.cov(((P0-pz)/st).T); td=[sc(vals(o,p,D),D) for p in pz+rng.multivariate_normal(np.zeros(6),C,4000)*st]; rng=np.random.default_rng(3); pz2=(pz+rng.multivariate_normal(np.zeros(6),C,4000)*st)[int(np.argmax(td))]; print('start',max(td))
    p,P,b=fit(o,A+D,pz2); B=np.array([bary(o,q) for q in P[::3]]); print('joint score %.2f Roman chi2 %.1f / %d'%(b[1],b[2],2*len(o.t)-6),'2024 %.2f old %.2f'%(sc(vals(o,p,A),A),sc(vals(o,p,D),D))); print('bary a e i q r',bary(o,p).round(4),'+-',B.std(0).round(4)); pickle.dump((p,P),open('final_S067.pkl','wb'))
    X=lambda q,T:o.proj(o.sky(q,utc2tdb(T),obs_ctio(T))[0])
    for nm,sel in (('2015-16',lambda m:m['mjd']<57800),('2017-18',lambda m:57800<m['mjd']<58500)):
        K=[m for m in D if sel(m)]; R=[m for m in D if not sel(m)]; p1,P1,_=fit(o,A+R,p,N=15000,reps=2); T=np.array([m['mjd'] for m in K]); e=np.array([X(q,T) for q in P1[::10]]).std(0).max(0); g=np.arange(-60,60.1,2.5); f0=X(p1,T); s=np.array([m['s'] for m in K])
        def at(dx,dy):
            v=np.zeros(len(K))
            for k,m in enumerate(K):
                a,b=np.rint((f0[k]+[dx,dy])/PX).astype(int)-m['lo']; h,w=m['im'].shape; v[k]=m['im'][b,a] if 0<=a<w and 0<=b<h else 0
            return sc(v,K) if (v!=0).any() else 0
        Z=np.array([at(x,y) for x in g for y in g if 8<np.hypot(x,y)<=60]); near=max((at(x,y),x,y) for x in np.arange(-2.16,2.2,.27) for y in np.arange(-2.16,2.2,.27)); print('left out',nm,'images',len(K),'score there %.2f'%at(0,0),'forecast 1sig"',e.round(2),'shifted max %.2f, %d of %d as high'%(Z.max(),(Z>=at(0,0)).sum(),len(Z)),'best nearby',np.round(near,2))
    for bd in 'griz': K=[m for m in A+D if m['band']==bd]; print(bd,len(K),'score %.2f'%sc(vals(o,p,K),K),end=' ; ')
    print()
    for d in(56600.,56950.,57200.): t=np.array([d]); print('forecast',d,X(p,t),np.array([X(q,t)[0] for q in P[::20]]).std(0).round(2),np.degrees(np.arctan2(*o.sky(p,utc2tdb(t),obs_ctio(t))[0][0][[1,0]])))
