"""Error chain for the Gaia+TESS fit (no survey data)."""
from fit import *;import emcee,multiprocessing as mp
q0=(np.loadtxt('best.txt')-X0)/SC;f=lambda q:res(X0+q*SC,.08)
def lp(q):
    r=f(q);return -np.inf if abs(r).max()>=999 else -.5*(r@r)
if __name__=='__main__':
    t0=time.time();r=least_squares(f,q0,x_scale='jac',diff_step=1e-6,max_nfev=40);print('chi2 at h=.08',2*r.cost)
    from scipy.optimize._numdiff import approx_derivative
    J=approx_derivative(f,r.x,abs_step=1e-5);C=np.linalg.inv(J.T@J);g=np.random.default_rng(1);X=g.multivariate_normal(r.x,C*.6,64)
    with mp.Pool(10) as po:
        s=emcee.EnsembleSampler(64,16,lp,pool=po,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.StretchMove(),.3)]);n=0
        while time.time()-t0<75:s.run_mcmc(None if n else X,50,skip_initial_state_check=True);n+=50
    c=s.get_chain()[n//3:];z=(X0+c*SC).reshape(-1,16);np.savetxt('chain.txt',z[g.choice(len(z),400,False)],fmt='%.9g')
    print('steps',n,'acc',s.acceptance_fraction.mean().round(2),'tau',emcee.autocorr.integrated_time(c,tol=0,quiet=True).max().round(),'chi2 mean/min',-2*s.get_log_prob()[n//3:].mean(),-2*s.get_log_prob().max())
    c=X0+c.reshape(-1,16)*SC
    for k,nm in enumerate(NAMES):print(nm,'%.4f +- %.4f   curvature error %.4f'%(c[:,k].mean(),c[:,k].std(),np.sqrt(C[k,k])*SC[k]))
