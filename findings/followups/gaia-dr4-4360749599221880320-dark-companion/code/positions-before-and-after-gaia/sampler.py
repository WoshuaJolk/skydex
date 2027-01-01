"""numba version of orb.lnpost + DE/stretch ensemble (same model and priors)."""
import sys
import numpy as np,numba as nb
import orbit_model as orb
MX=np.array([3.6,4.2,4.7,5.0,5.6,6.1,6.5,7.0,7.5,8.2]);MY=.88*np.array([1.25,1.1,1.0,0.95,0.87,0.78,0.73,0.68,0.63,0.57]);LX=orb._x;LY=orb._y
@nb.njit(cache=True,fastmath=False)
def ll1(q,t,ce,cn,pf,y,sg,L,iw2,isg,MX,MY,LX,LY,epow):
    lP,e,tp,lM,ci,w,O,pl,lj=q
    if not(-0.7<lP<5.704 and 0<=e<.98 and -2.996<lM<6.908 and abs(ci)<1 and .05<pl<5 and -7<lj<2 and abs(w)<6.2832 and abs(O)<6.2832):return -np.inf
    P=np.exp(lP)
    if abs(tp+1.2)>P/2:return -np.inf
    MA=18.67422+5*np.log10(pl)-10;m1=np.interp(MA-1.42,MX,MY);M2=np.exp(lM);M=m1+M2
    a=pl*M2*(M*P*P)**(1/3)/M;cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
    A=a*(cw*cO-sw*sO*ci);B=a*(cw*sO+sw*cO*ci);F=a*(-sw*cO-cw*sO*ci);G=a*(-sw*sO+cw*cO*ci)
    n=len(t);k=L.shape[1];H=np.zeros((k,k));b=np.zeros(k);j2=np.exp(2*lj);c2=0.;ld=0.;b1=np.sqrt(1-e*e)
    for i in range(n):
        m=2*np.pi*(t[i]-tp)/P;m-=2*np.pi*np.floor((m+np.pi)/(2*np.pi));E=m+.85*e*(1 if m>0 else -1)
        for _ in range(30):
            f=E-e*np.sin(E)-m;g=1-e*np.cos(E);h=e*np.sin(E);s=f/g;s=f/(g-.5*s*h);E-=s
            if abs(s)<1e-10:break
        X=np.cos(E)-e;Y=b1*np.sin(E);r=y[i]-(A*X+F*Y)*cn[i]-(B*X+G*Y)*ce[i]-pl*pf[i]
        v=sg[i]**2+(j2 if isg[i] else 0.);c2+=r*r/v;ld+=np.log(v)
        for u in range(k):
            if L[i,u]!=0:
                b[u]+=r*L[i,u]/v
                for z in range(u+1):H[u,z]+=L[i,u]*L[i,z]/v
    for u in range(k):
        H[u,u]+=iw2[u]
    C=H                              # in-place cholesky + forward solve
    for i in range(k):
        for j in range(i+1):
            s=C[i,j]
            for z in range(j):s-=C[i,z]*C[j,z]
            if i==j:C[i,i]=np.sqrt(s)
            else:C[i,j]=s/C[j,j]
    q2=0.;ldh=0.
    for i in range(k):
        s=b[i]
        for z in range(i):s-=C[i,z]*b[z]
        b[i]=s/C[i,i];q2+=b[i]**2;ldh+=np.log(C[i,i])
    return -.5*(c2-q2)-.5*ld-ldh-lP-np.exp(lj)/.1+lj+np.interp(MA,LX,LY)-4*np.log(pl)+epow*np.log(1-e)
@nb.njit(cache=True)
def many(T,*D):
    o=np.empty(len(T))
    for i in range(len(T)):o[i]=ll1(T[i],*D)
    return o
@nb.njit(cache=True)
def mc(p,l,n,thin,seed,fix,D):
    np.random.seed(seed);N,d=p.shape;out=np.empty((n//thin,N,d));ol=np.empty((n//thin,N));acc=0;nf=d-(1 if fix else 0)
    for it in range(n):
        for i in range(N):
            a=np.random.randint(N);b=np.random.randint(N)
            while a==i:a=np.random.randint(N)
            while b==i or b==a:b=np.random.randint(N)
            lf=0.;u=np.random.random()
            if u<.4:
                z=(np.random.random()+1)**2/2;q=p[a]+z*(p[i]-p[a]);lf=(nf-1)*np.log(z)
            else:
                g=2.38/np.sqrt(2*nf)*(1. if u<.6 else .35 if u<.85 else 1.7 if u<.95 else 1/ (2.38/np.sqrt(2*nf)))
                q=p[i]+g*(p[a]-p[b])
                for j in range(d):
                    if not(fix and j==3):q[j]+=1e-5*np.random.normal()
            lq=ll1(q,*D)
            if np.log(np.random.random())<lq-l[i]+lf:p[i]=q;l[i]=lq;acc+=1
        if it%thin==0 and it//thin<n//thin:out[it//thin]=p;ol[it//thin]=l
    return out,ol,acc/n/N
def pack(D,epow=0.):return tuple(np.ascontiguousarray(np.asarray(x,float)) for x in(D.t,D.ce,D.cn,D.pf,D.y,D.sig,D.L))+(1/np.asarray(D.wid,float)**2,np.asarray(D.isg,bool),MX,MY,LX,LY,float(epow))
def run(D,seed=1,N=80,burn=20000,n=20000,thin=20,fixM=None,seeds=60000,epow=0.):
    rng=np.random.default_rng(seed);A=pack(D,epow);m=seeds;P=np.exp(rng.uniform(np.log(1),np.log(100),m))
    th=np.column_stack([np.log(P),rng.uniform(0,.95,m),-1.2+P*rng.uniform(-.5,.5,m),np.log(10**rng.uniform(-1,2.7,m)),rng.uniform(-1,1,m),rng.uniform(-np.pi,np.pi,m),rng.uniform(0,np.pi,m),rng.uniform(.35,.8,m),rng.uniform(-6,-1,m)])
    if fixM:th[:,3]=np.log(fixM)
    l=many(th,*A);p=th[np.argsort(-np.where(np.isfinite(l),l,-1e300))[:N]].copy();fx=bool(fixM)
    for b in(burn//2,burn//4,burn//4):
        l=many(p,*A);s,L,_=mc(p,l,b,50,int(rng.integers(1e9)),fx,A);l=many(p,*A);g=np.flatnonzero(l>l.max()-14);p=p[rng.choice(g,N)]+1e-4*rng.normal(size=p.shape)*(np.arange(9)!=3 if fx else 1)
    l=many(p,*A);p=p[np.isfinite(l)];l=many(p,*A)
    return mc(p,l,n,thin,int(rng.integers(1e9)),fx,A)
