"""LW-F3: flare, simple lens, large-star lens, even bump or nothing? Reads light-and-quiet-stars.csv beside this file (percent above the quiet level).
The same test is run on 100 quiet stars as they are, and with the best lens or the best flare of LW-F3 added at random times."""
import os, numpy as np, pandas as pd, warnings
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
warnings.filterwarnings('ignore')
T = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'light-and-quiet-stars.csv')); h = T.hours.values

def rays(y):  # cosmic rays: images more than 6 times the noise from the middle of the 9 images around them, same rule for every star
    y = y.copy(); d = y-pd.Series(y).rolling(9, center=True, min_periods=4).median().values; bad = abs(d) > 6*1.4826*np.nanmedian(abs(d)); y[bad] = np.nan; return y, bad
RAW = {k: T[k].values for k in T if k != 'hours'}; Y = {k: rays(v)[0] for k, v in RAW.items()}

def flare(t, p): t0, a, u, d, c = p; return c + a*np.where(t < t0, np.exp(-((t-t0)/u)**2), np.exp(-np.maximum(t-t0, 0)/abs(d)))
def lens(t, p):  # one dark body, point-like star, share of blended light free: as many numbers as the flare
    t0, a, tE, u0, c = p; f = lambda u2: (u2+2)/np.sqrt(u2*(u2+4)); u0 = abs(u0)+1e-3; return c + a*(f(u0**2+((t-t0)/tE)**2)-1)/(f(u0**2)-1)
def disk(t, p):  # the dark body crosses the face of a much larger star
    t0, a, w, c = p; return c + a*np.sqrt(np.clip(1-((t-t0)/w)**2, 0, None))
def bump(t, p): t0, a, u, c = p; return c + a*np.exp(-((t-t0)/u)**2)
KIND = dict(flare=flare, lens=lens, disk=disk, bump=bump)

def test(y, near):
    g = np.isfinite(y); t, y = h[g], y[g]; away = abs(t-near) > 2.5; c = np.median(y[away]); e = 1.4826*np.median(abs(y[away]-c)); m = lambda f: np.minimum(((y-f)/e)**2, 16).sum(); out = dict(flat=(m(c)+np.log(len(y)), [c]))
    a = np.median(y[abs(t-near) < .25])-c
    starts = dict(flare=[(near+s, a, u, d, c) for s in (-.4, 0) for u in (.2, .5) for d in (.4, 1)], lens=[(near+s, a, w, u, c) for s in (-.2, .2) for w in (.5, 1.5) for u in (.3, 1)], disk=[(near+s, a, w, c) for s in (-.2, .2) for w in (.6, 1, 1.5)], bump=[(near+s, a, w, c) for s in (-.2, .2) for w in (.4, .9)])
    for k, f in KIND.items():
        best = min((least_squares(lambda p: (y-f(t, p))/e, s, loss='soft_l1', x_scale=[.2, .5, .2, .2, .2][:len(s)], max_nfev=150) for s in starts[k]), key=lambda r: m(f(t, r.x))); out[k] = (m(f(t, best.x))+len(best.x)*np.log(len(y)), best.x)
    return out

def one(job):
    name, what, t0, better, par = job; y = Y[name]
    z = y if what == 'nothing' else y+KIND[what](h-t0+par[0], np.r_[par[:-1], 0])
    q = test(z, t0+(.3 if what == 'flare' else 0)); return name, what, min(q['lens'][0], q['disk'][0])-q['flare'][0], q['flat'][0]-min(v[0] for k, v in q.items() if k != 'flat')

def main():
    bad = rays(RAW['LW-F3'])[1]; print('images dropped for LW-F3 at hours', h[bad], '; middle quiet star:', np.median([rays(v)[1].sum() for k, v in RAW.items() if k != 'LW-F3'])); lead = {}
    for name, y in (('all images', RAW['LW-F3']), ('cosmic rays dropped', Y['LW-F3'])):
        r = test(y, 3.1); print(f'LW-F3, {name}: BIC (lower is better)', {k: round(v[0]) for k, v in r.items()}, {k: np.round(v[1], 2).tolist() for k, v in r.items()})
        lead[name] = min(r[k][0] for k in ('lens', 'disk'))-r['flare'][0]; print('   flare ahead of the better lens by %.0f, of the even bump by %.0f' % (lead[name], r['bump'][0]-r['flare'][0]))
    better = min(('lens', 'disk'), key=lambda k: r[k][0]); rng = np.random.default_rng(3); jobs = []  # planted shapes: the fits with cosmic rays dropped
    for name in [q for q in T if q.startswith('quiet')]:
        t0 = rng.uniform(3, 18); jobs += [(name, w, t0, better, None if w == 'nothing' else r[w][1]) for w in ('nothing', better, 'flare')]
    with ProcessPoolExecutor(min(5, os.cpu_count() or 1)) as ex: rows = list(ex.map(one, jobs, chunksize=10))
    R = pd.DataFrame(rows, columns='star planted flare_ahead_of_lens event_ahead_of_flat'.split()).round(1); R.to_csv('shape-controls.csv', index=False)
    for w, g in R.groupby('planted'): print(w, len(g), 'flare ahead of lens: 5,50,95%', np.percentile(g.flare_ahead_of_lens, [5, 50, 95]).round(1), '| at least as much as LW-F3: all images %d, cosmic rays dropped %d' % tuple((g.flare_ahead_of_lens >= v).sum() for v in lead.values()), '| more than 10: %d' % (g.flare_ahead_of_lens > 10).sum(), '| event ahead of flat, middle %.0f' % g.event_ahead_of_flat.median())

if __name__ == '__main__': main()
