"""The fit of fit_orbit.py with one light share for B but a separate image width (30 to 90 mas) for each of Gaia's two telescopes; everything else is the same. Prints middle values and 95% ranges.
Usage: python two_telescopes.py CASE   (numpy, scipy, emcee; about 3 minutes; needs fit_orbit.py beside it)   CASE: single (A of 1.8 to 2.4), free (weight of A free), single_nohip, free_nohip (without Hipparcos), single_nohst (without Hubble)"""
import sys,os; case=sys.argv[1] if len(sys.argv)>1 else 'single'; sys.argv=sys.argv[:1]
import numpy as np, emcee, json, fit_orbit as F
from scipy.optimize import differential_evolution
# telescope of each of the 76 visits in gaia_positions.csv, 0 = preceding, 1 = following (bits 15-16 of transit_id in the Gaia DR4 epoch astrometry)
fov=np.array([k=='1' for k in '0101011010101010101010010101010101010100010101010001010101001001100100110101'])
src=open(os.path.dirname(os.path.abspath(__file__))+'/fit_orbit.py').read()   # reuse its solve() with the image width taken per telescope
def_solve=src[src.index('def solve'):src.index('LO=np.array')]
def_solve=def_solve.replace('lP,e,ph,ci,w,O,MA,lB,f,jp,jg,jt=np.atleast_2d(x).T','x=np.atleast_2d(x); b2=x[:,12:14]; lP,e,ph,ci,w,O,MA,lB,f,jp,jg,jt=x[:,:12].T').replace('(4*BEAM**2)','(4*np.where(fov[None],b2[:,1:2],b2[:,0:1])**2)')
assert 'fov[None]' in def_solve; ns=dict(F.__dict__); ns['fov']=fov; exec(def_solve,ns); solve=ns['solve']
nohip='nohip' in case; hub='nohst' not in case; ma=(.8,4.5) if 'free' in case else (1.8,2.4)
if nohip: ns['HPs']=1e5; ns['HMs']=(1e5,1e5)
LO=np.r_[F.LO,30,30]; HI=np.r_[F.HI,90,90]
def lnp(x):
    x=np.atleast_2d(x).copy(); lo,hi=LO.copy(),HI.copy(); lo[6],hi[6]=ma; ok=((x>=lo)&(x<=hi)).all(1); 
    o=np.full(len(x),-np.inf)
    if ok.any(): v=solve(x[ok],hub)[0]; o[ok]=np.where(np.isfinite(v),v,-np.inf)
    return o
b=[(np.log(12),np.log(21)),(0,.95),(-.5,.5),(-1,1),(0,2*np.pi),(0,2*np.pi),ma,(np.log(.2),np.log(8)),(0,.15),(-1,.7),(-.5,1),(-1.5,.7),(30,90),(30,90)]
f=lambda z:np.where(np.isfinite(l:=lnp(z.T)),-l,1e6); o=min((differential_evolution(f,b,popsize=8,maxiter=1500,tol=1e-7,mutation=(.4,.9),recombination=.8,seed=q,vectorized=True,updating='deferred',polish=False) for q in range(3)),key=lambda r:r.fun); x=o.x
print(case,'best lnL %.2f P %.2f e %.2f A %.2f B %.2f light %.4f scatter %.3f mas widths %.0f %.0f'%(-o.fun,np.exp(x[0]),x[1],x[6],np.exp(x[7]),x[8],10**x[9],x[12],x[13]),flush=True)
r=np.random.default_rng(1); nw=72; p=x+r.normal(size=(nw,14))*[.003,.01,.003,.005,.02,.02,.05,.02,.002,.03,.03,.05,2,2]; p[:,8]=abs(p[:,8])+1e-4; p[:,6]=np.clip(p[:,6],ma[0]+.01,ma[1]-.01); p[:,9:12]=np.clip(p[:,9:12],F.LO[9:]+.01,F.HI[9:]-.01); p[:,12:]=np.clip(p[:,12:],31,89); np.random.seed(1)
s=emcee.EnsembleSampler(nw,14,lnp,vectorize=True,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.2)]); s.run_mcmc(p,9000); X=s.get_chain(discard=3000,thin=20,flat=True); X=X[r.choice(len(X),6000,replace=False)]
q=lambda v:'%.4g (%.4g-%.4g)'%tuple(np.percentile(v,[50,2.5,97.5])); MB=np.exp(X[:,7]); fl=X[:,8]; one=F.light(MB); two=2*F.light(MB/2)
print('  P',q(np.exp(X[:,0])),'e',q(X[:,1]),'A',q(X[:,6]),'B',q(MB),'light',q(fl),'95%% %.4f'%np.percentile(fl,95),'scatter mas',q(10**X[:,9]),'widths',q(X[:,12]),q(X[:,13]))
print('  bright enough for one star %.3f, for two equal %.3f'%((fl>=.95*one/(1+one)).mean(),(fl>=.95*two/(1+two)).mean()),'steps/tau %.0f'%(9000/s.get_autocorr_time(quiet=True).max()),flush=True)
