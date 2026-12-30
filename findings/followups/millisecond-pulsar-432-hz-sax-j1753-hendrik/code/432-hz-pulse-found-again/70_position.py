"""Which direction does the pulse come from? Moves the assumed position over the field, refits the orbit, records the summed power.
Uses only the pulse phase inside each dwell (free phase per dwell). Usage: 70_position.py RAW OUTDIR source"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import json, numpy as np, rx, erfa
from multiprocessing import get_context
raw, out, src = sys.argv[1:4]; J = json.load(open(f'{out}/checks_{src}.json'))['fit']; ev = rx.load(raw, src); c = rx.chunks(ev, J['f0'])
ra, dec, _ = rx.SRC[src]; p0 = np.array([J['f0'], J['ax'], J['P'], (J['tasc_mjd']-rx.tdb_mjd(ev, 0.))*86400])
met = c['t']+ev['tb0']+ev['T0']; mjd = rx.tdb_mjd(ev, c['t']); T, X = rx.orbit(raw); r = np.array([np.interp(met-500*0, T, X[:, i]) for i in range(3)]).T   # spacecraft position near these times
tt = np.linspace(c['t'].min(), c['t'].max(), 200); e = erfa.epv00(2400000.5, rx.tdb_mjd(ev, tt))[1]['p']*149597870700.; E = np.array([np.interp(c['t'], tt, e[:, i]) for i in range(3)]).T
# undo the light travel time difference between arrival time at the barycenter and at the spacecraft
back = np.interp(c['t'], tt, 0*tt)+E@np.array([np.cos(np.radians(dec))*np.cos(np.radians(ra)), np.cos(np.radians(dec))*np.sin(np.radians(ra)), np.sin(np.radians(dec))])/rx.C
r = np.array([np.interp(met-back, T, X[:, i]) for i in range(3)]).T
def u(a, d): a, d = np.radians([a, d]); return np.array([np.cos(d)*np.cos(a), np.cos(d)*np.sin(a), np.sin(d)])
def one(g):
    dx, dy = g; dl = (r+E)@(u(ra+dx/60/np.cos(np.radians(dec)), dec+dy/60)-u(ra, dec))/rx.C; dl = dl-dl.mean(); s = np.polyfit(c['t']-c['t'].mean(), dl, 1)[0]
    q = p0.copy(); f = p0[0]; cc = dict(c, c=c['c']*np.exp(-2j*np.pi*f*(dl-s*(c['t']-c['t'].mean()))))   # the linear part is a pure frequency shift
    return max(rx.refine(cc, q, stages=st)[1] for st in ((None,), (1024., None)))
g = np.arange(-60, 61, 6.); G = [(x, y) for y in g for x in g]; fine = [(x, y) for y in np.arange(-5, 6, 1.) for x in np.arange(-5, 6, 1.)]
one((0., 0.))
with get_context('fork').Pool(int(os.environ.get('RX_PROCS', 4))) as pool: S = np.array(pool.map(one, G, 8)).reshape(len(g), len(g))
i, j = np.unravel_index(S.argmax(), S.shape); G2 = [(g[j]+x, g[i]+y) for y in np.arange(-6, 7, 1.5) for x in np.arange(-6, 7, 1.5)]
with get_context('fork').Pool(int(os.environ.get('RX_PROCS', 4))) as pool: S2 = np.array(pool.map(one, G2, 8))
k = S2.argmax(); R = dict(power_at_source=float(one((0., 0.))), best=float(S2[k]), best_offset_arcmin=[float(x) for x in G2[k]], grid=list(map(float, g)), map=S.tolist(), offsets_within_9_of_best=[(float(a), float(b), float(s)) for (a, b), s in zip(G+G2, list(S.ravel())+list(S2)) if s > S2[k]-9.2])
json.dump(R, open(f'{out}/position_{src}.json', 'w'), indent=1); print(src, {a: b for a, b in R.items() if a not in ('map', 'grid', 'offsets_within_9_of_best')}); W = np.array(R['offsets_within_9_of_best']); print('99% region (within 9.2):', len(W), 'points, east', W[:, 0].min(), W[:, 0].max(), 'north', W[:, 1].min(), W[:, 1].max())
