"""Stellar velocity dispersion and narrow lines of the host from the public X-shooter UVB spectrum of 7 March 2022 (flare on).
Needs ppxf, ESO product ADP.2022-03-10T07:20:59.952 as spec/ADP.2022-03-10T07_20_59.952.fits and the pPXF template files in sps/."""
import numpy as np,os
from astropy.io import fits
import ppxf.ppxf_util as U
from ppxf.ppxf import ppxf
import warnings;warnings.filterwarnings('ignore')
S=os.environ.get('CZY_DATA','.')+'/'
d=fits.open(S+'spec/ADP.2022-03-10T07_20_59.952.fits')[1].data;w,f,e,q=(d[k][0].astype(float) for k in('WAVE','FLUX','ERR','QUAL'));w*=10
z0=.1075;c=299792.458
# air wavelengths for both (ESO products: barycentric, air)
def prep(lo,hi):
    k=(w>lo*(1+z0))&(w<hi*(1+z0));W=w[k]/(1+z0);F=f[k]*1e17;E=e[k]*1e17;g=(q[k]==0)&(E>0);F=np.interp(W,W[g],F[g]);E=np.interp(W,W[g],E[g]);n=3;m=len(W)//n*n  # bin by 3 (0.6 A)
    W,F,E=W[:m].reshape(-1,n).mean(1),F[:m].reshape(-1,n).mean(1),np.sqrt((E[:m].reshape(-1,n)**2).sum(1))/n
    G,ln,vs=U.log_rebin([W[0],W[-1]],F);V,_,_=U.log_rebin([W[0],W[-1]],E**2,velscale=vs);n=min(len(G),len(V));return G[:n],np.sqrt(V[:n]),ln[:n],vs
def temps(name,vs,lo,hi):
    a=np.load(S+f'sps/spectra_{name}_9.0.npz');L=a['lam'];k=(L>lo-150)&(L<hi+150);T=a['templates'][k][:,::2,2:].reshape(k.sum(),-1);L=L[k];FW=a['fwhm'][k]
    gal=L*(1+z0)/5453/(1+z0);dL=np.median(np.diff(L));
    if np.ptp(np.diff(L))>1e-6: LL=np.arange(L[0],L[-1],.15);T=np.array([np.interp(LL,L,t) for t in T.T]).T;FW=np.interp(LL,L,FW);L=LL;gal=L/5453;dL=.15
    s=np.sqrt(np.maximum(gal**2-FW**2,0))/2.355/dL;T=np.array([U.varsmooth(np.arange(len(L)),t,np.maximum(s,.01)) for t in T.T]).T if name=='xsl' else T
    X,lt,_=U.log_rebin([L[0],L[-1]],T,velscale=vs);X=X[:, np.median(X,0)>0];return X/np.median(X),lt,np.median(FW)/np.median(gal)
for name,lo,hi,deg in (('xsl',4150,5000,4),('xsl',3800,5000,6),('xsl',3800,5000,10),('emiles',3800,5000,6)):
    G,N,ln,vs=prep(lo,hi);med=np.median(G);G=G/med;N=N/med;T,lt,r=temps(name,vs,lo,hi);lam=np.exp(ln)
    good=np.ones(len(G),bool)
    for l,wd in ((3868.8,500),(3889,500),(3967.5,400),(3970.1,400),(4101.7,400),(4340.5,400),(4363,400),(4861.3,500),(4958.9,500),(4685.7,300)): good&=abs(c*(lam/l-1))>wd
    p=ppxf(T,G,N,vs,[0,120],goodpixels=np.flatnonzero(good),degree=deg,mdegree=0,lam=lam,lam_temp=np.exp(lt),moments=2,quiet=True,clean=True)
    sc=np.sqrt(p.chi2);P=ppxf(T,G,N*sc,vs,p.sol,goodpixels=p.goodpixels,degree=deg,lam=lam,lam_temp=np.exp(lt),moments=2,quiet=True)
    rng=np.random.default_rng(0);M=[]
    for i in range(12): M.append(ppxf(T,P.bestfit+rng.normal(0,N*sc),N*sc,vs,p.sol,goodpixels=p.goodpixels,degree=deg,lam=lam,lam_temp=np.exp(lt),moments=2,quiet=True).sol)
    M=np.array(M);star=(P.bestfit-P.apoly) if P.apoly is not None else P.bestfit
    print(name,lo,hi,'deg',deg,'V %.0f z=%.5f sigma %.0f +- %.0f (formal %.0f) chi2 %.2f template/galaxy fwhm %.2f stellar fraction at mid %.2f'%(P.sol[0],(1+z0)*np.exp(P.sol[0]/c)-1,P.sol[1],M[:,1].std(),P.error[1],p.chi2,r,np.median(star)/np.median(P.bestfit)),flush=True)
    if name=='xsl' and hi==5000 and lo==3800 and deg==6:      # emission left after the stars are taken off
        R=(G-P.bestfit)*med;sc2=P.sol[0]
        for nm,l in (('Hbeta',4861.3),('OIII4959',4958.9),('Hgamma',4340.5),('HeII4686',4685.7)):
            v=c*np.log(lam/l)-sc2;k=abs(v)<220;b=(abs(v)>260)&(abs(v)<800);dl=np.gradient(lam);F=((R-np.median(R[b]))*dl*(1+z0))[k].sum();E_=np.sqrt(((N*med*sc*dl*(1+z0))[k]**2).sum());print('   %s emission %.1f +- %.1f e-17'%(nm,F,E_))
