#!/usr/bin/env python3
"""HD 157785: blind search for repeating dips in light_curve.csv (column flux_blind, cleaned without knowing about the dips), periods of 5 to 60 days.
Controls: the same light curve upside down, and 40 copies in which the sectors are shifted against each other by random times of up to 40 days, so that
no real period can survive.     usage: python3 blind_search.py   (about 10 minutes on 8 cores; writes blind_search.json; needs numpy)"""
import json, os
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); LENGTH, SHIFTS, BIN = 4.3 / 24, 40, .045; mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))

def depths(s):
    """Depth of a flat dip against a straight line over 2 days, at every moment of a sector; error = the scatter of these depths."""
    A = np.genfromtxt(os.path.join(HERE, 'light_curve.csv'), delimiter=',', names=True); A = A[A['sector'] == s]; T, G, y = A['time_btjd'], A['part'], A['flux_blind'] - 1; bad = np.abs(y) > 12 * mad(np.diff(y)) / 2**.5; o = []
    for m in np.arange(T[0], T[-1], .02):
        i = (np.abs(T - m) < .9) & ~bad & (G == G[np.argmin(np.abs(T - m))]); a = np.abs(T[i] - m) < LENGTH / 2
        if a.sum() < .7 * LENGTH / .0208 or (~a).sum() < 24: continue
        o.append((m, np.linalg.lstsq(np.column_stack([-1. * a, np.ones(i.sum()), T[i] - m]), y[i], rcond=None)[0][0] * 1e6, s))
    o = np.array(o); return np.column_stack([o, np.full(len(o), mad(o[:, 1]))])

def search(job):
    """Every period and phase with at least 3 covered crossings; returns the three strongest different periods."""
    kind, seed, D = job; t, d, w = D[:, 0], D[:, 1] * (-1 if kind == 'upside down' else 1), D[:, 3]**-2.
    if kind == 'shifted': g = np.random.default_rng(seed); t = t + np.array([g.uniform(-40, 40) for _ in range(300)])[D[:, 2].astype(int)]
    F = np.arange(1 / 60, 1 / 5, BIN / 3 / np.ptp(t)); best = np.zeros((len(F), 4))
    for h in (0, .5):
        for i, f in enumerate(F):
            n = int(1 / f / BIN); b = (((t * f) % 1) * n + h).astype(np.int64) % n; c = np.floor(t * f + h / n).astype(np.int64); u, k = np.unique(b * 100003 + c - c.min(), return_inverse=True); m = np.bincount(k); dm, wm, bb = np.bincount(k, d) / m, np.bincount(k, w) / m, (u // 100003).astype(int)      # one value per crossing
            a, s, q = np.bincount(bb, wm, n), np.bincount(bb, wm * dm, n), np.bincount(bb, minlength=n); v = np.where(q >= 3, s / np.sqrt(np.maximum(a, 1e-30)), 0); j = v.argmax()
            if v[j] > best[i, 0]: best[i] = v[j], 1 / f, s[j] / a[j], q[j]
    o = []
    for r in best[np.argsort(-best[:, 0])]:
        if all(abs(r[1] / x[1] - 1) > .003 for x in o): o.append([float('%.6g' % x) for x in r])
        if len(o) == 3: return kind, o

if __name__ == '__main__':
    with Pool(int(os.environ.get('JOBS', os.cpu_count() or 4))) as p:
        D = np.vstack(p.map(depths, (12, 39, 66, 93, 103, 104))); out = dict(shifted=[])
        for kind, o in p.imap(search, [('real', 0, D), ('upside down', 0, D)] + [('shifted', i, D) for i in range(SHIFTS)]):
            if kind == 'shifted': out['shifted'].append(round(o[0][0], 1)); continue
            out[kind] = o; print(kind, '|', '; '.join('%.4f d at %.1f sigma, %.0f ppm, %d crossings' % (r[1], r[0], r[2], r[3]) for r in o), flush=True)
    out['shifted'].sort(reverse=True); print('strongest in %d shifted copies:' % SHIFTS, *out['shifted'][:8]); json.dump(out, open(os.path.join(HERE, 'blind_search.json'), 'w'), indent=1)
