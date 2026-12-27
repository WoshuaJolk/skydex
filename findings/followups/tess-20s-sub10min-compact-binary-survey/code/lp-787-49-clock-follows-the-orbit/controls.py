"""Made-up clocks at the real observing times, with random noise of the measured size, sent through the same fits as the star. Writes controls.json.
Usage: python3 controls.py [processes]   (about an hour on one processor; needs numpy)"""
import json, os, sys
from multiprocessing import Pool
import numpy as np
from clock import *
AMP = {'TESS': 4.0e-3, 'Gaia': 4.5e-3, 'ZTF': 4.0e-3}
def fake(A, seed):
    B, _ = load(); q = Data(B); r = np.random.default_rng(seed); a = np.array([AMP[k] for k in q.tel]); d = A * np.sin(TW * (q.t - T0) / P0) / 86400
    q.z = q.n * a * np.exp(1j * TW * ((558.819 - F0) * q.t - 558.819 * d - r.uniform())) + np.sqrt(q.n) * (r.normal(size=len(q.t)) + 1j * r.normal(size=len(q.t))); return q
def job(a):
    kind, seed = a
    if kind == 'steady': return kind, fixed(fake(0., seed), 2)['orbit_gain']
    if kind == 'delay': return kind, fixed(fake(52., seed), 2)['delay_s']
    q = fake(0. if kind == 'steady free' else 52., seed); P, g = free(thin(q), 4, 12., 1e-4); return kind, (float(P[g.argmax()]), float(g.max() - fixed(q, 2)['steady']))
if __name__ == '__main__':
    J = [('steady', i) for i in range(1000)] + [('delay', 10000 + i) for i in range(300)] + [('steady free', 20000 + i) for i in range(100)] + [('delay free', 30000 + i) for i in range(40)]
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 1) as p: O = p.map(job, J, chunksize=5)
    g = lambda k: np.array([v for q, v in O if q == k]); R = {}
    B, _ = load(); d = Data(B); P, u = free(thin(d), 4, 12., 1e-4); R['star, same coarse search'] = [round(float(P[u.argmax()]), 1), round(float(u.max() - fixed(d, 2)['steady']), 1)]; R['star, same coarse fit at the orbit of Gaia'] = fixed(d, 2)['orbit_gain']
    a = g('steady'); R['1000 steady clocks, orbit of Gaia: gain median, 99%, largest'] = [round(float(v), 1) for v in np.percentile(a, [50, 99, 100])]
    a = g('delay'); R['300 clocks with 52 s: mean and scatter of the delay found'] = [round(float(a.mean()), 1), round(float(a.std()), 1)]
    a = g('steady free'); R['100 steady clocks, any orbit from 60 to 1000 d: gain median, 90%, largest'] = [round(float(v), 1) for v in np.percentile(a[:, 1], [50, 90, 100])]; R['of these, best period within 3 d of 237.77'] = int((np.abs(a[:, 0] - P0) < 3).sum())
    a = g('delay free'); R['40 clocks with 52 s, any orbit: right period within 3 d'] = int((np.abs(a[:, 0] - P0) < 3).sum()); R['their gains: smallest, median, largest'] = [round(float(v), 1) for v in np.percentile(a[:, 1], [0, 50, 100])]
    for k, v in R.items(): print(k, v)
    json.dump(R, open(os.path.join(D, 'controls.json'), 'w'), indent=1)
