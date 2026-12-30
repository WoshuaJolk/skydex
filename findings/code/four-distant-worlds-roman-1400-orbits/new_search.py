"""RULE_E search of the 2024-25 season for a D object on a grid matched to the three free directions (distance, radial velocity, one cross offset)."""
import sys,collections; from search import *; from orbB import objB; from run3 import scan3; nb.set_num_threads(6)
SC=3.5/127; CUT='decam_cut'
def loadE(o,fs):
    """loadB with maps kept as half floats and packed to bytes (step 0.028 sigma, 0 = no data), one band at a time."""
    from concurrent.futures import ThreadPoolExecutor as TP
    by=collections.defaultdict(list); out=[]
    for f in fs: by[f.rsplit('_',2)[1]].append(f)
    def one(f):
        m=resample(o,f); m['im']=np.clip(m['im'],-1e4,1e4).astype('f2'); return m
    for b in sorted(by):
        with TP(4) as ex: S=[m for m in ex.map(one,by[b]) if m['im'].size]
        lo=np.min([m['lo'] for m in S],0); hi=np.max([m['lo']+m['im'].shape[::-1] for m in S],0); num=np.zeros((hi-lo)[::-1],'f4'); den=num.copy(); NN=collections.defaultdict(list)
        val=lambda m:(np.where(np.isfinite(m['im']),np.clip(m['im'],-50,1e4),0).astype('f4')*np.float32(m['rel']),np.isfinite(m['im'])*np.float32(m['rel']**2))
        for m in S:
            a=m['lo']-lo; m['a']=a; m['sl']=(slice(a[1],a[1]+m['im'].shape[0]),slice(a[0],a[0]+m['im'].shape[1])); v,d=val(m); num[m['sl']]+=v; den[m['sl']]+=d; NN[m['night']].append(m)
        for ms in NN.values():
            l=np.min([m['a'] for m in ms],0); h=np.max([m['a']+m['im'].shape[::-1] for m in ms],0); q=(slice(l[1],h[1]),slice(l[0],h[0])); un=num[q].copy(); dn=den[q].copy()
            for m in ms:
                k=(slice(m['sl'][0].start-l[1],m['sl'][0].stop-l[1]),slice(m['sl'][1].start-l[0],m['sl'][1].stop-l[0])); v,d=val(m); un[k]-=v; dn[k]-=d; m['k']=k
            for m in ms:
                uu=un[m['k']]; dd=dn[m['k']]; ok=dd>2*m['rel']**2; f=np.where(ok,uu/np.where(ok,dd,1),0)*m['rel']; q2=m['im']-f; q2[f>4]=np.nan; im=q2/np.sqrt(np.where(ok,1+m['rel']**2/np.where(ok,dd,1),1)); v=im[np.isfinite(im)]
                if v.size>200: c=np.median(v); r=1.4826*np.median(abs(v-c)); im=(im-c)/r; m['s']/=max(r,1)
                g=np.isfinite(im); z=np.rint(np.clip(np.where(g,im,0),-3.5,3.5)/SC); z=np.where(g&(z==0),1,z); m['im']=z.astype('i1')
        for m in S: [m.pop(k) for k in('sl','a','k')]
        out+=S; print(b,len(S),'maps loaded',flush=True)
    out.sort(key=lambda m:(m['night'],m['mjd'],m['band'])); return out
def exps(meta,ng):
    c=np.r_[0,np.flatnonzero((np.diff(meta[:,0])!=0)|(np.diff(ng)!=0))+1,len(meta)]; return np.array([(a,b,meta[a,0],ng[a]) for a,b in zip(c[:-1],c[1:])],np.int64)
@nb.njit(parallel=True,fastmath=True,cache=True)
def scanE(P0,Q,D,buf,meta,s,ex,PX,mins,sx,sy,CL,SC):
    n=len(P0); best=np.full(n,-9.,np.float32); arg=np.zeros(n,np.int64); L=len(ex)
    for i in nb.prange(n):
        for q in range(len(Q)):
            U=0.;W=0.;u=0.;w=0.
            for e in range(L):
                j=ex[e,2]; X=int(np.floor((P0[i,2*j]+Q[q,0]*D[0,2*j]+Q[q,1]*D[1,2*j]+sx)/PX+.5)); Y=int(np.floor((P0[i,2*j+1]+Q[q,0]*D[0,2*j+1]+Q[q,1]*D[1,2*j+1]+sy)/PX+.5))
                for k in range(ex[e,0],ex[e,1]):
                    a=X-meta[k,1]; b=Y-meta[k,2]
                    if a>=0 and b>=0 and a<meta[k,3] and b<meta[k,4]:
                        v=buf[meta[k,5]+b*meta[k,3]+a]
                        if v!=0: u+=v*SC*s[k]; w+=s[k]*s[k]
                if e==L-1 or ex[e+1,3]!=ex[e,3]:
                    if w>0: z=u/np.sqrt(w); U+=np.sqrt(w)*min(max(z,-CL),CL); W+=w
                    u=0.;w=0.
            if W>mins:
                z=U/np.sqrt(W)
                if z>best[i]: best[i]=z; arg[i]=q
    return best,arg
class Grid:
    def __init__(s,o,F,T,step=.5):
        s.K=K=Track(o,F,T); g0,v0=K.b[0][4],K.b[0][5]; f=lambda g,v:(K.poly([g,v])@K.K)[0].reshape(-1,2); b=f(g0,v0); dg=f(g0*1.0001,v0)-b; dv=f(g0,v0+1e-5)-b
        sg=np.linalg.norm(dg,axis=1).max()/1e-4; dvs=dv-dg*np.sum(dv*dg)/np.sum(dg*dg); sv=np.linalg.norm(dvs-dvs.mean(0),axis=1).max()/1e-5
        G=np.arange(K.gl[0],K.gl[1],g0*step/sg); V=np.arange(K.vl[0],K.vl[1],step*1.3/sv); A,B=np.meshgrid(G,V,indexing='ij'); Q=np.c_[A.ravel(),B.ravel()]
        from scipy.spatial import Delaunay
        k=Delaunay((K.G-K.mu)/K.sc).find_simplex((Q-K.mu)/K.sc)>=0; Q=Q[k]; ch=np.concatenate([K.poly(q)@K.kc for q in np.array_split(Q,1+len(Q)//200000)])-K.c0; k=ch<K.dch; s.Q=Q[k]; s.ch=ch[k]
        d=[K.D[j].reshape(-1,2).mean(0) for j in(0,1)]; u=dg.mean(0)/np.linalg.norm(dg.mean(0)); pr=np.array([d[0]@u,d[1]@u]); th=np.array([-pr[1],pr[0]])/np.linalg.norm(pr); size=np.linalg.norm((th@K.D).reshape(-1,2),axis=1).max(); n=np.ceil(3.2*size/step); s.off=np.arange(-n,n+1)[:,None]*(step/size)*th; s.lost=np.linalg.svd(np.stack([dg.ravel(),dv.ravel(),th@K.D,((pr/np.linalg.norm(pr))@K.D)]),compute_uv=False)
    def path(s,Q): return s.K.poly(Q)@s.K.K
def prep(i):
    o=objB(i); F=pickle.load(open(f'famB_{i}.pkl','rb')); fs=[f for f in sorted(glob.glob(f'decam_cut/{i}_*.npz')) if float(os.path.basename(f).split('_')[1])<60830]; M=loadE(o,fs); T,buf,meta,s=pack(M); U=sorted({m['night'] for m in M}); ng=np.array([U.index(m['night']) for m in M]); return o,F,M,T,buf,meta,s,ng
def search(G,buf,meta,s,ng,mins,x=0.,y=0.,ntop=6,chunk=60000):
    R=[]
    for a in range(0,len(G.Q),chunk):
        b,q=scanE(G.path(G.Q[a:a+chunk]),G.off,G.K.D,buf,meta,s,exps(meta,ng),PX,mins,x,y,3.5,SC); k=np.argsort(-b)[:300]; R+=[(float(b[j]),a+j,int(q[j])) for j in k]
    R.sort(reverse=True); return R
if __name__=='__main__':
    from mins import info_min
    i,ncon,ninj,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); mags=[float(m) for m in sys.argv[5].split(',')]; rng=np.random.default_rng(seed); t0=time.time(); o,F,M,T,buf,meta,s,ng=prep(i); G=Grid(o,F,T); print(i,'maps',len(M),collections.Counter(m['band'] for m in M),'nights',ng.max()+1,'MB',buf.nbytes>>20,'nodes',len(G.Q),'offsets',len(G.off),'paths %.2g'%(len(G.Q)*len(G.off)),'singular',G.lost.round(2),'load s',round(time.time()-t0),flush=True)
    mins=info_min(G.K,G.Q,G.ch,meta,s,buf,PX)
    w=np.exp(-.5*G.ch); w/=w.sum(); E=[]
    for k in rng.choice(len(G.Q),300,p=w):
        P=G.path(G.Q[k])[0]; I=0
        for m,(j,lx,ly,nx,ny,st) in enumerate(meta):
            a=int(round(P[2*j]/PX))-lx;b=int(round(P[2*j+1]/PX))-ly
            if 0<=a<nx and 0<=b<ny and buf[st+b*nx+a]!=0: I+=s[m]**2
        E.append(I**.5)
    for r in mags: print('expected S/N at r',r,'10/50/90%',np.percentile(np.array(E)*10**(-.4*(r-25)),[10,50,90]).round(1))
    t0=time.time(); R=search(G,buf,meta,s,ng,mins); print('search s',round(time.time()-t0,1),'images used in cutoff %.3g'%mins,flush=True); top=[]
    pth=lambda r:G.path(G.Q[r[1]])[0]+G.off[r[2]]@G.K.D
    for r in R:
        p=pth(r)
        if all(np.abs(p-q).max()>3 for _,q in top): top.append((r,p))
        if len(top)==5: break
    def at(m,p,B): 
        j,lx,ly,nx,ny,st=meta[m]; a=int(round(p[2*j]/PX))-lx; b=int(round(p[2*j+1]/PX))-ly; return B[st+b*nx+a]*SC if 0<=a<nx and 0<=b<ny else 0.
    for r,p in top:
        z=np.array([at(m,p,buf) for m in range(len(meta))]); bd=np.array([m['band'] for m in M]); sc=lambda k:(z[k]*s[k]).sum()/max(1e-9,(s[k][z[k]!=0]**2).sum())**.5; N=[sc(ng==n) for n in range(ng.max()+1) if (z[ng==n]!=0).any()]
        print('score %.2f'%r[0],'d %.3f vr %.6f dchi2 %.2f'%(1/G.Q[r[1],0],G.Q[r[1],1],G.ch[r[1]]),'g %.2f r %.2f i %.2f r+i %.2f'%tuple(sc(k) for k in(bd=='g',bd=='r',bd=='i',bd!='g')),'images',(z!=0).sum(),'nights +',sum(v>0 for v in N),'/',len(N),flush=True)
    pickle.dump([(r[0],G.Q[r[1]],p,T) for r,p in top],open(f'topE_{i}.pkl','wb'))
    def box(k,p,h):
        j,lx,ly,nx,ny,st=meta[k]; X,Y=p[2*j]/PX-lx,p[2*j+1]/PX-ly; x0,y0=int(X),int(Y); ya,xa=max(0,y0-h),max(0,x0-h); yy,xx=np.mgrid[ya:max(ya,min(ny,y0+h+1)),xa:max(xa,min(nx,x0+h+1))]; return np.hypot(xx-X,yy-Y),st+yy*nx+xx
    for k in range(len(meta)):
        r,ix=box(k,top[0][1],10); 
        if ix.size: buf[ix[r<2.5/PX]]=0
    mm=search(G,buf,meta,s,ng,mins)[0][0]; print('masked, unshifted %.2f'%mm,flush=True); C=[]
    for n in range(ncon): r,t=rng.uniform(15,45),rng.uniform(0,6.283); C.append(search(G,buf,meta,s,ng,mins,r*np.cos(t),r*np.sin(t))[0][0])
    if C: print('controls',len(C),'median %.2f max %.2f'%(np.median(C),max(C)),np.sort(C)[-5:].round(2),flush=True)
    for r in mags:
        Z=[]
        for n in range(ninj):
            k=rng.choice(len(G.Q),p=w); p=G.path(G.Q[k])[0]+rng.standard_normal(2).clip(-2,2)@G.K.D; old=[]
            for m in range(len(meta)):
                d,ix=box(m,p,9)
                if ix.size: v=buf[ix].copy(); old.append((ix,v)); y=np.rint(np.clip(v*SC+s[m]*10**(-.4*(r-25))*np.exp(-d**2/(4*(M[m]['fwhm']/2.355/PX)**2)),-3.5,3.5)/SC); buf[ix]=np.where(v!=0,np.where(y==0,1,y),0).astype('i1')
            Z.append(search(G,buf,meta,s,ng,mins)[0][0])
            for ix,v in reversed(old): buf[ix]=v
        print(f'planted r={r:.2f}: {sum(z>max(C) for z in Z)}/{ninj} beat controls',np.round(Z,1),flush=True)
