# Season-by-season eclipse timing for one star. Everything here runs without the Python lock, so many stars go in parallel.
import numpy as np, numba as nb
from math import cos, sin, pi, sqrt, floor
TW=2*pi; MAXSEG=48; KMAX=12
jit=nb.njit(nogil=True,cache=True,fastmath=False)

@jit
def segments(t,sv,n,seg,nmin,gap,maxlen):
    # split at observing gaps or a change of survey, then fold thin pieces into a close neighbour of the same survey
    s=0;start=0
    for i in range(n):
        if i>0 and (t[i]-t[i-1]>gap or sv[i]!=sv[i-1] or t[i]-t[start]>maxlen): s+=1; start=i
        seg[i]=s
    ns=s+1
    while True:
        cnt=np.zeros(ns);ts=np.zeros(ns);sg=np.zeros(ns)
        for i in range(n): cnt[seg[i]]+=1; ts[seg[i]]+=t[i]; sg[seg[i]]=sv[i]
        ts/=np.maximum(cnt,1)
        j=-1;best=1e9
        for k in range(ns):
            if cnt[k]<nmin and cnt[k]<best:
                ok=(k>0 and sg[k-1]==sg[k] and ts[k]-ts[k-1]<430) or (k<ns-1 and sg[k+1]==sg[k] and ts[k+1]-ts[k]<430)
                if ok: j=k;best=cnt[k]
        if j<0 or ns<=1: break
        dl=ts[j]-ts[j-1] if (j>0 and sg[j-1]==sg[j]) else 1e9
        dr=ts[j+1]-ts[j] if (j<ns-1 and sg[j+1]==sg[j]) else 1e9
        cut=j if dl<=dr else j+1      # every index >= cut moves down by one
        for i in range(n):
            if seg[i]>=cut: seg[i]-=1
        ns-=1
    return ns

@jit
def sums(t,ph,m,w,seg,good,n,ns,K,W,D,yy,cnt,tm):
    W[:]=0;D[:]=0;yy[:]=0;cnt[:]=0;tm[:]=0;sw=np.zeros(ns)
    for i in range(n):
        if not good[i]: continue
        p=ph[i];p-=floor(p);z=complex(cos(TW*p),sin(TW*p));c=complex(1.0,0.0);s=seg[i]
        for k in range(2*K+1):
            W[s,k]+=w[i]*c
            if k<=K: D[s,k]+=w[i]*m[i]*c
            c*=z
        yy[s]+=w[i]*m[i]*m[i];cnt[s]+=1;tm[s]+=w[i]*t[i];sw[s]+=w[i]
    for s in range(ns): tm[s]=tm[s]/sw[s] if sw[s]>0 else 0.0

@jit
def solve_spd(A,b,p):
    for j in range(p):
        d=A[j,j]
        for k in range(j): d-=A[j,k]*A[j,k]
        if d<=1e-12: return False
        d=sqrt(d);A[j,j]=d
        for i in range(j+1,p):
            v=A[i,j]
            for k in range(j): v-=A[i,k]*A[j,k]
            A[i,j]=v/d
    for i in range(p):
        v=b[i]
        for k in range(i): v-=A[i,k]*b[k]
        b[i]=v/A[i,i]
    for i in range(p-1,-1,-1):
        v=b[i]
        for k in range(i+1,p): v-=A[k,i]*b[k]
        b[i]=v/A[i,i]
    return True

@jit
def template(W,D,off,dl,use,ns,K,var,C):
    Wt=np.zeros(2*K+1,np.complex128);Dt=np.zeros(K+1,np.complex128)
    for s in range(ns):
        if not use[s]: continue
        r=complex(cos(TW*dl[s]),-sin(TW*dl[s]));c=complex(1.0,0.0)
        for k in range(2*K+1):
            Wt[k]+=W[s,k]*c
            if k<=K: Dt[k]+=(D[s,k]-off[s]*W[s,k])*c
            c*=r
    p=2*K+1;A=np.zeros((p,p));b=np.zeros(p)
    A[0,0]=Wt[0].real+1e-9;b[0]=Dt[0].real
    for j in range(1,K+1):
        cj=2*j-1;sj=2*j
        A[cj,0]=Wt[j].real;A[sj,0]=Wt[j].imag;b[cj]=Dt[j].real;b[sj]=Dt[j].imag
        for k in range(1,j+1):
            ck=2*k-1;sk=2*k;dr=Wt[j-k].real;di=Wt[j-k].imag;pr=Wt[j+k].real;pi_=Wt[j+k].imag
            A[cj,ck]=0.5*(dr+pr);A[sj,sk]=0.5*(dr-pr);A[sj,ck]=0.5*(pi_+di)
            if sk<=cj: A[cj,sk]=0.5*(pi_-di)
        lam=j*j/(2.25*var+1e-6);A[cj,cj]+=lam;A[sj,sj]+=lam
    if not solve_spd(A,b,p): return False
    C[0]=0
    for k in range(1,K+1): C[k]=complex(b[2*k-1],-b[2*k])
    return True

@jit
def prep(Ws,Ds,C,K,G,H,S):
    for k in range(K+1): G[k]=C[k]*Ds[k];S[k]=C[k]*Ws[k]
    for n in range(2*K+1):
        a=complex(0.0,0.0)
        for j in range(max(1,n-K),min(K,n-1)+1): a+=C[j]*C[n-j]
        b=complex(0.0,0.0)
        for j in range(n+1,K+1): b+=C[j]*C[j-n].conjugate()
        H[n]=0.5*(a+(b if n==0 else 2*b))*Ws[n]

@jit
def chi(G,H,S,yy,sm,sw,so,K,d):
    r=complex(cos(TW*d),-sin(TW*d));c=complex(1.0,0.0);g=0.0;h=0.0;st=0.0
    for n in range(2*K+1):
        h+=(H[n]*c).real
        if 1<=n<=K: g+=(G[n]*c).real;st+=(S[n]*c).real
        c*=r
    q=sm-st
    return yy-2*g+h-q*q/(sw+so), q/(sw+so)

@jit
def seek(G,H,S,yy,sm,sw,so,K,d0,half,sp2,s2):
    # best shift near d0: likelihood plus a pull toward the predicted position
    m=max(5,int(2*half*K*10)+1);bd=d0;bc=1e300
    for i in range(m):
        d=d0-half+2*half*i/(m-1);c,_=chi(G,H,S,yy,sm,sw,so,K,d);c=c/s2+(d-d0)**2/sp2
        if c<bc: bc=c;bd=d
    h=0.002/K*2
    for _ in range(6):
        c0,_o=chi(G,H,S,yy,sm,sw,so,K,bd);cp,_o=chi(G,H,S,yy,sm,sw,so,K,bd+h);cm,_o=chi(G,H,S,yy,sm,sw,so,K,bd-h)
        g=(cp-cm)/(2*h)/s2+2*(bd-d0)/sp2;hh=(cp-2*c0+cm)/(h*h)/s2+2/sp2
        if hh<=0: break
        st=-g/hh;st=min(max(st,-0.02),0.02);bd+=st
        if abs(st)<1e-6: break
    c0,off=chi(G,H,S,yy,sm,sw,so,K,bd);cp,_o=chi(G,H,S,yy,sm,sw,so,K,bd+h);cm,_o=chi(G,H,S,yy,sm,sw,so,K,bd-h)
    return bd,c0,(cp-2*c0+cm)/(h*h),off

@jit
def run_from(W,D,yy,cnt,tm,ns,K,var,so,mode,ref,dl,er,off,C,q,sv0,nit,halfmax):
    # mode 0: start from everything folded at the listed period. mode 1: start from one good season and track outward.
    use=np.zeros(ns,np.bool_);G=np.zeros(K+1,np.complex128);H=np.zeros(2*K+1,np.complex128);S=np.zeros(K+1,np.complex128)
    for s in range(ns): use[s]=cnt[s]>0;dl[s]=0;er[s]=9.0;off[s]=0
    s2=1.0;tot=1e300;k0=min(K,4)
    for it in range(nit):
        Ku=K if (mode==0 or it>0) else k0
        for k in range(len(C)): C[k]=0
        if mode==1 and it==0:
            u=np.zeros(ns,np.bool_);u[ref]=True;have=cnt[ref]
            j=1
            while have<30 and j<ns:
                if ref-j>=0 and cnt[ref-j]>0 and have<30: u[ref-j]=True;have+=cnt[ref-j]
                if ref+j<ns and cnt[ref+j]>0 and have<30: u[ref+j]=True;have+=cnt[ref+j]
                j+=1
            if not template(W,D,off,dl,u,ns,Ku,var,C): return 1e300
        else:
            if not template(W,D,off,dl,use,ns,Ku,var,C): return 1e300
        prev=dl.copy();tot=0.0;nn=0.0
        for direction in range(2):
            x=0.0;v=0.0;p00=1e-4;p01=0.0;p11=sv0*sv0;tl=tm[ref]
            if it>0: x=prev[ref]
            rng=range(ref,ns) if direction==0 else range(ref-1,-1,-1)
            if direction==1: x=dl[ref];p00=max(er[ref]**2,1e-6)
            for s in rng:
                if not use[s]: continue
                dt=tm[s]-tl;adt=abs(dt)
                if s!=ref:
                    x=x+v*dt;pp00=p00+2*p01*dt+p11*dt*dt+q*adt**3/3;pp01=p01+p11*dt+q*dt*adt/2;p11=p11+q*adt;p00=pp00;p01=pp01
                sp2=p00+1e-5;half=min(halfmax,max(0.05,4*sqrt(sp2)));cen=x
                if it>1: cen=prev[s];sp2=0.01;half=0.12
                prep(W[s],D[s],C,Ku,G,H,S)
                d,c0,cu,o=seek(G,H,S,yy[s],D[s,0].real,W[s,0].real,so,Ku,cen,half,sp2,s2)
                dl[s]=d;off[s]=o;red=max(1.0,c0/max(1.0,cnt[s]-2.0))
                e2=2*red/cu if cu>0 else 81.0
                er[s]=min(9.0,sqrt(e2));tot+=c0;nn+=cnt[s]
                R=min(e2,1.0)+1e-6;Si=p00+R;k0g=p00/Si;k1=p01/Si;y=d-x
                x+=k0g*y;v+=k1*y;p11-=k1*p01;p01*=(1-k0g);p00*=(1-k0g);tl=tm[s]
        s2=max(1.0,tot/max(1.0,nn-2*K-2.0*ns))
    return tot

@jit
def season_freq(t,y,w,seg,good,n,ns,f0,fr,sf,se):
    # best local frequency in each season on its own, from a 2-harmonic fit scanned over f0*(1+-fr)
    K=2;p=5;sf[:]=np.nan;se[:]=np.nan;C=np.zeros(3,np.complex128)
    for s in range(ns):
        c=0;a=1e18;b=-1e18
        for i in range(n):
            if seg[i]==s and good[i]: c+=1;a=min(a,t[i]);b=max(b,t[i])
        if c<20 or b-a<40: continue
        x=np.empty(c);z=np.empty(c);v=np.empty(c);c=0
        for i in range(n):
            if seg[i]==s and good[i]: x[c]=t[i]-0.5*(a+b);z[c]=y[i];v[c]=w[i];c+=1
        q=(v*z).sum()/v.sum()
        for i in range(c): z[i]-=q
        yy=(v*z*z).sum();h=0.12/(b-a);nf=int(2*fr*f0/h)+3;pw=np.empty(nf);W=np.zeros((1,5),np.complex128);D=np.zeros((1,3),np.complex128)
        use=np.ones(1,np.bool_);o=np.zeros(1);var=yy/v.sum()
        for j in range(nf):
            f=f0+(j-(nf-1)/2)*h;W[:]=0;D[:]=0
            for i in range(c):
                u=x[i]*f;u-=floor(u);r=complex(cos(TW*u),sin(TW*u));g=complex(1.0,0.0)
                for k in range(5):
                    W[0,k]+=v[i]*g
                    if k<=2: D[0,k]+=v[i]*z[i]*g
                    g*=r
            pw[j]=0.0
            if template(W,D,o,o,use,1,K,var,C):
                e=0.0
                for k in range(1,3): e+=(C[k]*D[0,k]).real
                pw[j]=e      # about the drop in chi2
        j=int(np.argmax(pw))
        if j==0 or j==nf-1: continue
        cu=2*pw[j]-pw[j-1]-pw[j+1]
        if cu<=0: continue
        sh=0.5*(pw[j+1]-pw[j-1])/cu;red=max(1.0,(yy-pw[j])/max(1.0,c-6.0))
        if pw[j]/red<25: continue
        sf[s]=f0+(j-(nf-1)/2+sh)*h;se[s]=h*sqrt(2*red/cu)

@jit
def polyfit(x,y,e,n,deg,c):
    # weighted polynomial fit; returns chi2
    p=deg+1;A=np.zeros((p,p));b=np.zeros(p)
    for i in range(n):
        if not (e[i]>0): continue
        w=1/(e[i]*e[i]);v=1.0;q=np.empty(p)
        for j in range(p): q[j]=v;v*=x[i]
        for j in range(p):
            b[j]+=w*q[j]*y[i]
            for k in range(j+1): A[j,k]+=w*q[j]*q[k]
    c[:]=0
    if not solve_spd(A,b,p): return 1e300
    ch=0.0
    for i in range(n):
        if not (e[i]>0): continue
        v=0.0
        for j in range(p-1,-1,-1): v=v*x[i]+b[j]
        ch+=((y[i]-v)/e[i])**2
    for j in range(p): c[j]=b[j]
    return ch

@jit
def core(t,ph,y,w,seg,good,n,ns,K,W,D,yy,cnt,tm,dl,er,off,C,nit):
    d2=np.zeros(ns);e2=np.zeros(ns);o2=np.zeros(ns);C2=np.zeros(K+1,np.complex128);so=1/0.4**2;mode=0;tot=1e300
    for ps in range(2):
        sums(t,ph,y,w,seg,good,n,ns,K,W,D,yy,cnt,tm)
        sw=0.0;sy=0.0;sn=0.0
        for s in range(ns): sw+=W[s,0].real;sy+=yy[s]-D[s,0].real**2/max(W[s,0].real,1e-9);sn+=cnt[s]
        if sn<30: return 1e300,0
        var=max(sy/sw,1e-6);ref=0;b=-1.0
        for s in range(ns):
            if W[s,0].real>b and cnt[s]>=min(20.0,cnt.max()): b=W[s,0].real;ref=s
        ta=run_from(W,D,yy,cnt,tm,ns,K,var,so,0,ref,dl,er,off,C,2.7e-11,2e-4,nit,0.25)
        tb=run_from(W,D,yy,cnt,tm,ns,K,var,so,1,ref,d2,e2,o2,C2,2.7e-11,2e-4,nit+1,0.25)
        mode=0;tot=ta
        if tb<ta*0.98:
            mode=1;tot=tb;dl[:]=d2;er[:]=e2;off[:]=o2;C[:]=C2
        if tot>=1e299: return tot,mode
        if ps==0:
            q=np.empty(n);r=np.empty(n);c=0
            for i in range(n):
                if not good[i]: continue
                s=seg[i];p=ph[i]-dl[s];mod=off[s]
                for k in range(1,K+1): mod+=C[k].real*cos(TW*k*p)-C[k].imag*sin(TW*k*p)
                r[i]=y[i]-mod;q[c]=abs(r[i]);c+=1
            sg=1.4826*np.median(q[:c])+1e-4;bad=0
            for i in range(n):
                if good[i] and abs(r[i])>6*sg: good[i]=False;bad+=1
            if bad==0: break
    return tot,mode

@jit
def whole(W,D,yy,ns,K,var,tau,base,C,zo,G,H,S,dl,use,nit):
    # chi2 when all seasons follow one smooth timing curve tau, with a shared light-curve shape and a free brightness level each season
    so=1/0.4**2;tot=1e300
    for s in range(ns): dl[s]=tau[s]-base[s]
    for _ in range(nit):
        if not template(W,D,zo,dl,use,ns,K,var,C): return 1e300
        tot=0.0
        for s in range(ns):
            prep(W[s],D[s],C,K,G,H,S);c,o=chi(G,H,S,yy[s],D[s,0].real,W[s,0].real,so,K,dl[s]);tot+=c;zo[s]=o
    return tot

@jit
def ephem(W,D,yy,ns,K,var,u,base,q,np_,step,zo,maxit):
    # refine a polynomial timing curve (np_ coefficients: yr, yr^2, yr^3) directly on the brightness data
    C=np.zeros(K+1,np.complex128);G=np.zeros(K+1,np.complex128);H=np.zeros(2*K+1,np.complex128);S=np.zeros(K+1,np.complex128);dl=np.zeros(ns);tau=np.zeros(ns);use=np.ones(ns,np.bool_)
    def_=0
    for s in range(ns): tau[s]=q[0]*u[s]+q[1]*u[s]**2+q[2]*u[s]**3
    best=whole(W,D,yy,ns,K,var,tau,base,C,zo,G,H,S,dl,use,3);st=step.copy();z2=zo.copy()
    for it in range(maxit):
        moved=False
        for j in range(np_):
            for sg in(1.0,-1.0):
                old=q[j];q[j]=old+sg*st[j];z2[:]=zo
                for s in range(ns): tau[s]=q[0]*u[s]+q[1]*u[s]**2+q[2]*u[s]**3
                c=whole(W,D,yy,ns,K,var,tau,base,C,z2,G,H,S,dl,use,2)
                if c<best-1e-9: best=c;zo[:]=z2;moved=True;break
                q[j]=old
        if not moved:
            st*=0.5
            if st[0]<0.03*step[0]: break
    return best

@jit
def steady(W,D,yy,ns,K,var,u,span,bmax,out):
    # best steady orbit: scan every period near the listed one
    C=np.zeros(K+1,np.complex128);G=np.zeros(K+1,np.complex128);H=np.zeros(2*K+1,np.complex128);S=np.zeros(K+1,np.complex128);dl=np.zeros(ns);tau=np.zeros(ns);use=np.ones(ns,np.bool_)
    z0=np.zeros(ns);base=np.zeros(ns)
    for s in range(ns): z0[s]=D[s,0].real/max(W[s,0].real,1e-9)
    h=0.3/(K*span);n=int(bmax/h);v=np.empty(2*n+1);zo=z0.copy()
    for j in range(2*n+1):
        b=(j-n)*h;zo[:]=z0
        for s in range(ns): tau[s]=b*u[s]
        v[j]=whole(W,D,yy,ns,K,var,tau,base,C,zo,G,H,S,dl,use,1)
    best=1e300;q=np.zeros(3);stp=np.array([h/3,0.0,0.0])
    for _ in range(3):
        j=int(np.argmin(v))
        if v[j]>=1e299: break
        q[0]=(j-n)*h;q[1]=0;q[2]=0;zo[:]=z0;c=ephem(W,D,yy,ns,K,var,u,base,q,1,stp,zo,12)
        if c<best: best=c;out[0]=q[0]
        for i in range(max(0,j-2),min(2*n+1,j+3)): v[i]=1e300
    return best

@jit
def star(t,m,e,sv,n,P0,K,nmin,ot,od,oe,on,osv,st,sf,se,always):
    # returns the number of seasons. st: 0 N, 1 K, 2 rms about season means, 3 rms with free season shifts, 4 rms at the listed period,
    # 5 mode (+10 if the local-period phase model won), 6 amplitude, 7 reduced chi2, 8 span d, 9 local dP/dt/P per yr, 10 its error, 11 seasons used
    st[:]=np.nan;od[:]=np.nan;ot[:]=np.nan;oe[:]=np.nan;on[:]=0;sf[:]=np.nan;se[:]=np.nan
    if n<30: return 0
    good=np.ones(n,np.bool_);w=np.empty(n);y=np.empty(n)
    for s in range(6):
        c=0
        for i in range(n): c+=sv[i]==s
        if c==0: continue
        x=np.empty(c);c=0
        for i in range(n):
            if sv[i]==s: x[c]=m[i];c+=1
        md=np.median(x)
        for i in range(n):
            if sv[i]==s:
                y[i]=m[i]-md
                if e[i]>0.35 or e[i]<=0 or y[i]>6 or y[i]<-4: good[i]=False
    for i in range(n): w[i]=1/(e[i]*e[i]+0.006**2)
    seg=np.zeros(n,np.int64);ns=segments(t,sv,n,seg,nmin,45.0,270.0)
    if ns>MAXSEG: ns=segments(t,sv,n,seg,nmin,45.0,400.0)
    if ns>MAXSEG or ns<2: return 0
    f0=1/P0;tref=t[n//2];ph=np.empty(n);g0=good.copy()
    for i in range(n): ph[i]=(t[i]-tref)*f0
    W=np.zeros((ns,2*K+1),np.complex128);D=np.zeros((ns,K+1),np.complex128);yy=np.zeros(ns);cnt=np.zeros(ns);tm=np.zeros(ns)
    dl=np.zeros(ns);er=np.zeros(ns);off=np.zeros(ns);C=np.zeros(K+1,np.complex128)
    tot,mode=core(t,ph,y,w,seg,good,n,ns,K,W,D,yy,cnt,tm,dl,er,off,C,4)
    base=np.zeros(ns);Wf=W;Df=D;yf=yy;tf=tm;tm0=tm.copy()
    if tot>=1e299: return 0
    s0=0.0;s1=0.0;sww=0.0;nn=0.0;C0=np.zeros(K+1,np.complex128);use=np.ones(ns,np.bool_);z=np.zeros(ns);zo=np.zeros(ns)
    G=np.zeros(K+1,np.complex128);H=np.zeros(2*K+1,np.complex128);S=np.zeros(K+1,np.complex128)
    for s in range(ns): zo[s]=D[s,0].real/max(W[s,0].real,1e-9);sww+=W[s,0].real;nn+=cnt[s];s0+=yy[s]-D[s,0].real*zo[s]
    for _k in range(3):
        template(W,D,zo,z,use,ns,K,max(s0/sww,1e-6),C0);s1=0.0
        for s in range(ns):
            prep(W[s],D[s],C0,K,G,H,S);c1,o=chi(G,H,S,yy[s],D[s,0].real,W[s,0].real,1/0.4**2,K,0.0);s1+=c1;zo[s]=o
    lo=1e9;hi=-1e9
    for s in range(ns):
        if er[s]<0.03: lo=min(lo,dl[s]);hi=max(hi,dl[s])
    # anything that does not fold cleanly at the listed period also gets a period measured season by season
    if always or s1>1.10*tot or hi-lo>0.08 or tot>0.5*s0:
        season_freq(t,y,w,seg,g0,n,ns,f0,0.006,sf,se);c=0
        for s in range(ns): c+=(se[s]>0)
        if c>=3:
            x=np.empty(ns);cc=np.zeros(4)
            for s in range(ns): x[s]=(tm[s]-tref)/1000
            ch=polyfit(x,sf,se,ns,1,cc);jit_=max(1.0,ch/max(1.0,c-2.0));sx=0.0;sxx=0.0;sw=0.0
            for s in range(ns):
                if se[s]>0: q=1/se[s]**2;sw+=q;sx+=q*x[s];sxx+=q*x[s]*x[s]
            vr=1/max(sxx-sx*sx/sw,1e-30);st[9]=-cc[1]*P0*0.36525;st[10]=sqrt(vr*jit_)*P0*0.36525;st[11]=c
            if abs(cc[1])>4*sqrt(vr*jit_):
                dg=2 if c>=5 else 1;polyfit(x,sf,se,ns,dg,cc);p2=np.empty(n);g2=g0.copy()
                for i in range(n):
                    u=(t[i]-tref)/1000;p2[i]=ph[i]+1000*((cc[0]-f0)*u+cc[1]*u*u/2+cc[2]*u*u*u/3)
                W2=W.copy();D2=D.copy();y2=yy.copy();c2=cnt.copy();tm2=tm.copy();dl2=np.zeros(ns);er2=np.zeros(ns);of2=np.zeros(ns);C2=np.zeros(K+1,np.complex128)
                t2,m2=core(t,p2,y,w,seg,g2,n,ns,K,W2,D2,y2,c2,tm2,dl2,er2,of2,C2,4)
                n2=0.0
                for s in range(ns): n2+=c2[s]
                if t2/max(n2,1.0)<0.97*tot/nn:
                    tot=t2;mode=10+m2;nn=n2;tf=tm2;C[:]=C2;er[:]=er2;tm[:]=tm2;cnt[:]=c2;sww=0.0
                    for s in range(ns):
                        u=(tm2[s]-tref)/1000;base[s]=-1000*((cc[0]-f0)*u+cc[1]*u*u/2+cc[2]*u*u*u/3);dl[s]=dl2[s]+base[s];sww+=W2[s,0].real
                    Wf=W2;Df=D2;yf=y2
    mx=-9.0;mn=9.0
    for i in range(200):
        v=0.0
        for k in range(1,K+1): v+=(C[k]*complex(cos(TW*k*i/200),sin(TW*k*i/200))).real
        mx=max(mx,v);mn=min(mn,v)
    st[0]=nn;st[1]=K;st[2]=sqrt(max(s0,0.0)/sww);st[3]=sqrt(max(tot,0.0)/sww);st[4]=sqrt(max(s1,0.0)/sww);st[5]=mode;st[6]=mx-mn;st[7]=tot/max(1.0,nn-2*K-2*ns);st[8]=t[n-1]-t[0]
    for s in range(ns): ot[s]=tm[s];od[s]=dl[s];oe[s]=er[s];on[s]=int(cnt[s])
    # any sign of a bend: compare the best steady orbit with smoothly changing ones, straight on the brightness data
    c=0;x=np.empty(ns);yv=np.empty(ns);ev=np.empty(ns)
    for s in range(ns):
        if er[s]>0 and er[s]<0.1: x[c]=tm[s]/365.25;yv[c]=dl[s];ev[c]=sqrt(er[s]**2+0.0007**2);c+=1
    if c>=5:
        span=x[c-1]-x[0];mid=0.5*(x[0]+x[c-1])
        if span>4:
            a1=np.zeros(2);a2=np.zeros(3);a3=np.zeros(4);xx=x[:c]-mid;c1=polyfit(xx,yv,ev,c,1,a1);c2_=polyfit(xx,yv,ev,c,2,a2);r2=max(1.0,c2_/max(1.0,c-3.0))
            if (c1-c2_)/r2>16 or always:
                hh=0.5*span;u=np.empty(ns);uo=np.empty(ns);vv=max(s0/sww,1e-6)
                for s in range(ns): u[s]=tf[s]/365.25-mid;uo[s]=tm0[s]/365.25-mid
                out=np.zeros(1);st[12]=steady(W,D,yy,ns,K,vv,uo,span,0.45,out);st[15]=out[0]
                stp=np.array([0.1/(K*span),0.1/(K*hh*hh),0.1/(K*hh**3)]);q=np.array([a2[1],a2[2],0.0]);zo=np.zeros(ns)
                for s in range(ns): zo[s]=Df[s,0].real/max(Wf[s,0].real,1e-9)
                z9=zo.copy();st[13]=ephem(Wf,Df,yf,ns,K,vv,u,base,q,2,stp,z9,25);st[16]=q[0];st[17]=q[1];st[22]=mid
                if c>=6 and polyfit(xx,yv,ev,c,3,a3)<1e299: 
                    q3=np.array([a3[1],a3[2],a3[3]]);z9[:]=zo;c3=ephem(Wf,Df,yf,ns,K,vv,u,base,q3,3,stp,z9,30);q4=np.array([q[0],q[1],0.0]);z9[:]=zo;c4=ephem(Wf,Df,yf,ns,K,vv,u,base,q4,3,stp,z9,30)
                    if c4<c3: c3=c4;q3=q4
                    st[14]=c3;st[18]=q3[0];st[19]=q3[1];st[20]=q3[2]
                st[21]=tot;st[23]=hh
    for i in range(n): osv[seg[i]]=sv[i]
    return ns
