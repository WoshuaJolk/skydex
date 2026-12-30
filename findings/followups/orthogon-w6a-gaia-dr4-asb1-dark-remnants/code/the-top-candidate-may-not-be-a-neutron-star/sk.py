"""Speed swing K straight from the raw Gaia spectra (one spline rest spectrum on untouched pixels). Orbit shape from the raw passes and speeds."""
import sys,numpy as np
from swing2 import setup,cost,conts,par,scan,job,Pool
from swing import shape
from spec import load as sload,prep as sprep
import lit
def go(n):
    d,c0,x=lit.prep(n);Kd=lit.res(x,d,'dark',lit.MH[n],full=True)[4];cw,y=lit.alts(d,x,'wdms',lit.MH[n],.8);Kw=lit.res(y,d,'wdms',lit.MH[n],.8,full=True)[4]
    t,v,ev,lam,F,E=sload(n);X,F,E=sprep(lam,F,E);h=shape(x,t);A=np.c_[np.ones(len(h)),h]/ev[:,None];C_=np.linalg.inv(A.T@A);p=C_@A.T@(v/ev);r=(v-p[0]-p[1]*h)/np.hypot(ev,1.);k=abs(r)<4;print('=====',n,'spectra',len(t),'dropped',int((~k).sum()),'| K if dark %.2f, if star + .8 white dwarf %.2f | speed table alone %.2f +- %.2f'%(Kd,Kw,p[1],C_[1,1]**.5),flush=True)
    F,E,h,t=F[k],E[k],h[k],t[k];S=setup(X,F,E,n,120.);K0=p[1];Ks=np.arange(np.round(K0)-8,np.round(K0)+8.1,2.)
    for _ in range(2):C=conts(S,K0*h);c=scan(S,h,Ks,None,C);K0,e0=par(Ks,c)
    m,co,_=cost(S,K0*h,out=True,cont=C);npx=np.sum(E<100)-len(co);g=np.random.default_rng(1);L=len(h)
    J=[('idx',S,h,Ks,C,g.integers(0,L,L)) for _ in range(100)]+[('idx',S,h,Ks,C,np.delete(np.arange(L),i)) for i in range(L)]+[('pl',S,h,Ks,C,(K,s,co,np.sqrt(m/npx),0.)) for K in(Kd,Kw) for s in range(30)]
    with Pool(8) as pp:Z=np.array(pp.map(job,J,chunksize=3))
    D=Z[100:100+L];a,b=Z[-60:-30],Z[-30:];print('  spectra K %.2f, error %.2f (fit) %.2f (redrawn visits) %.2f (leave-out) | dark costs %.1f, star+white dwarf costs %.1f | chi2/pixel %.2f\n  drop one visit %.2f..%.2f | planted %.2f found %.2f+-%.2f; planted %.2f found %.2f+-%.2f'%(K0,e0,Z[:100].std(),np.sqrt((L-1)/L*np.sum((D-D.mean())**2)),((Kd-K0)/e0)**2,((Kw-K0)/e0)**2,m/npx,D.min(),D.max(),Kd,a.mean(),a.std(),Kw,b.mean(),b.std()),flush=True)
if __name__=='__main__':go(sys.argv[1])
