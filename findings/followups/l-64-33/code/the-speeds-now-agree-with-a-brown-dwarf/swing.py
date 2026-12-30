"""Size K of the speed swing from all spectra of a star at once. Orbit shape (period, eccentricity, time, angle) from the raw Gaia passes alone; K is the only free number.
For each K the visits are moved to rest, summed to one template, and each visit is compared with the template of the others."""
import sys,numpy as np,jf
from multiprocessing import Pool
from scipy.optimize import least_squares
from jf import solve,kepler
from spec import load,prep,tmpl,move,CK
import both
def skyfit(n):
    d=jf.load(n);M1=jf.S[n][1];d['jv']=.5;c,q=jf.fit(d,M1,both.starts(n),nf=40);both.tune(d,q,M1,1.);d2=dict(d);d2['jv']=1e4;c,q=jf.fit(d2,M1,[q]);s=solve(q,d2,M1);return d,q,s[4]        # speeds switched off; the direction of motion (sign) comes from the first fit
def shape(q,t):    # speed / K at BTJD-like time of the speed table
    y=2010+t/365.25-2017.5;P=np.exp(q[0]);e=q[1];E=kepler(2*np.pi*((y-q[2])/P%1),e);nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return np.cos(nu+q[3])+e*np.cos(q[3])
def chis(x,F,E,h,K,off):
    s=K*h+off;z=(x-x.mean())/(x[-1]-x[0])*2;o=np.zeros(len(F))
    for i in range(len(F)):
        T=tmpl(x,F,E,s,i);m=move(x,T,s[i]);A=np.array([m,m*z,m*z*z]).T/E[i][:,None];y=F[i]/E[i];p=np.linalg.lstsq(A,y,rcond=None)[0];r=y-A@p;o[i]=r@r
    return o
def best(Ks,C,idx=None):
    c=C.sum(1) if idx is None else C[:,idx].sum(1);j=int(np.clip(c.argmin(),2,len(Ks)-3));p=np.polyfit(Ks[j-2:j+3]-Ks[j],c[j-2:j+3],2);return Ks[j]-p[1]/2/p[0],1/np.sqrt(abs(p[0]))
def plant(a):
    x,T,E,h,K,Ks,seed,jit=a;r=np.random.default_rng(seed);F=np.array([move(x,T,K*h[i]+r.normal(0,jit))+r.normal(0,1,len(x))*np.minimum(E[i],5) for i in range(len(E))]);C=np.array([chis(x,F,E,h,k,0.) for k in Ks]);return best(Ks,C)[0]
if __name__=='__main__':
    CF={'tyc':(np.arange(-4,14.1,1.),(3.22,5.43)),'leo':(np.arange(30,72.1,3.),(44.,50.))}
    for n in sys.argv[1:] or('tyc','leo'):
        Ks,PL=CF[n];d,q,Ksky=skyfit(n);t,v,ev,lam,F,E=load(n);x,F,E=prep(lam,F,E);h=shape(q,t);M1=jf.S[n][1]
        # leave out visits far off the orbit in Gaia's own table
        ok=np.isfinite(v)&np.isfinite(ev);w=1/ev[ok]**2;A=np.c_[np.ones(ok.sum()),h[ok]];g=np.ones(ok.sum(),bool)
        for _ in range(4):c=np.linalg.lstsq(A[g]*np.sqrt(w[g])[:,None],v[ok][g]*np.sqrt(w[g]),rcond=None)[0];z=(v[ok]-A@c)/ev[ok];g=abs(z)<4
        cov=np.linalg.inv((A[g]*w[g][:,None]).T@A[g]);keep=np.where(ok)[0][g]
        print('=====',n,'visits kept %d of %d'%(len(keep),len(t)),'| K if the companion is dark (sky orbit, star %.2f) %.2f | K from the Gaia speed table %.2f +- %.2f (chi2 %.1f for %d)'%(M1,Ksky,c[1],cov[1,1]**.5,np.sum(z[g]**2),g.sum()-2),flush=True)
        F,E,h=F[keep],E[keep],h[keep]
        with Pool(8) as p:
            C=np.array(p.starmap(chis,[(x,F,E,h,K,0.) for K in Ks]));K0,e0=best(Ks,C);r=np.random.default_rng(1);B=np.array([best(Ks,C,r.integers(0,len(h),len(h)))[0] for _ in range(2000)]);nn=np.sum(E<100)
            print('  K from all spectra together %.2f +- %.2f (redrawn visits %.2f), chi2 per pixel %.2f; chi2 against K:'%(K0,e0,B.std(),C.min(0).sum()/nn),' '.join('%.0f:%.1f'%(k,c_-C.sum(1).min()) for k,c_ in zip(Ks,C.sum(1))))
            print('  dark-companion K costs %.1f'%(np.interp(Ksky,Ks,C.sum(1))-np.interp(K0,Ks,C.sum(1))),'| even and odd visits: %.2f, %.2f; first and second half: %.2f, %.2f'%tuple(best(Ks,C,i)[0] for i in(np.arange(0,len(h),2),np.arange(1,len(h),2),np.arange(len(h)//2),np.arange(len(h)//2,len(h)))))
            T=tmpl(x,F,E,K0*h);hs=np.random.default_rng(5)
            wr=np.array([best(np.arange(-15,15.1,3.) if n=='tyc' else np.arange(-60,60.1,8.),np.array(p.starmap(chis,[(x,F,E,hh,K,0.) for K in(np.arange(-15,15.1,3.) if n=='tyc' else np.arange(-60,60.1,8.))])))[0] for hh in[hs.permutation(h) for _ in range(16)]]);print('  shuffled dates: K mean %.1f scatter %.1f'%(wr.mean(),wr.std()))
            for K in PL:
                X=np.array(p.map(plant,[(x,T,E,h,K,Ks,s,0.) for s in range(48)]));print('  planted K %.2f: found %.2f scatter %.2f'%(K,X.mean(),X.std()),flush=True)
