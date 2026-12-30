"""odds_pool.py : pools the runs of odds.py. The evidence of many runs is averaged, not the odds."""
import glob,numpy as np,collections; from scipy.special import logsumexp
F=collections.defaultdict(list); [F[tuple(f.replace('\\','/').split('/')[-1].split('_')[1:3])].append(f) for f in sorted(glob.glob('odds/Z_*.npz'))]; rng=np.random.default_rng(0)
for (R,lim),L in sorted(F.items()):
    Z=np.vstack([np.load(f)['Z'] for f in L]); N=np.load(L[0])['names']
    def odds(z): a=logsumexp(z,axis=0); p=np.exp(a-logsumexp(a)); g=lambda K:p[np.isin(N,K)].sum(); return 1-g(['TP','PTP','DTP']),1-g(['TP','PTP','DTP','STP','BTP']),p
    q=odds(Z); B=np.array([odds(Z[rng.integers(0,len(Z),len(Z))])[:2] for _ in range(1000)])
    print('star radius %s, limit %s, %d runs | not a planet on this star %.3f (95%% %.3f-%.3f; thirds %s) | no planet at all %.3f (95%% %.3f-%.3f) |'%(R,lim,len(Z),q[0],*np.percentile(B[:,0],[2.5,97.5]),' '.join('%.3f'%odds(z)[0] for z in np.array_split(Z,3)),q[1],*np.percentile(B[:,1],[2.5,97.5])),' '.join('%s %.3f'%(a,v) for v,a in sorted(zip(q[2],N),reverse=True) if v>2e-3))
