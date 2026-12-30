"""Fit half the dwells, predict the other half, both ways; same test at 1000 unrelated frequencies.
Usage: 40_predict.py RAW OUTDIR source center_Hz [new=source2] [only=odd|even|loo] [ntop=32] [sectors=1] [tag=]  (new: fit all dwells of source, predict the dwells of source2)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import json, numpy as np, rx
from scipy.stats import gumbel_r
from multiprocessing import get_context
kv = dict(x.split('=') for x in sys.argv[1:] if '=' in x); raw, out, src, fc = [x for x in sys.argv[1:] if '=' not in x][:4]; fc = float(fc)
def walk(c, p, use, n=6000, seed=3):
    """Samples of the fit's error region."""
    rng = np.random.default_rng(seed); st = np.array([2e-5, 1e-4, .3, 3.]); x = p.copy(); B = rx.rebase(c, p, use=use); L = rx.rpower(B, x)/2; C = np.diag(st**2)
    for rnd in range(4):
        ch = []; A = np.linalg.cholesky(C*1.2+np.diag((st*1e-3)**2))
        for i in range(n//4):
            y = x+A@rng.normal(size=4)*rng.choice([.1, .4, 1.])
            if y[1] <= 0: continue
            l = rx.rpower(B, y)/2
            if np.log(rng.random()) < l-L: x, L = y, l
            ch.append(x)
        ch = np.array(ch); C = np.cov(ch.T)
    return ch[::3], C
def null(j):
    """Best power of the whole prediction box moved to the unrelated frequency number j."""
    Z, f0, sizes = G['Z'], G['box'][0, 0], G['sizes']; f = G['fs'][j]; c = dict(t=Z['t'], c=Z['Z'][:, j].astype(complex), n=Z['n'], d=Z['d'], sc=Z['sc'], fc=float(f), nd=Z['nd']); a = 0; m = 0.
    for s in sizes:
        B = G['box'][a:a+s].copy(); a += s; B[:, 0] += f+G['frac'][j]-f0; b = rx.rebase(c, B[0]); m = max(m, max(rx.rpower(b, q) for q in B))
    return m
G = {}
def test(evT, uT, evH, uH, shift, name):
    c = rx.chunks(evT, fc); r, _ = rx.orbit_fit(c, uT, ntop=int(kv.get('ntop', 32)), sectors=int(kv.get('sectors', 1))); best = r[0][1]; sols = []
    for p, S in r:
        if S > best-25 and all(abs(p[2]-q[2]) > 1 for q, _ in sols): sols.append((p, S))
    box = []
    for p, S in sols:
        s, Cv = walk(c, p, uT); s = np.vstack([p[None], s[np.random.default_rng(5).choice(len(s), 150)]]); s[:, 3] += shift; box.append(s)
    G['sizes'] = [len(b) for b in box]; box = np.vstack(box); cH = rx.chunks(evH, box[0, 0], sel=uH[evH['dw']]); v = np.array([rx.power(cH, q, uH).sum() for q in box]); per = rx.power(cH, box[v.argmax()], uH)
    rng = np.random.default_rng(7); al = np.arange(100, 1900); f0 = box[0, 0]; al = al[np.all([abs(al-h*f0) > 3 for h in (.5, 1, 2, 3)], axis=0)]; fs = np.sort(rng.choice(al, 1000, replace=False))
    G.update(box=box, fs=fs, frac=rng.uniform(-.4, .4, 1000), Z=rx.grid_chunks(evH, fs, uH))
    with get_context('fork').Pool(int(os.environ.get('RX_PROCS', 4))) as pool: nl = np.array(pool.map(null, range(1000), 20))
    lo, sc = gumbel_r.fit(nl); z = (v.max()-lo)/sc
    R = dict(name=name, fitted_on=[int(i) for i in np.where(uT)[0]], solutions_within_25=[dict(P=float(p[2]), ax=float(p[1]), f0=float(p[0]), power=float(S)) for p, S in sols], next=float(max([S for p, S in r if abs(p[2]/r[0][0][2]-1) > 1e-3] or [0])),
        predicted_at_best_fit=float(v[0]), predicted_best_in_box=float(v.max()), per_dwell=[round(float(x), 1) for x in per], dwells=int(uH.sum()), log10chance_single=float(-rx.logp(v[0], int(uH.sum()))[0]), null_median=float(np.median(nl)), null_max=float(nl.max()), log10chance_from_null=float(np.log10(max(gumbel_r.sf(v.max(), lo, sc), 1e-300))), box_trials=len(box))
    print(json.dumps(R, indent=1), flush=True); return R
ev = rx.load(raw, src); n = ev['dw'].max()+1; a = np.arange(n) % 2 == 0; res = []; only = kv.get('only')
if 'new' in kv:
    e2 = rx.load(raw, kv['new']); sh = (ev['T0']+ev['tb0'])-(e2['T0']+e2['tb0'])
    res.append(test(ev, np.ones(n, bool), e2, np.ones(e2['dw'].max()+1, bool), sh, 'all claimed dwells -> '+kv['new']))
elif only == 'loo':
    for d in range(n): u = np.arange(n) == d; res.append(test(ev, ~u, ev, u, 0., f'all but dwell {d} -> dwell {d}'))
else:
    if only != 'even': res.append(test(ev, a, ev, ~a, 0., 'odd -> even'))
    if only != 'odd': res.append(test(ev, ~a, ev, a, 0., 'even -> odd'))
json.dump(res, open(f"{out}/predict_{src}{'_new' if 'new' in kv else ''}{'_'+only if only else ''}{kv.get('tag', '')}.json", 'w'), indent=1)
