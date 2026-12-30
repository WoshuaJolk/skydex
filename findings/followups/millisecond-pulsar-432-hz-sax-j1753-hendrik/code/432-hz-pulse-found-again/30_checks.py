"""Checks on a fitted signal: RXTE orbit, detectors, energies, harmonic, locked fits. Usage: 30_checks.py RAW OUTDIR source orbit_json"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import json, numpy as np, rx
from scipy.stats import chi2
raw, out, src, js = sys.argv[1:5]; J = json.load(open(js)); q0 = np.array([J['f0'], J['ax'], J['P'], J['tasc_s']]); R = {}
ev = rx.load(raw, src); c = rx.chunks(ev, q0[0]); nd = c['nd']; p, S = rx.refine(c, q0, stages=(None,)); lg = lambda S, n: float(rx.logp(S, n)[0])
def say(k, v): R[k] = v; print(k, v, flush=True)
say('fit', dict(f0=p[0], ax=p[1], P=p[2], tasc_mjd=rx.tdb_mjd(ev, p[3]), power=S, log10chance_fixed=-lg(S, nd)))
# errors from a random walk on the summed power (log-likelihood = power/2)
rng = np.random.default_rng(2); step = np.array([1.5e-5, 4e-5, .08, 2.]); x = p.copy(); L = S/2; ch = []; acc = 0
for i in range(24000):
    y = x+step*rng.normal(size=4)*0.7*rng.choice([0.2, 1.0])
    if y[1] < 0: continue
    l = rx.power(c, y).sum()/2
    if np.log(rng.random()) < l-L: x, L = y, l; acc += 1
    if i > 4000 and i % 10 == 0: ch.append(np.r_[x, 2*L])
ch = np.array(ch); print('walk acceptance', acc/24000); say('errors', dict(zip(('f0', 'ax', 'P', 'tasc_s'), map(float, ch[:, :4].std(0)))))
# 1-3 RXTE itself
T, X = rx.orbit(raw); m = (T > ev['T0']-20000) & (T < ev['T0']+ev['raw'].max()+20000); T, X = T[m], X[m]
h = np.cross(X[:, :3], X[:, 3:]); e3 = h.mean(0)/np.linalg.norm(h.mean(0)); e1 = np.cross([0, 0, 1.], e3); e1 /= np.linalg.norm(e1); e2 = np.cross(e3, e1)
an = np.unwrap(np.arctan2(X[:, :3]@e2, X[:, :3]@e1)); PR = 2*np.pi/np.polyfit(T-T[0], an, 1)[0]
ra, dec = np.radians(rx.SRC[src][:2]); n = np.array([np.cos(dec)*np.cos(ra), np.cos(dec)*np.sin(ra), np.sin(dec)]); s = X[:, :3]@n/rx.C
say('rxte_orbital_period_s', float(PR)); say('rxte_delay_amplitude_lts', float(np.ptp(s)/2))
def best(starts, **k):
    r = [rx.refine(c, a, **k) for a in starts]; return max(r, key=lambda z: z[1])
b = rx.refine(c, p, freek=True, stages=(None,)); b2 = rx.refine(c, b[0], freek=True, k=1.0, stages=(None,)) ; b = max(b, b2, key=lambda z: z[1])
say('free_spacecraft_factor', dict(k=float(b[2]), power=float(b[1]), f0=b[0][0], ax=b[0][1], P=b[0][2]))
kk = np.arange(-1.5, 3.01, 0.1); pr = []
for d in (1, -1):
    q = p.copy()
    for k in (kk[kk >= 1-1e-9] if d == 1 else kk[kk <= 1+1e-9][::-1]): z = rx.refine(c, q, k=k, stages=(None,), iters=1); q = z[0]; pr.append((float(k), float(z[1]), float(z[0][1]), float(z[0][2])))
pr.sort(); R['k_profile'] = pr; best_k = max(pr, key=lambda z: z[1]); near = [z for z in pr if z[1] > best_k[1]-1]
say('k=0 (no spacecraft correction)', [z for z in pr if abs(z[0]) < .01][0]); say('k=1', [z for z in pr if abs(z[0]-1) < .01][0]); say('k=-1 (reversed)', [z for z in pr if abs(z[0]+1) < .01][0])
# full searches without the pulsar orbit or with the RXTE period
lock = []
for ph in np.arange(0, 1, 0.1): 
    for a in (0.3, 0.7, 1.0, 1.5): lock.append([p[0], a*p[1], PR, p[3]+ph*PR])
from multiprocessing import get_context
def f1(a): return rx.refine(c, np.array(a), P_fixed=True)
def f2(a): return rx.refine(c, np.array(a[:4]), P_fixed=True, k=a[4])
with get_context('fork').Pool(4) as pool: r1 = max(pool.map(f1, lock), key=lambda z: z[1]); r2 = max(pool.map(f2, [l+[0.] for l in lock]), key=lambda z: z[1])
say('orbit locked to RXTE period', dict(power=float(r1[1]), ax=r1[0][1])); say('orbit locked to RXTE period, k=0', dict(power=float(r2[1]), ax=r2[0][1]))
def noorb(k):
    g = np.arange(-0.1, 0.1, 5e-5); return max(rx.power(c, (p[0]+x, 0., 1e5, 0.), k=k).sum() for x in g)
say('no orbit, k=1', float(noorb(1.))); say('no orbit, k=0', float(noorb(0.)))
# steady signal in the spacecraft's own clock, each dwell free: strongest power within 0.15 Hz
e2_ = dict(ev, t=ev['raw']-ev['raw'][0]); cs = rx.chunks(e2_, p[0]); g = np.arange(-0.15, 0.15, 4e-5); Z = np.array([rx.power(cs, (p[0]+x, 0., 1e5, 0.)) for x in g]); say('steady in spacecraft time: best power per dwell within 0.15 Hz, any frequency', [round(float(v), 1) for v in Z.max(0)])
# harmonic, detectors, energies at fixed values
def fixed(name, e, mult=1):
    cc = rx.chunks(e, mult*p[0]) if len(e['t']) else None; 
    q = p.copy(); q[0] *= mult; o, Re, Im, N = rx.power(cc, q, full=True); u = N > 0; S = float(o[u].sum())
    v = [round(float(x), 1) for x in o]; say(name, dict(power=round(S, 1), dof=int(2*u.sum()), log10chance=round(-lg(S, int(u.sum())), 2), per_dwell=v, events=int(N.sum()), phase=[round(float(x), 3) for x in np.arctan2(Im, Re)/2/np.pi])); return Re, Im, N
Re0, Im0, N0 = fixed('main band', ev)
fixed('twice the frequency', ev, 2); fixed('half the frequency', ev, .5); fixed('1.5 times (control)', ev, 1.5)
def realign(e, m): # same time origin and dwell numbers as the main band
    return dict(t=e['t'][m], dw=e['dw'][m], sc=e['sc'][m], raw=e['raw'][m], pcu=e['pcu'][m])
for u in np.unique(ev['pcu']): fixed(f'detector {u}', realign(ev, ev['pcu'] == u))
def band(lo, hi):
    e = rx.load(raw, src, (lo, hi)); off = (e['T0']+e['tb0'])-(ev['T0']+ev['tb0']); e['t'] = e['t']+off; return e
for lo, hi, nm in ((5, 14, '2-6 keV'), (15, 37, '6-16 keV'), (38, 71, '16-30 keV'), (72, 249, 'above 30 keV')): 
    e = band(lo, hi)
    if e['dw'].max()+1 == nd: fixed(nm, e)
    else: print(nm, 'dwells differ')
R['amplitude_per_dwell_percent_of_all_counts'] = [round(float(100*2*np.sqrt(max(a*a+b*b-n, 0))/n), 2) for a, b, n in zip(Re0, Im0, N0)]; print(R['amplitude_per_dwell_percent_of_all_counts'])
json.dump(R, open(f'{out}/checks_{src}.json', 'w'), indent=1, default=float)
