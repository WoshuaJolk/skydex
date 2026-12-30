"""Speed swing of the five stars from all raw Gaia spectra, with fixed templates from two bright constant metal-poor stars. Free: mean speed, swing K (either sign), line depth, smooth level of each visit.
Then the two SDSS speeds of 3200647944384063616, and the bright control star made as noisy as each faint one."""
import sys,ht,numpy as np
from multiprocessing import Pool
from ht import *
from hk import load as hload
from small import fit
T_={'t1':('5871764831114179968',17.2),'t2':('748099813094288896',28.6)};KNOT=20.
for k in T_:ST[k]=(T_[k][0],0,0)
SD=[(54741.0,-19.93,.54),(54802.0,-19.60,.65)];btjd=lambda m:m+.35+2400000.5-2457000
MEAN={'c':47.7,'h1':267.7,'h2':17.5,'h3':70.9,'h4':-156.5};Ks=np.arange(-60,60.1,2.);DEP=[.4,.6,.8,1.,1.2,1.5]
def tmpl(k):
    W2.KN[k]=KNOT;t,v,ev,lam,F,E=hload(k);X,F,E=prep(lam,F,E);o=np.isfinite(v);F,E,v,ev=F[o],E[o],v[o],ev[o];Sx=setup(X,F,E,k,120.);lo,hi=X[0]-900/CK,X[-1]+900/CK;Sx.update(lo=lo,hi=hi);v0=np.average(v,weights=1/ev**2);sp=np.full(len(v),v0);C=conts(Sx,sp);m,c,_=cost(Sx,sp,out=True,cont=C);return lo,hi,Sx['dk'],c
def orb(n):d,ja,q,nd=best(n);_,p,_=lin(q,d,ja);m,a0,inc,plx=mass(q,d,ja,.05,ST[n][1]);return d,ja,q,p,Kof(m,n,q,inc)
def spectra(n):t,v,ev,lam,F,E=hload(n);X,F,E=prep(lam,F,E);return t,X,F,E
def axes(n):g=MEAN[n];return np.arange(g-190,g+191,5.),np.arange(g-70,g+70.1,2.)
def run(n,T,k,X,F,E,h,dep=DEP):
    Vg,Gs=axes(n);ht.TP=T;ht.EDGE=max(abs(Vg-T_[k][1]))+20;tab=table(X,F,E,Vg,dep);Q_=[grid(tb,h,Vg,Gs,Ks) for tb in tab];a=int(np.argmin([x.min() for x in Q_]));return Vg,Gs,tab[a],Q_[a],dep[a],tab
def star(a):
    n,k=a;T=tmpl(k);d,ja,q,p,Kd=orb(n);t,X,F,E=spectra(n);h=shape(q,p,t);Vg,Gs,tb,Q,dp,tab=run(n,T,k,X,F,E,h);c=Q.min(1);K0,e0=bestK(Q,Ks);L=len(h);r=np.random.default_rng(1);i=np.unravel_index(Q.argmin(),Q.shape)
    D=np.array([bestK(grid(tb,h,Vg,Gs,Ks,np.delete(np.arange(L),j)),Ks)[0] for j in range(L)]);lo=np.sqrt((L-1)/L*np.sum((D-D.mean())**2));gain=np.interp(0,Ks,c)-c.min();sh=[]
    for _ in range(300):x=grid(tb,r.permutation(h),Vg,Gs,Ks).min(1);sh.append((bestK(x[:,None],Ks)[0],np.interp(0,Ks,x)-x.min()))
    sh=np.array(sh);at=lambda K:np.interp(K,Ks,c)-c.min();g=lambda K:Gs[Q[abs(Ks-K).argmin()].argmin()];half=[bestK(grid(tb,h,Vg,Gs,Ks,x),Ks)[0] for x in(np.arange(0,L,2),np.arange(1,L,2))]
    o='%s template %s visits %d S/N %.1f depth %.1f | K %.1f, error fit %.1f leave-out %.1f | mean speed %.0f (at dark +: %.0f, dark -: %.0f) | costs: no swing %.1f, dark + (%.1f) %.1f, dark - %.1f | shuffled dates as good: %d of 300 | even, odd visits %.0f %.0f'%(n,k,L,np.median(1/E),dp,K0,e0,lo,Gs[i[1]],g(Kd),g(-Kd),gain,Kd,at(Kd),at(-Kd),(sh[:,1]>=gain).sum(),*half)
    if n=='h2':
        hs=np.array([shape(q,p,np.array([btjd(x[0])]))[0] for x in SD]);hm=hs.mean();v=np.mean([x[1] for x in SD]);o+='\n    speed factor on the SDSS dates %.2f %.2f, mean over the Gaia visits %.2f'%(*hs,h.mean())
        for z in(1.,3.):
            Gw=np.arange(-52,88,2.);Qw=grid(tb,h,Vg,Gw,Ks);S_=((v-Gw[None,:]-Ks[:,None]*hm)/np.hypot(z,.03*abs(Ks[:,None])))**2;Z=Qw+S_;c2=Z.min(1);K2,e2=bestK(Z,Ks);j=np.unravel_index(Z.argmin(),Z.shape);w=lambda K:np.interp(K,Ks,c2)-Q.min();o+='\n    with SDSS (offset between surveys %.0f km/s): K %.1f +- %.1f, mean speed %.0f | cost over the spectra alone: best %.1f, no swing %.1f, dark + %.1f, dark - %.1f'%(z,K2,e2,Gw[j[1]],c2.min()-Q.min(),w(0),w(Kd),w(-Kd))
    return o
def noisy(a):
    k,sn,L,s=a;T=TT[k];_,_,_,_,_=CB;d,ja,q,p,Kd=CB;t,X,F,E=CS;h=shape(q,p,t)
    if s:g=np.random.default_rng(s);sig=1/(sn*np.sqrt(L/24));ex=np.sqrt(np.maximum(sig**2-E**2,0));u=E<100;F=np.where(u,F+g.normal(0,1,F.shape)*ex,F);E=np.where(u,np.hypot(E,ex),E)
    Vg,Gs,tb,Q,dp,_=run('c',T,k,X,F,E,h,[.8,1.,1.2]);c=Q.min(1);i=np.unravel_index(Q.argmin(),Q.shape);return bestK(Q,Ks)[0],Gs[i[1]],np.interp(0,Ks,c)-c.min(),np.interp(-Kd,Ks,c)-np.interp(Kd,Ks,c)
if __name__=='__main__':
    if sys.argv[1]=='stars':
        with Pool(9) as p:
            for o in p.imap(star,[(n,k) for n in('c','h2','h3','h1','h4') for k in T_],chunksize=1):print(o,flush=True)
    else:
        TT={k:tmpl(k) for k in T_};CB=orb('c');CS=spectra('c')
        with Pool(9) as p:
            for k in T_:
                print('control, template',k,'full quality: K %.1f mean %.0f no swing costs %.0f wrong sign costs %.0f more'%noisy((k,0,0,0)),flush=True)
                for lab,sn,L in(('h2',.5,43),):
                    B=np.array(p.map(noisy,[(k,sn,L,s) for s in range(1,91)],chunksize=5));print('   as noisy as %s, 90 tries: K median %.1f, 68%% %.0f to %.0f | mean speed 68%% %.0f to %.0f, furthest %.0f km/s off | right sign preferred %d, by 7.5 or more %d | wrong sign preferred by 7.5 or more %d | no swing costs median %.1f'%(lab,np.median(B[:,0]),*np.percentile(B[:,0],[16,84]),*np.percentile(B[:,1],[16,84]),abs(B[:,1]-48).max(),(B[:,3]>0).sum(),(B[:,3]>7.5).sum(),(B[:,3]<-7.5).sum(),np.median(B[:,2])),flush=True)
