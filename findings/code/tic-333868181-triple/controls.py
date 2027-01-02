"""Refit the comparison models. Same priors, noise terms and data as the sampler. Takes a few minutes. Results: controls.json, ltte_scan.csv."""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
from scipy.optimize import minimize
import audit as a
from audit import R, f, IX

FIXED = {'node_u'}
CLOCK = ['jitter_min', 'sector_min', 'split_min', 'depth_jitter']
PREDICT = dict(triple_polished=a.nbody, triple_no_relativity=lambda p: a.nbody(p, False), ltte_only=a.ltte_orbit, linear_clock=a.straight_clock)


def search(job):
    """Simplex search in units of the posterior widths, restarted until it stops improving."""
    name, p, free, width, rounds = job
    f.setup(R)
    k = [IX[x] for x in free]

    def cost(x):
        q = p.copy()
        q[k] = p[k] + x * width[k]
        prior = f.log_prior(q)
        if not np.isfinite(prior):
            return 1e9
        try:
            sky, mids, sep = PREDICT[name](q)
        except (ValueError, f.rebound.Escape, f.rebound.Encounter, f.rebound.Collision):
            return 1e9
        if name != 'linear_clock' and np.max(sep) > 1.2 * (q[0] + q[1]):
            return 1e9
        ct = f.timing_cost(mids, *[q[IX[j]] for j in CLOCK[:3]])[0]
        v = .5 * (ct + f.astro_cost(sky, q)[0]) - f.depth_term(sep, q) - prior
        return v if np.isfinite(v) else 1e9
    x, last = np.zeros(len(k)), np.inf
    for i in range(rounds):
        simplex = np.vstack([x, x + np.diag(np.full(len(k), .7 if i % 2 == 0 else -.4))])
        o = minimize(cost, x, method='Nelder-Mead', options=dict(initial_simplex=simplex, maxfev=250 * len(k), xatol=1e-5, fatol=1e-5, adaptive=True))
        x = o.x
        if last - o.fun < 1e-3:
            break
        last = o.fun
    q = p.copy()
    q[k] = p[k] + x * width[k]
    return name, -o.fun, q


def scan(po):
    f.setup(R)
    return a.timing_scan(po)


def main():
    f.setup(R)
    diag = json.loads((R / 'diagnostics.json').read_text())
    p = a.vector(diag['modes']['0']['MAP'])
    d = pd.concat([pd.read_csv(R / f'draws{i}.csv') for i in range(2)])
    width = np.array([(d[k].quantile(.84) - d[k].quantile(.16)) / 2 for k in f.names])
    free = [k for k in f.names if k not in FIXED]
    jobs = [('triple_polished', p, free, width, 3), ('triple_no_relativity', p, free, width, 3)]
    loose = p.copy()
    for k, v in zip(CLOCK[:3], (2., 1., 1.)):
        loose[IX[k]] = v
    wide = width.copy()
    wide[[IX[k] for k in CLOCK[:3]]] = .5
    wide[IX['lnP_out']] = .05
    wide[[IX['sqe_cosw'], IX['sqe_sinw']]] = .05
    jobs.append(('linear_clock', loose, CLOCK, wide, 8))
    # The light-travel-time model moves far from the best triple, so it gets several outer periods and mass scales.
    for lp in np.log([1600., 2100., 2510., 3200., 4500.]):
        for c in (.25, .8):
            q = loose.copy()
            q[IX['lnP_out']], q[IX['M_C']] = lp, c
            q[IX['photo_amp']] = c / (q[0] + q[1] + c) - .01
            jobs.append(('ltte_only', q, free, wide, 25))
    best = {}
    with ProcessPoolExecutor(6) as pool:
        for name, value, q in pool.map(search, jobs):
            print(name, round(value, 3), {k: round(float(x), 4) for k, x in zip(f.names, q)}, flush=True)
            if name not in best or value > best[name][0]:
                best[name] = (value, q)
        table = pd.concat(pool.map(scan, np.array_split(np.exp(np.linspace(np.log(300), np.log(12000), 360)), 24)), ignore_index=True)
    table.to_csv(R / 'ltte_scan.csv', index=False, lineterminator='\n')
    print(table.loc[[table.chi2_one_period.idxmin(), table.chi2_two_periods.idxmin()]])
    file = R / 'controls.json'
    data = json.loads(file.read_text())
    data.update({k: dict(zip(f.names, map(float, q))) for k, (_, q) in best.items()})
    file.write_text(json.dumps(data, indent=2) + '\n', newline='\n')


if __name__ == '__main__':
    sys.dont_write_bytecode = True
    main()
