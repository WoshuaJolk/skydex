#!/usr/bin/env python3
"""HD 221402: do the dips keep one steady clock? The middle of every dip is measured on its own, as in analyze.py. Its error does not come from the fit but from trials: the same dip is
added to the light of the same sector at moments without a dip (every 6 hours), and its time is measured in the same way. Then one steady clock is fitted to the real dips and to 20,000
sets of errors drawn from these trials. This shows how often chance alone spoils the clock as much.
usage: python3 times.py   (after analyze.py; a few minutes, most of it for the noise fits; writes times.json)"""
import json, os
from multiprocessing import Pool
import numpy as np
from analyze import HERE, SHAPE, SIZE, amplitude, filtered, sectors, single_times, transit, windows

FREE, STEP, DRAWS, SPLIT = 1.2, .25, 20000, 60               # days kept free around the real dips; days between trials; random sets; first sector of the newer half
R = json.load(open(os.path.join(HERE, 'results.json'))); P, T = R['period_d'][0], R['mid_time_bjd_tdb'][0] - 2457000
shape = lambda v: transit(v, P, SHAPE, .3, SIZE)

def trials(job):
    """Times (minutes late) of planted dips in one sector, and the errors that the fit gives them."""
    s, A = job; v = []
    for a in np.arange(FREE, P - FREE, STEP): v += [(w['minutes_late'], w['error_minutes']) for w in single_times([(x, y + A * shape(x), I, n, q) for x, y, I, n, q in windows([s], P, T + a)], P, T + a)]
    return s['sector'], [w for w in v if np.isfinite(w).all()]                               # a planted dip that can slide into a gap of the data has no clear time and is left out

def clock(n, l, e, keep=None):
    """Steady clock through the times l (one row per set) with errors e: its values at all dips, and chi2 of the dips used."""
    k = np.ones(len(n), bool) if keep is None else keep; M = np.column_stack([np.ones(len(n)), n]) ; W = M[k] / e[k, None]; c = np.linalg.pinv(W) @ (l[:, k] / e[k]).T; f = (M @ c).T; return f, (((l - f) / e)[:, k]**2).sum(1)

def main(S=None):
    if S is None:
        with Pool() as pool: S = pool.map(filtered, [('light_curve.csv', s) for s in sectors('light_curve.csv')], chunksize=1)
    E = windows(S, P, T); N, D = amplitude(E, shape); real = single_times(E, P, T)
    with Pool(int(os.environ.get('JOBS', 4))) as pool: V = dict(pool.map(trials, [(s, N / D) for s in S], chunksize=1))
    evaluate(real, {k: np.array(v) for k, v in V.items() if len(v)})

def evaluate(real, V):
    half = lambda x: float(np.diff(np.percentile(x, [16, 84]))[0] / 2)
    n = np.array([w['cycle'] for w in real], float); sec = np.array([w['sector'] for w in real]); l = np.array([[w['minutes_late'] for w in real]]); e = np.array([half(V[s][:, 0]) for s in sec]); g = np.random.default_rng(1)
    X = np.column_stack([g.choice(V[s][:, 0] - np.median(V[s][:, 0]), DRAWS) for s in sec]); old = sec < SPLIT; out = {}
    f, c = clock(n, l, e); F, C = clock(n, X, e); out['one_clock'] = dict(chi2=round(float(c[0]), 1), degrees_of_freedom=len(n) - 2, chance_of_a_worse_fit=round(float((C >= c[0]).mean()), 4))
    (fo, co), (fn, cn), (Fo, Co), (Fn, Cn) = clock(n, l, e, old), clock(n, l, e, ~old), clock(n, X, e, old), clock(n, X, e, ~old)
    out['two_clocks_instead_of_one'] = dict(chi2_gain=round(float(c[0] - co[0] - cn[0]), 1), chance_of_a_larger_gain=round(float((C - Co - Cn >= c[0] - co[0] - cn[0]).mean()), 4))
    for name, k, a, A in (('older_dips_predict_the_newer', ~old, fo, Fo), ('newer_dips_predict_the_older', old, fn, Fn)): out[name] = [dict(sector=int(s), cycle=int(m), predicted_minus_best_clock_minutes=round(float(x)), error_minutes=round(half(y))) for s, m, x, y in zip(sec[k], n[k], (a - f)[0][k], (A - F).T[k])]
    out['dips'] = [dict(sector=int(w['sector']), cycle=w['cycle'], mid_btjd=w['mid_btjd'], minutes_late=w['minutes_late'], error_minutes_from_trials=round(float(a), 1), error_minutes_of_the_fit=w['error_minutes'], minutes_from_the_best_clock=round(float(w['minutes_late'] - b), 1), share_of_trials_further_off=round(float((np.abs(V[w['sector']][:, 0] - np.median(V[w['sector']][:, 0])) >= abs(w['minutes_late'] - b)).mean()), 3)) for w, a, b in zip(real, e, f[0])]
    out['trials'] = {str(k): dict(planted=len(v), middle_minutes=round(float(np.median(v[:, 0])), 1), error_minutes=round(half(v[:, 0]), 1), error_minutes_of_the_fit=round(float(np.median(v[:, 1])), 1)) for k, v in V.items()}
    json.dump(out, open(os.path.join(HERE, 'times.json'), 'w'), indent=1); [print(k, v) for k, v in out.items() if k != 'dips']; [print(v) for v in out['dips']]

if __name__ == '__main__': main()
