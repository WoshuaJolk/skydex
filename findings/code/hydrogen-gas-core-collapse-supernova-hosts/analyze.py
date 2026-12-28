"""Do gas-rich galaxies host more supernovae than their stellar mass and star formation predict? Needs numpy and galaxies.csv from build_galaxies.py."""
import csv, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(os.path.join(D, 'galaxies.csv'))))
G = {k: np.array([float(r[k]) if r[k] else np.nan for r in R]) for k in R[0]}
for k in ('n_cc', 'n_cc_outer', 'n_ia'): G[k] = np.zeros(len(R))
row = {r['agc']: i for i, r in enumerate(R)}
for r in csv.DictReader(open(os.path.join(D, 'supernovae.csv'), encoding='utf-8')):
    i = row[r['host_agc']]; ia = r['type'].startswith('SN Ia'); G['n_ia' if ia else 'n_cc'][i] += 1; G['n_cc_outer'][i] += (not ia) and float(r['offset_kpc']) >= 4
rng = np.random.default_rng(1)
def fit(X, y, off=None):                    # Poisson regression
    b = np.zeros(X.shape[1]); b[0] = np.log(y.mean())
    for _ in range(60):
        mu = np.exp(np.clip(X@b, -30, 5)); d = np.linalg.solve((X*mu[:, None]).T@X+1e-8*np.eye(len(b)), X.T@(y-mu)); b += np.clip(d, -2, 2)
        if abs(d).max() < 1e-7: break
    return b, np.linalg.inv((X*mu[:, None]).T@X).diagonal()**.5, mu
def design(m, model):
    z = lambda k: G[k][m]-G[k][m].mean(); d = np.log10(G['dist'][m]/100); M = z('logmstar'); X = [np.ones(m.sum()), d, d**2, M, M**2, z('ba')]
    for k in (['logsfr_ir'] if model == 'IR' else ['logsfr_ir', 'logsfr_uv']): X += [z(k), z(k)**2, z(k)*M]
    if model != 'IR': X += [z('gi')]
    return np.array(X).T
ALL = np.ones(len(R), bool)
def run(label, kind, model, sel=ALL, gas='logmhi'):
    m = sel & np.isfinite(G[gas]) & (np.isfinite(G['logsfr_uv']) | (model == 'IR')); y = G[kind][m]; X = design(m, model); g = G[gas][m]-G[gas][m].mean()
    b, e, _ = fit(np.c_[X, g], y); f = np.exp(b[-1]); lo, hi = np.exp(b[-1]-1.96*e[-1]), np.exp(b[-1]+1.96*e[-1])
    print(f'{label:50s} {int(y.sum()):4d} SNe  rate x {f:.1f} ({lo:.1f}-{hi:.1f}) per tenfold gas, {b[-1]/e[-1]:+.1f} sigma'); return m, X, g, y, b[-1], e[-1]
print('Change of the supernova rate for ten times more hydrogen at fixed stellar mass, star formation, distance and inclination\n')
for model in ('IR', 'IR+UV+colour'):
    a = run(f'core collapse, {model}', 'n_cc', model); c = run(f'type Ia, {model}', 'n_ia', model); print(f'    difference: {(a[4]-c[4])/np.hypot(a[5], c[5]):+.1f} sigma')
F = 'IR+UV+colour'; run('core collapse, IR, only galaxies with UV data', 'n_cc', 'IR', np.isfinite(G['logsfr_uv']))
if np.isfinite(G['logmhi_fast']).any(): run('core collapse, gas from FAST', 'n_cc', F, gas='logmhi_fast'); run('  same galaxies, gas from Arecibo', 'n_cc', F, np.isfinite(G['logmhi_fast']))

G['n_in'] = G['n_cc']-G['n_cc_outer']; run('core collapse beyond 4 kpc', 'n_cc_outer', F); run('core collapse within 4 kpc', 'n_in', F)
for model, kind in (('IR', 'n_cc'), (F, 'n_cc'), (F, 'n_ia')):
    m = np.isfinite(G['logsfr_uv']) | (model == 'IR'); X = design(m, model); y = G[kind][m]; g = G['logmhi'][m]
    r = g-X@np.linalg.lstsq(X, g, rcond=None)[0]; mu = fit(X, y)[2]; q = np.searchsorted(np.quantile(r, [.2, .4, .6, .8]), r)
    print(f'\n{kind}, {model}: observed/expected by gas excess, poorest to richest fifth\n  ', '  '.join(f'{y[q==i].sum():.0f}/{mu[q==i].sum():.1f}={y[q==i].sum()/mu[q==i].sum():.2f}+-{y[q==i].sum()**.5/mu[q==i].sum():.2f} (gas {r[q==i].mean():+.2f})' for i in range(5)))
    if kind == 'n_cc':                      # random test: exchange the gas excess among galaxies with a similar expected rate
        o = np.argsort(mu); T = (r*(y-mu)).sum(); n = 0
        for _ in range(4000):
            p = np.empty(len(o), int); 
            for j in range(0, len(o), 200): b = o[j:j+200]; p[b] = rng.permutation(b)
            n += (r[p]*(y-mu)).sum() >= T
        print(f'   random exchange as strong: {n} of 4000')
