"""Rebuilds every period-test number on the page, and chart.csv, from stars.csv and recovered_injections.csv.
Needs numpy and scipy. Run from anywhere: python3 reproduce.py"""
import csv, os
import numpy as np
from scipy.stats import beta, binom, fisher_exact
here = os.path.dirname(os.path.abspath(__file__))
read = lambda n: list(csv.DictReader(open(os.path.join(here, n))))
S, I = read('stars.csv'), read('recovered_injections.csv')
EDGES = np.array([1.1, 2, 3, 4.38, 6, 8, 10])          # fitted period, years
ALPHAS = np.arange(-5, 6.01, .05)
out, model = {}, {}
for s in 'AB':
    P = np.array([float(x['period_yr']) for x in S if x['sample'] == s])
    q = [x for x in I if x['sample'] == s]
    pt, pf, e = (np.array([float(x[k]) for x in q]) for k in ('true_period_yr', 'fitted_period_yr', 'true_ecc'))
    we = beta.pdf(np.clip(e, .01, .94), .54 * 4.8, .46 * 4.8)   # published eccentricity model
    w = lambda a: we * pt ** (a + 1)                            # injections were log-uniform in period
    def frac(a):
        h = np.histogram(pf, EDGES, weights=w(a))[0]
        return h / h.sum()
    n = np.histogram(P, EDGES)[0]; N = n.sum()
    L = np.array([np.sum(n * np.log(np.maximum(frac(a), 1e-4))) for a in ALPHAS])
    ok = ALPHAS[L > L.max() - 1.92]
    f, k = frac(-.75)[3:].sum(), n[3:].sum()
    print(f'{s}: {N} stars, {k} beyond 4.38 yr, {f*N:.1f} expected, p = {binom.sf(k-1, N, f):.2g}; '
          f'alpha = {ALPHAS[L.argmax()]:.2f} ({ok.min():.2f} to {ok.max():.2f}); {len(q)} recovered injections')
    out[s] = (k, N - k); model[s] = lambda x, pf=pf, ww=w(-.75): 100 * ww[pf <= x].sum() / ww.sum(); out[s + 'P'] = P
print('A against B, Fisher p =', round(fisher_exact([out['A'], out['B']])[1], 3))
with open(os.path.join(here, 'chart.csv'), 'w') as fh:
    c = csv.writer(fh); c.writerow(['period_yr', 'first', 'fresh', 'expected'])
    for x in np.round(np.arange(1.5, 10.01, .5), 2):
        c.writerow([x] + [round(100 * np.mean(out[s + 'P'] <= x), 1) for s in 'AB'] + [round(model['B'](x), 1)])
