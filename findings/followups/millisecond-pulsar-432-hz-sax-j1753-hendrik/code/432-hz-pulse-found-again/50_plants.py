"""Fake signals at the real event times of a source, through the same orbit fit. Usage: 50_plants.py RAW OUTDIR source amplitude first last
Kinds: 'onboard' = steady in spacecraft time; 'sky' = steady sky pulse, no orbit; otherwise a sky pulse with the given orbital period (s)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import json, numpy as np, rx
raw, out, src, amp, i0, i1 = sys.argv[1:7]; amp = float(amp); ev = rx.load(raw, src); PR = 5649.0
kinds = []
for r in range(4): kinds += ['onboard', 'sky', 2500., 3600., 4700., 5300., PR, 5655.3, 6100., 7200., 9000., 14000.]
res = []
for i in range(int(i0), min(int(i1), len(kinds))):
    k = kinds[i]; rng = np.random.default_rng(100+i); f = 431.6+rng.choice([-1, 1])*rng.uniform(5, 40); e = dict(ev); t = ev['t'].copy(); clock = t if k != 'onboard' else ev['raw']-ev['raw'][0]
    P = k if not isinstance(k, str) else 1e5; ax = 0. if isinstance(k, str) else 0.0355/f*P/2/np.pi*rng.uniform(.5, 1.3); ta = rng.uniform(0, P)
    ph = np.mod(f*(clock-ax*np.sin(2*np.pi/P*(clock-ta)))+np.repeat(rng.random(ev['dw'].max()+1), np.bincount(ev['dw'])), 1)
    m = rng.random(len(t)) < amp                              # this share of the events gets a phase drawn from 1+cos
    u = rng.random(m.sum()); x = u.copy()
    for _ in range(40): x -= (x+np.sin(2*np.pi*x)/2/np.pi-u)/(1+np.cos(2*np.pi*x)+.05)
    d = np.mod(x-ph[m]+.5, 1)-.5; t[m] += d/f; o = np.argsort(t, kind='stable'); o = o[np.argsort(ev['dw'][o], kind='stable')]
    e.update(t=t[o], sc=ev['sc'][o], pcu=ev['pcu'][o], raw=ev['raw'][o]); c = rx.chunks(e, f); r, _ = rx.orbit_fit(c, ntop=16); p, S = r[0]
    truth = float(rx.power(c, (f, ax, P, ta)).sum()) if k != 'onboard' else None; nxt = max([s for q, s in r if abs(q[2]/p[2]-1) > 1e-3] or [0])
    res.append(dict(kind=k, f=f, ax=ax, P=P, fit_f0=p[0], fit_ax=p[1], fit_P=p[2], power=S, power_at_truth=truth, next=nxt)); print(json.dumps(res[-1], default=float), flush=True)
    json.dump(res, open(f'{out}/plants_{src}_{int(i0):02d}.json', 'w'), indent=1, default=float)
