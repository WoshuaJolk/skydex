"""Speed swing of LP 797-73 on the 162.6-day orbit from its raw Gaia spectra. Templates: two bright dwarfs of the same colour. Controls: a third one, also made as noisy as our star, with and without a planted swing."""
import csv,sys,ht,numpy as np
from multiprocessing import Pool
from ht import *
from hk import load as hload
import masses
T_={'m1':('3187115498866675456',41.37),'m2':('6663600360560306560',6.14),'m3':('2879455480942629248',-3.61)};KNOT=20.;ST['lp']=('3604705445250272384',0,0)
for k in T_:ST[k]=(T_[k][0],0,0)
Ks=np.arange(-40,40.1,1.);DEP=[.8,1.,1.2]
def tmpl(k):
    W2.KN[k]=KNOT;t,v,ev,lam,F,E=hload(k);X,F,E=prep(lam,F,E);o=np.isfinite(v);F,E,v,ev=F[o],E[o],v[o],ev[o];Sx=setup(X,F,E,k,120.);lo,hi=X[0]-900/CK,X[-1]+900/CK;Sx.update(lo=lo,hi=hi);v0=np.average(v,weights=1/ev**2);sp=np.full(len(v),v0);C=conts(Sx,sp);m,c,_=cost(Sx,sp,out=True,cont=C);return lo,hi,Sx['dk'],c
def spectra(k):t,v,ev,lam,F,E=hload(k);X,F,E=prep(lam,F,E);return t,X,F,E
def shapes(t):      # speed over K for the inner and the outer orbit
    c,q=masses.bestq();p=masses.sol(q,.02)[1];return shape(q[1],np.r_[p[:5],p[9:13]],t),shape(q[0],p[:9],t)
def table2(k,T,X,F,E,g):
    Vg=np.arange(g-130,g+131,5.);ht.TP=T;ht.EDGE=max(abs(Vg-T_[k][1]))+20;return Vg,np.arange(g-60,g+60.1,1.),table(X,F,E,Vg,DEP)
def fitK(Vg,Gs,tab,h,idx=None):Q_=[grid(tb,h,Vg,Gs,Ks,idx) for tb in tab];a=int(np.argmin([x.min() for x in Q_]));Q=Q_[a];i=np.unravel_index(Q.argmin(),Q.shape);return Q.min(1),bestK(Q,Ks),Gs[i[1]],a
def one(a):
    k,K,s=a;t,X,F,E=CS;g=np.random.default_rng(s);i=g.permutation(len(F))[:len(hi)] if len(F)>=len(hi) else g.integers(0,len(F),len(hi));F,E=F[i],E[i]
    F=np.array([np.interp(X-K*hi[j]/CK,X,F[j]) for j in range(len(hi))]);ex=np.sqrt(np.maximum(SIG[:,None]**2-E**2,0));u=E<100;F=np.where(u,F+g.normal(0,1,F.shape)*ex,F);E=np.where(u,np.hypot(E,ex),E)
    Vg,Gs,tab=table2(k,TT[k],X,F,E,-4.);c,(k0,e0),m,_=fitK(Vg,Gs,tab,hi);return k0,m,np.interp(0,Ks,c)-c.min()
if __name__=='__main__':
    TT={k:tmpl(k) for k in('m1','m2')};t,X,F,E=spectra('lp');hi,ho=shapes(t);SIG=np.array([np.median(e[e<100]) for e in E]);print('visits',len(t),'S/N per pixel %.1f (%.1f to %.1f)'%(np.median(1/SIG),(1/SIG).min(),(1/SIG).max()),'inner speed factor %.2f to %.2f'%(hi.min(),hi.max()))
    CS=spectra('m3');r=np.random.default_rng(1);L=len(t)
    for k in TT:
        Vg,Gs,tab=table2(k,TT[k],X,F,E,22.);c,(K0,e0),m,a=fitK(Vg,Gs,tab,hi);D=np.array([fitK(Vg,Gs,tab,hi,np.delete(np.arange(L),j))[1][0] for j in range(L)]);at=lambda K:np.interp(K,Ks,c)-c.min();sh=[]
        for _ in range(200):x=fitK(Vg,Gs,tab,r.permutation(hi))[0];sh.append(np.interp(0,Ks,x)-x.min())
        print('template',k,'| K %.1f error fit %.1f leave-out %.1f | mean speed %.0f depth %.1f | no swing costs %.1f, +6.5 costs %.1f, -6.5 costs %.1f | +20: %.1f -20: %.1f | shuffled dates as good %d of 200'%(K0,e0,np.sqrt((L-1)/L*np.sum((D-D.mean())**2)),m,DEP[a],at(0),at(6.46),at(-6.46),at(20),at(-20),(np.array(sh)>=at(0)).sum()))
        with Pool(9) as pp:
            for K in(0.,6.46,20.):
                B=np.array(pp.map(one,[(k,K,s) for s in range(60)],chunksize=4));print('    control as noisy, planted %.1f: K %.1f, 68%% %.1f to %.1f, mean speed %.1f +- %.1f'%(K,np.median(B[:,0]),*np.percentile(B[:,0],[16,84]),B[:,1].mean(),B[:,1].std()),flush=True)
