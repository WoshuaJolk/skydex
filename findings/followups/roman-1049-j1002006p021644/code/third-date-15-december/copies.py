"""The slow 15 December tracks of other bodies, moved to random places of the field and joined to an earlier track: how often does one orbit fit?"""
from orbitfit import *; import sys, time
which, N, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); D = tracks(); rng = np.random.default_rng(seed)
E = {'A': ('MOV-1049-A',), 'B': ('J100200.6-1024', 'J100200.6-1112')}[which]; real = {'A': 'J100015.1+021539', 'B': 'J100300.0+020042'}[which]
L = [k for k in D if D[k]['t'][0] > 61389]; box = [min(D[k]['ra'].min() for k in L)-.02, max(D[k]['ra'].max() for k in L)+.02, min(D[k]['de'].min() for k in L)-.02, max(D[k]['de'].max() for k in L)+.02]
if seed == 1: print('box RA %.3f to %.3f Dec %.3f to %.3f' % tuple(box))
R = []; t0 = time.time()
for i in range(N):
    l = L[rng.integers(len(L))]; x = dict(D[l]); x['ra'] = x['ra']-x['ra'].mean()+rng.uniform(*box[:2]); x['de'] = x['de']-x['de'].mean()+rng.uniform(*box[2:])
    try: o = Orbit(*[D[k] for k in E], x).fit((9, 17, 40)); R.append((o.rms, o.chi2, o.dof, l))
    except Exception: R.append((np.inf, np.inf, 0, l))
r = np.array([z[0] for z in R]); print('%s seed %d: %d copies, smallest rms scatter %s arcsec, no fit %d, %.0f s' % (which, seed, N, np.sort(r)[:5].round(3).tolist(), np.isinf(r).sum(), time.time()-t0), flush=True)
