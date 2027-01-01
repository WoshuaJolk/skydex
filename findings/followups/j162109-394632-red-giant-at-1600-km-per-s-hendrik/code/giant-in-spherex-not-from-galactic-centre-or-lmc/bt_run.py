"""Where does the star's past path go? Fit to every galaxy, expected close passages, and the same for random sideways directions."""
import sys,numpy as np,pandas as pd,backtrace as b
w=b.World(); Ds=np.array([150,200,250,300,350,400,450,500,550,600,660,730,800,900.]); e=.02
pr=lambda D:np.exp(-.5*(np.log(D/420)/np.where(D<420,.2,.39))**2)   # distance from K of LMC variables: 68% 361-618, 95% 259-913
edge=np.r_[125,(Ds[1:]+Ds[:-1])/2,1000]; wD=pr(Ds)*np.diff(edge)/Ds; wD/=wD.sum(); sD=np.diff(edge)/12**.5
x=[];v=[]
for D in Ds:
    for q in ((0,0,0),(e,0,0),(0,e,0),(0,0,5.)): a,c=w.star(np.array([D+q[2]]),b.PM[0]+q[0],b.PM[1]+q[1]); x.append(a[0]); v.append(c[0])
S,V,Q,QV=w.run(np.array(x),np.array(v)); S=S.reshape(len(b.TG),len(Ds),4,3); V=V.reshape(S.shape); J=np.stack([(S[:,:,1]-S[:,:,0])/e,(S[:,:,2]-S[:,:,0])/e,(S[:,:,3]-S[:,:,0])/5.],-1); S0,V0=S[:,:,0],V[:,:,0]; I=np.eye(3)
# sideways motion that would mean no sideways speed in the Galaxy's frame
z=b.xv(245.29,39.7757,1.,0,0,0.)[1]; eE=b.xv(245.29,39.7757,1.,1,0,0.)[1]-z; eN=b.xv(245.29,39.7757,1.,0,1,0.)[1]-z; ref=lambda D:np.array([-(z@eE)/(eE@eE),-(z@eN)/(eN@eN)])/D
def rot(D,p): r=ref(D); d=b.PM-r; c,s=np.cos(p),np.sin(p); return r+np.array([c*d[0]-s*d[1],s*d[0]+c*d[1]])-b.PM
ANG=np.radians(np.r_[0,np.arange(20,350,10.)])
def score(X,U,SG,ti,B=50.):
    """X,U: galaxies (T,G,3) at times ti; SG: covariance (T,G,3,3)"""
    nG=X.shape[1]; chi=np.full((len(ANG),nG),1e9); P=np.zeros((len(ANG),nG)); info=np.zeros((nG,4)); dt=np.gradient(b.TG)[ti]*b.MYR
    for i,D in enumerate(Ds):
        j=J[ti,i]; T=np.einsum('tka,ab,tlb->tkl',j[:,:,:2],b.S2,j[:,:,:2])+np.einsum('tk,tl->tkl',j[:,:,2],j[:,:,2])*sD[i]**2; C=T[:,None]+SG+25*I; iC=np.linalg.inv(C); nrm=(2*np.pi)**-1.5/np.sqrt(np.linalg.det(C)); rel=V0[ti,i][:,None]-U; sp=np.linalg.norm(rel,axis=2)
        st=(sp*dt[:,None])[:,:,None]*rel/sp[:,:,None]; C2=C+np.einsum('tgk,tgl->tgkl',st,st); iC2=np.linalg.inv(C2)
        for k,p in enumerate(ANG):
            d=X-S0[ti,i][:,None]-(j[:,:,:2]@rot(D,p))[:,None]; q=np.einsum('tgk,tgkl,tgl->tg',d,iC,d,optimize=True); P[k]+=wD[i]*(np.exp(-.5*q)*nrm*sp*np.pi*B*B*dt[:,None]).sum(0)
            m=q if k else np.einsum('tgk,tgkl,tgl->tg',d,iC2,d,optimize=True); m=m-2*np.log(pr(D)); a=m.argmin(0); c=m[a,np.arange(nG)]; g=c<chi[k]
            if k==0: info[g]=np.c_[np.full(nG,D),b.TG[ti][a],sp[a,np.arange(nG)],c+2*np.log(pr(D))][g]
            chi[k]=np.where(g,c,chi[k])
    return chi,P,info
def show(n,chi,P,info,L=None,top=25,lim=1e9):
    o=np.argsort(-P[0])[:top]
    for g in o:
        if chi[0,g]<lim: print('%-20s %s chi2+distance %6.1f | star at %4.0f kpc, left %5.0f Myr ago at %5.0f km/s (motion chi2 %.1f) | chance within 50 kpc %.1e | random directions: mean %.1e, as good in %.0f%%'%(n[g][:20],'' if L is None else 'logL %.1f'%L[g],chi[0,g],*info[g],P[0,g],P[1:,g].mean(),100*np.mean(P[1:,g]>=P[0,g])))
part=sys.argv[1]
if part=='lg':
    ti=np.arange(0,701); g=np.arange(len(w.n)); X=Q[ti]; U=QV[ti]; t=b.TG[ti]*b.MYR; r=np.linalg.norm(w.X0-w.X0[0],axis=1); sg=np.zeros((len(ti),len(g),3,3))
    for k in g:
        n=(w.X0[k]-w.X0[0])/max(r[k],1); s=.04*r[k]; vt=(0 if k<4 and k!=3 else 40); sg[:,k]=s*s*np.outer(n,n)+((vt*t)**2)[:,None,None]*I
    print('Local Group, full gravity'); show(w.n,*score(X,U,sg,ti),top=99)
    for D in (200,300,400,500,600,660): 
        i=list(Ds).index(D); m=np.linalg.norm(Q-S0[:,i][:,None],axis=2); a=m.argmin(0); print('measured motion, D=%d:'%D,'; '.join('%s misses by %.0f kpc %.0f Myr ago'%(w.n[k],m[a[k],k],b.TG[a[k]]) for k in (0,2,3)))
else:
    lo=float(sys.argv[2]); c=w.cat; k=(c.L>lo).values if part=='far' else ((c.dist<11)&~(c.L>10)).values; hi=c[k].reset_index(drop=True); ti=np.where((b.TG%(100 if part=='far' and len(hi)>800 else 20)==0)&(b.TG>=100))[0]; t=b.TG[ti]; a=b.A(t); g=b.GROW(t); X=np.stack([b.A(s)*(w.cx[k]+w.cv[k]/(b.H0*b.F0)*(b.GROW(s)-1)) for s in t]); U=np.gradient(X,-t*b.MYR,axis=0); n=w.cx[k]/np.linalg.norm(w.cx[k],axis=1)[:,None]; nn=np.einsum('gk,gl->gkl',n,n); s=(hi.err.values*1e3)[None]*(a*(1+(1-g)/b.F0))[:,None]; vt=150*(a*(1-g)/(b.H0*b.F0)); sg=(s**2)[:,:,None,None]*nn+(vt**2)[:,None,None,None]*(I-nn)
    chi,P,info=score(X,U,sg,ti); print(part,len(hi),'galaxies, log L >',lo); show(list(hi.name.fillna('PGC')),chi,P,info,hi.L.values,top=22)
    for B,l in ((6,'chi2+distance<6'),(2.5,'chi2+distance<2.5')): N=(chi<B).sum(1); print(l,': real direction',N[0],'galaxies; random directions median',np.median(N[1:]),'range',N[1:].min(),N[1:].max())
    T=P.sum(1); print('expected passages within 50 kpc of any: real %.3f; random median %.3f range %.3f-%.3f; random directions with more: %.0f%%'%(T[0],np.median(T[1:]),T[1:].min(),T[1:].max(),100*np.mean(T[1:]>=T[0])))
