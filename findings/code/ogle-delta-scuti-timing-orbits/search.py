"""The search that chose the candidates: one star, real light curve, three with whole seasons moved to other years (A1-A3), and the same search for a change of size (B).
usage: python search.py STAR [STAR...]         stars of stars.csv or stars_long.csv (light curves from lightcurves/ or fetched from OGLE)
       python search.py STAR RA DEC PULSATION_PERIOD
Written for speed, hence terse. timing.py is a separate, simpler program that checks its results. Times here: BJD (TDB) minus 2,450,000."""
import sys,zlib,numpy as np,finufft
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
AU=499.004784; T0=7000.; T00=0.
rob=lambda x: 1.4826*np.median(np.abs(x-np.median(x)))
LEAP=[(0,30),(630.5,31),(1179.5,32),(3736.5,33),(4832.5,34),(6109.5,35),(7204.5,36),(7754.5,37)]
def sunbary(t,ra,de):
    """seconds to add to a Sun-centred time to refer it to the barycentre"""
    r,d=np.radians(ra),np.radians(de); n=np.array([np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]); g=np.arange(np.floor(t.min())-1,t.max()+2); return np.interp(t,g,get_body_barycentric('sun',Time(g+2450000.,format='jd',scale='tdb')).xyz.to_value('AU').T@n)*AU
def leap(t): L=np.array(LEAP); return L[np.searchsorted(L[:,0],t,side='right')-1,1]+32.184
def read(path,ra,de,bary=True):
    a=np.loadtxt(path,ndmin=2); t,m,e=a[:,0],a[:,1],a[:,2]; k=(m>5)&(m<30)&(e>0)&(e<1); t,m,e=t[k],m[k],e[k]; o=np.argsort(t); t,m,e=t[o],m[o],e[o]
    return (t+(leap(t)+(sunbary(t,ra,de) if bary else 0))/86400,m,e)
def season(t,ra): return np.floor((t-(5270.+(ra-270.)*365.25/360.)+182.6)/365.25).astype(int)       # year of observation, cut when the star is behind the Sun
class Star:
    """fits the wave; keeps X (nuisance), r (leftover), q = dm/d(delay) in mag per second, M = wave"""
    def __init__(s,t,m,e,ra,P,nh=8,extra=(),seas=True,clip=4.5):
        k=np.abs(m-np.median(m))<8*rob(m); s.t,s.m,s.e0=t[k],m[k],np.hypot(e[k],.003); s.T=s.t-T0; s.f=1/P; s.fd=0.; s.nh=nh; s.extra=list(extra); s.se=season(s.t,ra); s.us=np.unique(s.se); s.good=np.ones(len(s.t),bool); s.e=s.e0.copy(); s.clip=clip; s.seas=seas
        c=np.bincount(np.searchsorted(s.us,s.se)); s.off=(s.se[:,None]==s.us[c>=8]).astype(float) if seas and (c>=8).any() else np.ones((len(s.t),0)); 
        if c.min()<8 or not s.off.shape[1]: s.off=np.column_stack([s.off,(~np.isin(s.se,s.us[c>=8])).astype(float) if s.off.shape[1] else np.ones(len(s.t))])
    def ph(s): return 2*np.pi*((s.f*s.T+.5*s.fd*s.T**2)%1)
    def nuis(s):
        x=s.ph(); C=[s.off]
        for h in range(1,s.nh+1): C+=[np.cos(h*x)[:,None],np.sin(h*x)[:,None]]
        for f in s.extra: y=2*np.pi*((f*s.T)%1); C+=[np.cos(y)[:,None],np.sin(y)[:,None]]
        return np.hstack(C)
    def solve(s,n=3):
        no=s.off.shape[1]
        for it in range(n):
            X=s.nuis(); W=s.good/s.e; A=X*W[:,None]; G=A.T@A; G[np.diag_indices_from(G)]*=1+1e-10; c=np.linalg.solve(G,A.T@(s.m*W)); x=s.ph(); M=np.zeros(len(x)); q=M.copy(); w=2*np.pi*s.f/86400; s.qh=[]
            for h in range(1,s.nh+1): a,b=c[no+2*h-2],c[no+2*h-1]; M+=a*np.cos(h*x)+b*np.sin(h*x); qq=h*w*(a*np.sin(h*x)-b*np.cos(h*x)); q+=qq; s.qh.append(qq)     # m(t-tau) = M + q tau
            s.c,s.X,s.M,s.q=c,X,M,q; s.r=s.m-X@c; z=rob(s.r/s.e0); ex=0.
            if z>1:
                lo,hi=0.,3*rob(s.r)
                for _ in range(25): mid=(lo+hi)/2; lo,hi=(mid,hi) if rob(s.r/np.hypot(s.e0,mid))>1 else (lo,mid)
                ex=hi
                s.e=np.hypot(s.e0,ex)
            else: s.e=s.e0*max(z,.3)
            s.good=np.abs(s.r)<s.clip*s.e
        s.amp=np.array([np.hypot(c[no+2*h-2],c[no+2*h-1]) for h in range(1,s.nh+1)]); s.eamp=np.sqrt(2/np.sum(s.good/s.e**2)); return s
    def tune(s,iters=8,quad=True):
        """refine beat (and its steady change)"""
        for _ in range(iters):
            s.solve(2 if _ else 3); U=Sub(s,drift=False); a,C,_d=U.fit([s.T]+([s.T**2] if quad else [])); w=s.f/86400; s.f-=a[0]*w; 
            if quad: s.fd-=2*a[1]*w
            if abs(a[0])<.1*np.sqrt(C[0,0]) and (not quad or abs(a[1])<.1*np.sqrt(C[1,1])): break
        s.solve(2); return s
    def prune(s): 
        k=np.where(s.amp>4*s.eamp)[0]; s.nh=int(k.max())+1 if len(k) else 1; return s
class Sub:
    """weighted subset with all nuisance terms (and drift of the beat) projected out. q: slope of the channel searched"""
    def __init__(s,X,k=None,q=None,r=None,T=None,drift=True,amp=False):
        k=X.good if k is None else k&X.good; s.k=k; w=1/X.e[k]; s.T=(X.T if T is None else T)[k]; q=X.q if q is None else q; N=X.X[k]; N=N[:,np.abs(N).sum(0)>1e-9]; L=[N]
        if drift: u=s.T/2000.; L+=[(q[k]*u)[:,None],(q[k]*u*u)[:,None],(X.M[k]*u)[:,None],(X.M[k]*u*u)[:,None]] if q is X.q else [(X.q[k]*u)[:,None],(X.q[k]*u*u)[:,None],(X.M[k]*u)[:,None],(X.M[k]*u*u)[:,None]]
        N=np.hstack(L)*w[:,None]; s.Q,_=np.linalg.qr(N); y=(X.r if r is None else r)[k]*w; s.y=y-s.Q@(s.Q.T@y); s.d=q[k]*w; s.n=int(k.sum())
    def fit(s,cols,full=True):
        A=np.column_stack([s.d*(c if len(c)==len(s.d) else c[s.k]) for c in cols]); A=A-s.Q@(s.Q.T@A); C=np.linalg.pinv(A.T@A); b=A.T@s.y; a=C@b; return a,C,float(a@b)
    def at(s,F): x=2*np.pi*F*s.T; return s.fit([np.cos(x),np.sin(x)])
    def scan(s,F,chunk=None):
        """chi-square drop of a sinusoidal delay at every trial orbit frequency (F evenly spaced)"""
        d2=s.d**2; df=F[1]-F[0]; n=len(F); V=np.vstack([(s.d*s.y)[None],(s.Q*s.d[:,None]).T]); A=ft(s.T,V,F[0],df,n); B=ft(s.T,d2[None],2*F[0],2*df,n)[0]
        yc,ys=A[0].real,A[0].imag; Gc,Gs=A[1:].real,A[1:].imag; D=d2.sum(); cc=.5*(D+B.real)-(Gc**2).sum(0); ss=.5*(D-B.real)-(Gs**2).sum(0); cs=.5*B.imag-(Gc*Gs).sum(0); det=np.maximum(cc*ss-cs**2,1e-12*D**2); return (ss*yc**2+cc*ys**2-2*cs*yc*ys)/det
def ft(x,v,f0,df,n):
    """sum v_j exp(+2 pi i f x_j), f = f0 + k df, k = 0..n-1, for each row of v"""
    x=x-T00; c=v*np.exp(2j*np.pi*(((f0+df*(n//2))*x)%1.)); o=finufft.nufft1d1((2*np.pi*df*x+np.pi)%(2*np.pi)-np.pi,np.ascontiguousarray(c.astype(complex)),n,isign=1,eps=1e-9,nthreads=1); return np.atleast_2d(o)
YR=1/365.25
def peak(F,Z,fmin=1/2000.,dead=1/1500.):
    """best peak with period below 1/fmin, and the best other one (one-year aliases of the best do not count)"""
    i=int(np.argmax(Z)); fo=F[i]; far=np.abs(F-fo)>dead
    for y in (YR,-YR): far&=np.abs(np.abs(F+y)-fo)>dead; far&=np.abs(F-abs(fo+y))>dead
    j=int(np.argmax(np.where(far,Z,-1))); return i,j
def fitone(U,f): a,C,Z=U.at(f); s=np.hypot(*a); return a,C,Z,s,np.sqrt(a@C@a)/max(s,1e-9)
F=np.arange(1/4400.,1/20.,1/18000.); FX=(4.,80.)
def spectrum(t,y,w,fmax=80.,os=3.):
    """chi-square drop of a sine at every frequency 0..fmax"""
    T=t-t.mean(); df=1/(os*np.ptp(t)); n=int(fmax/df); n+=n%2; x=(2*np.pi*df*T+np.pi)%(2*np.pi)-np.pi; g=np.exp(1j*np.pi*((n*df*T)%2))                                   # modes -n/2..n/2-1 shifted to 0..n-1
    a=finufft.nufft1d1(x,(w*y*g).astype(complex),n,isign=1,eps=1e-4,nthreads=1); return df*np.arange(n),2*np.abs(a)**2/w.sum()
def extras(X,nmax=8,thr=35.):
    """other beats in the leftovers, kept away from anything an orbit could make"""
    ex=[(0.,.01)]+[(abs(h*X.f+d*1.0027379)-.06,abs(h*X.f+d*1.0027379)+.06) for h in range(1,12) for d in range(-3,4)]
    for _ in range(nmax):
        k=X.good; f,Z=spectrum(X.T[k],X.r[k],1/X.e[k]**2); df=f[1]
        for lo,hi in ex:
            if lo<f[-1]: Z[max(0,int(lo/df)):int(hi/df)+2]=0
        i=int(Z.argmax()); sp=np.ptp(X.T)
        if Z[i]<thr: break
        g=f[i]+np.linspace(-.6,.6,49)/sp; w=1/X.e[k]**2; A=np.exp(2j*np.pi*(np.outer(g,X.T[k])%1.))@(w*X.r[k]); fb=g[np.argmax(np.abs(A))]   # finer frequency
        X.extra.append(fb); ex.append((fb-1.5/sp,fb+1.5/sp)); X.solve(1)
    return X
def judge(X,T,q,other,long=None):
    """search one channel; T may be a shuffled time axis"""
    def mk(k=None,qq=q):
        U=Sub(X,k=k,q=qq,T=T)
        if long is not None:
            x=2*np.pi*long*U.T; A=np.column_stack([U.d*np.cos(x),U.d*np.sin(x)]); A=A-U.Q@(U.Q.T@A); A,_=np.linalg.qr(A); U.Q=np.hstack([U.Q,A]); U.y=U.y-A@(A.T@U.y)
        return U
    U=mk(); G=F if long is None else F[F>1/2000.]; Z=U.scan(G); i,j=peak(G,Z); fo=G[i]
    g=np.linspace(fo-1/18000.,fo+1/18000.,21); g=g[g>0]; z=U.scan(g); fo=g[z.argmax()]; a,C,Zb,s,es=fitone(U,fo); V=mk(qq=other); Zo=V.at(fo)[2]
    o=dict(P=1/fo,Z=Zb,Znext=Z[j],Pnext=1/G[j],Zother=Zo,a=a[0],b=a[1],s=s,es=es,med=float(np.median(Z)))
    g,ng=X.groups; o['Zfree'],o['nfree']=left(U,None,g,ng); x=2*np.pi*fo*U.T; o['Zleft'],o['nleft']=left(U,[np.cos(x),np.sin(x)],g,ng)
    mid=np.median(T[X.good]); hv=[]; dv=[]
    for k in (T<mid,T>=mid):
        H=mk(k); ah,Ch,_=H.at(fo); hv.append(complex(*ah)); D=ah-a; dv.append(float(np.sqrt(max(0,D@np.linalg.pinv(Ch)@D))))
    o.update(s1=abs(hv[0]),s2=abs(hv[1]),ang=abs(np.degrees(np.angle(hv[0]/hv[1]))) if abs(hv[1])>0 else 180.,dv1=dv[0],dv2=dv[1]); return o
def bins(X,parts=3,nmin=8):
    """group number of every point: each season cut into equal thirds by time; -1 where a third has too few points. Moves with its season when seasons are shuffled"""
    g=np.full(len(X.t),-1); j=0
    for u in X.us:
        k=np.where(X.se==u)[0]; a,b=X.t[k].min(),X.t[k].max()+1e-6; h=np.minimum(((X.t[k]-a)/(b-a)*parts).astype(int),parts-1)
        for i in range(parts):
            q=k[h==i]
            if X.good[q].sum()>=nmin: g[q]=j; j+=1
    return g,j
def left(U,cols,g,ng):
    """chi-square still to be gained if the delay may be anything in every group, after the delay columns given; and its number of freedoms"""
    A=U.Q; y=U.y
    if cols is not None: Z=np.column_stack([U.d*c for c in cols]); Z=Z-U.Q@(U.Q.T@Z); Z,_=np.linalg.qr(Z); A=np.hstack([A,Z]); y=y-Z@(Z.T@y)
    gg=g[U.k]; ok=gg>=0; b=np.bincount(gg[ok],(U.d*y)[ok],ng); D=np.bincount(gg[ok],(U.d**2)[ok],ng); H=np.vstack([np.bincount(gg[ok],(U.d*A[:,i])[ok],ng) for i in range(A.shape[1])]).T; w,V=np.linalg.eigh(np.diag(D)-H@H.T); k=w>1e-6*D.max(); return float(((V[:,k].T@b)**2/w[k]).sum()),int(k.sum())
def build(t,m,e,ra,P,nx=8):
    X=Star(t,m,e,ra,P); X.tune(); X.prune(); X.solve(2); extras(X,nx); X.tune(4); X.prune(); X.tune(3); X.groups=bins(X); return X
def run(name,t,m,e,ra,P,null=3,nx=8):
    X=build(t,m,e,ra,P,nx); R=[]; base=dict(star=name,n=int(X.good.sum()),nseas=len(X.us),span=float(np.ptp(X.T)),f=X.f,fd=X.fd,nh=X.nh,nx=len(X.extra),amp1=X.amp[0],ns=float(1/np.sqrt(np.sum((X.q/X.e)[X.good]**2))),rms=float(rob(X.r)))
    def two(kind,T,q,o):
        r=judge(X,T,q,o); R.append(dict(base,kind=kind,**r))
        if r['P']>2000: r=judge(X,T,q,o,long=1/r['P']); R.append(dict(base,kind=kind+'2',**r))
    two('real',X.T,X.q,X.M); two('B',X.T,X.M*2*np.pi*X.f/86400,X.q)                                       # size channel scaled so that s means the same strength
    rng=np.random.default_rng(zlib.crc32(name.encode()))
    for i in range(null):
        for _ in range(50):
            p=rng.permutation(len(X.us)); 
            if len(p)<3 or (p==np.arange(len(p))).sum()<=1: break
        T=X.T+(X.us[p]-X.us)[np.searchsorted(X.us,X.se)]*365.25; two('A%d'%(i+1),T,X.q,X.M)
    return X,R
def passes(d):
    """the frozen rule of TEST.md on a table; returns (pass, near a year)"""
    ok=(d.P<2000)&(d.P>20.05)&(d.Z>=40)&(d.Z>=2*d.Znext)&(d.Zother<=.2*d.Z); r=np.maximum(d.s1,d.s2)/np.maximum(np.minimum(d.s1,d.s2),1e-9); hv=((r<1.5)&(d.ang<20))|((d.dv1<3)&(d.dv2<3)); y=(np.abs(1/d.P-YR)<1/2800)|(np.abs(1/d.P-2*YR)<1/2800); return ok&hv&(d.Zleft<=2*d.nleft+.15*d.Z),y

if __name__=='__main__':
    import os,timing
    a=sys.argv[1:]; Q=[(a[0],*map(float,a[1:]))] if len(a)==4 and not a[1].startswith('OGLE') else [timing.find(x) for x in a]
    for n,ra,de,P in Q:
        timing.load(n,ra,de); X,R=run(n,*read(os.path.join(timing.HERE,'lightcurves','phot_ogle4','I',n+'.dat'),ra,de),ra,P)
        for r in R:
            r['P']=float(r['P']); ok,yr=passes(type('Row',(),{k:np.float64(v) if not isinstance(v,str) else v for k,v in r.items()})); print(n,'%-6s'%r['kind'],'period %7.1f d  delay %4.0f +- %3.0f s  strength %6.0f  next %5.0f  size %5.0f  left %5.0f of %d  %s%s'%(r['P'],r['s'],r['es'],r['Z'],r['Znext'],r['Zother'],r['Zleft'],r['nleft'],'PASS' if ok else 'no',' (near a year)' if yr else ''))
