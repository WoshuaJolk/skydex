#!/usr/bin/env python3
"""HD 221402: two tests of the 16.5-day signal that do not rest on the strength of the whole.
1 Each half of the light predicts the other. The strongest repeating dip (period 5 to 100 days, 3 dips or more) is searched in sectors 2, 28 and 29 (2018 and 2020) alone, with the program and the noise model of blind_search.py. The clock of
  these dips (period and time, with their errors) is then fitted with the shape of a real transit, as in analyze.py, and the same shape is looked for at the moments that it predicts for sectors 68, 69, 96, 105 and 106 (2023 to 2026). The prediction may be
  off by up to two of its own errors, in 21 steps; the best counts. For comparison the same is done at 236 other phases. Then the other way round. A sector is only asked if the clock gives its dips to better than 3 hours.
2 Without the noise model: every dip is measured against a smooth curve (polynomial of order 2) through the light beside it, which reaches 6.8 hours to both sides of its middle; the 5.6 hours around the middle are left out of the curve. Reach and order were chosen only from moments without dips: the setting with the smallest error there. The same measurement at all other moments (every 0.1 day) gives the error.
usage: python3 halves.py     (about 5 minutes on 4 cores; writes halves.json; needs numpy and scipy; first make_light_curve.py)"""
import json, os
from multiprocessing import Pool
import numpy as np
import blind_search as b
from analyze import DT, HERE, LENGTHS, SHAPE, SIZE, amplitude, clock, crossings, filtered, read, sectors, sn, transit, windows

P0, T0, SPLIT, PMIN, PMAX, NEAR = 16.51570, 2384.6369, 29, 5., 100., 3 / 24; LENGTH, REACH, ORDER = 4.5 / 24, 1.5, 2          # last three: the test without noise model
LIGHT = [('light_curve.csv', s) for s in sectors('light_curve.csv')] + [('light_curve_pixels.csv', s) for s in sectors('light_curve_pixels.csv') if s not in sectors('light_curve.csv')]          # raw images only where no official light exists
score = lambda S, P, T, m: sn(crossings(S, P, T, m))
def run(p): return b.part((p, np.zeros((0, b.K))))[0]

def strongest(S, W):
    """Strongest repeating dip of these sectors alone."""
    b.ready(S); span = np.ptp(b.I) * DT; P = np.exp(np.arange(np.log(PMIN), np.log(PMAX), b.DRIFT / span)); start = S[0]['first'] * DT
    with Pool(W, b.ready, (S,)) as pool: r = np.vstack(pool.map(run, np.array_split(P, 200), chunksize=4))
    k = int(r[:, 0].argmax()); p, t = P[k], start + r[k, 2] + DT / 2; G = [(score(S, p * (1 + a * b.DRIFT / span), t + d * DT, m), p * (1 + a * b.DRIFT / span), t + d * DT, m) for a in np.linspace(-3, 3, 49) for d in range(-9, 10) for m in LENGTHS]
    return max(G), len(P)

def predict(A, B, W):
    (s, P, T, m), n = strongest(A, W); q = clock(windows(A, P, T)); P1, T1 = P + q[1], T + q[0]; late = lambda n: float(np.sqrt(q[2][0]**2 + 2 * n * q[3] + (n * q[2][1])**2)); shape = lambda x: transit(x, P1, SHAPE, .3, SIZE); steps = np.linspace(-2, 2, 21)
    asked = [v for v in B if late(((v['first'] + v['size'] / 2) * DT - T1) / P1) < NEAR]
    def at(f):
        E = windows(asked, P1, T1 + f * P1); r = np.array([[amplitude([w], shape, u * late(w[3] + f)) for w in E] for u in steps]).reshape(21, -1, 2); return r[:, :, 0].sum(1) / np.sqrt(np.maximum(r[:, :, 1].sum(1), 1e-30)), r, E
    z, r, E = at(0.); k = int(z.argmax()); N, D = r[k].T; other = np.array([at(f)[0].max() for f in np.arange(.03, .9701, .004)])
    return dict(searched_sectors=[v['sector'] for v in A], periods=n, strongest_sigma=round(s, 2), period_d=round(P, 4), dips=len(windows(A, P, T)), clock_period_d=[round(P1, 5), round(float(q[2][1]), 5)], asked_sectors=[v['sector'] for v in asked], not_asked_clock_too_vague=[v['sector'] for v in B if v not in asked],
                errors_of_the_prediction_minutes=[round(1440 * late(w[3])) for w in E], sigma_exactly_at_the_prediction=round(float(z[10]), 2), sigma_at_the_prediction=round(float(z[k]), 2), off_by_errors=round(float(steps[k]), 1), depth_ppm=round(1e3 * float(N.sum() / D.sum())), error_ppm=round(1e3 / float(D.sum())**.5),
                predicted_dips=len(E), sigma_of_each=[round(float(a / d**.5), 1) for a, d in zip(N, D)], other_phases=len(other), other_phases_highest=round(float(other.max()), 2), other_phases_as_strong=int((other >= z[k]).sum()))

def plain(job):
    """Every dip of one sector against a smooth curve through the light beside it."""
    i, y, c, part = read(*job); k = np.concatenate(part); t, y = (i[k] + .5) * DT, 1e3 * (y[k] - np.median(y[k])); use = np.abs(y - np.median(y)) < 6 * 1.4826 * np.median(np.abs(y - np.median(y))); t, y = t[use], y[use]; step = max(np.median(np.diff(t)), DT)
    def dip(c, full=False):
        x = t - c; near = np.abs(x) < REACH * LENGTH; inside, good = np.abs(x) < .47 * LENGTH, near & (np.abs(x) > .62 * LENGTH)
        if inside.sum() * step < .56 * LENGTH or min((x[good] < 0).sum(), (x[good] > 0).sum()) * step < .7 * (REACH - .62) * LENGTH: return None
        out = good.copy(); X = np.vander(x / (REACH * LENGTH), ORDER + 1)
        for _ in range(3): r = y - X @ np.linalg.lstsq(X[good], y[good], rcond=None)[0]; good = out & (np.abs(r) < 4 * 1.4826 * np.median(np.abs(r[good])))
        d = -r[inside].mean(); return (d, 24 * x[near], r[near]) if full else d
    far = [q for q in np.arange(t[0], t[-1], .1) if abs((q - T0 + P0 / 2) % P0 - P0 / 2) > (REACH + .5) * LENGTH]; C = np.array([d for d in map(dip, far) if d is not None]); mid = np.median(C); err = 1.4826 * np.median(np.abs(C - mid)); out = []
    for n in range(int(np.ceil((t[0] - T0) / P0)), int((t[-1] - T0) // P0) + 1):
        r = dip(T0 + n * P0, True); out.append(dict(sector=job[1], light='official' if job[0] == 'light_curve.csv' else 'raw images', mid_btjd=round(T0 + n * P0, 3), measured=r is not None))
        if r: out[-1].update(depth_ppm=round(r[0] - mid), error_ppm=round(err), other_moments=len(C)); out[-1]['x'] = (r[1], r[2], err)
    return out

if __name__ == '__main__':
    W = int(os.environ.get('JOBS', 4)); os.environ.setdefault('OMP_NUM_THREADS', '1')
    with Pool(W) as pool: V = [v for o in pool.map(plain, LIGHT) for v in o]; S = pool.map(filtered, LIGHT, chunksize=1)
    S = sorted(S, key=lambda s: s['first']); A, B = [s for s in S if s['sector'] <= SPLIT], [s for s in S if s['sector'] > SPLIT]; M = [v for v in V if v['measured']]; d, e = (np.array([v[k] for v in M], float) for k in ('depth_ppm', 'error_ppm')); w = 1 / e**2; m = (w * d).sum() / w.sum()
    x, y, g = (np.concatenate([q if np.ndim(q) else np.full(len(v['x'][0]), q) for v in M for q in (v['x'][k],)]) for k in (0, 1, 2)); R = dict(hours_from_the_middle_ppm={'%+d' % h: round(float(np.average(y[a], weights=g[a]**-2.))) for h in range(-10, 11) for a in (np.abs(x - h) < .5,) if a.any()})
    for v in V: v.pop('x', None)
    R['without_the_noise_model'] = dict(depth_ppm=round(float(m)), error_ppm=round(float(w.sum()**-.5)), sigma=round(float(m * w.sum()**.5), 1), chi2=round(float((w * (d - m)**2).sum()), 1), degrees_of_freedom=len(d) - 1, dips=V); print(R, flush=True)
    R['first_half_predicts'] = predict(A, B, W); print(R['first_half_predicts'], flush=True); R['second_half_predicts'] = predict(B, A, W); print(R['second_half_predicts'], flush=True); json.dump(R, open(os.path.join(HERE, 'halves.json'), 'w'), indent=1)
