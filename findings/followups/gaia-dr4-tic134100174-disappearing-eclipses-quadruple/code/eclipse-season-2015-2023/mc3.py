"""Errors of the three-body fit. usage: mc3.py blind|full nsteps"""
import sys,time;import fit3;from fit3 import *;import emcee,multiprocessing as mp
def lp(q):
    r=res(q,mode=='full')
    if abs(r).max()>=1e3:return -np.inf
    z=r**2;n=len(q)+13
    return -.5*(z[:n].sum()+(9*2*(np.sqrt(1+z[n:]/9)-1)).sum())
if __name__=='__main__':
    q0=np.load(f'best_{mode}_1.npy');r=least_squares(lambda q:res(q),q0,x_scale='jac',max_nfev=15,loss='soft_l1' if mode=='full' else 'linear',f_scale=3)
    C=np.linalg.inv(r.jac.T@r.jac);g=np.random.default_rng(1);t0=time.time();N=int(sys.argv[2])
    X=g.multivariate_normal(r.x,C*.5,72)
    with mp.Pool(5) as po:
        s=emcee.EnsembleSampler(72,19,lp,pool=po,moves=[(emcee.moves.DEMove(),.6),(emcee.moves.StretchMove(),.4)]);s.run_mcmc(X,N,skip_initial_state_check=True)
    c=s.get_chain()[N//3::5];np.save(f'chain_{mode}.npy',c);print(mode,'s',round(time.time()-t0),'acc',s.acceptance_fraction.mean().round(2),'tau max',emcee.autocorr.integrated_time(s.get_chain()[N//3:],tol=0,quiet=True).max().round(),'lp start/mean/max',lp(r.x).round(1),s.get_log_prob()[N//3:].mean().round(1),s.get_log_prob().max().round(1))
