"""Best single fit of the Mode 0 orbit to TESS, Gaia and the 1995-2005 minima together. No sampling, no error bars. Writes anchored.json."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import least_squares, minimize
from audit import R, f, minima, old_minima, old_lnL, sky_lnL

FREE = [i for i in range(19) if i not in (15, 16, 17)]
SCALE = np.array([.1, .1, .05, .01, 1, .03, 1, 1, 3, 3, 20, 5, 1e-6, .5, .01, 1, 1, 1, 2e-10])


def load():
    f.setup(R)
    d = json.loads((R / 'diagnostics.json').read_text())['modes']['0']['MAP']
    o = old_minima()
    return np.array([d[k] for k in f.names]), o[o.used == 1]


def residuals(x, p0, o):
    p = p0.copy()
    p[FREE] += (x - 1) * SCALE[FREE]
    try:
        sky, m, _ = f.orbit(p)
    except ValueError:
        return np.full(361 + 128 + 6 + len(o), 1e3)
    w = 1 / np.hypot(f.errt, p[15])
    r = (f.obs - m) * 1440 * w
    for k in range(4):
        q = f.sector == k
        n = np.linalg.norm(w[q])
        u = w[q] / n
        r[q] += (1 / np.sqrt(1 + (p[16] * n)**2) - 1) * (u @ r[q]) * u
    v = 1 / np.hypot(f.err, p[17])
    al = sky_lnL(np.c_[f.D, f.pf + sky], p[17])[1] * v
    a, b, c = p[:3]
    prior = [(a - .74) / .18, (b - .43) / .18, p[14] / 5, p[18] / 1e-8, (p[3] - c**4 / (a**4 + b**4 + c**4)) / .16, 1e3 * max(0, abs(p[11] - 90) - 12.9)]
    return np.r_[r, al, prior, (o.btjd_tdb.values - minima(p, o.halfcycle.values)[0]) * 1440 / o.err_min.values]


def total(p, o):
    return f.posterior(p) + old_lnL((o.btjd_tdb.values - minima(p, o.halfcycle.values)[0]) * 1440, o.err_min.values)


def run(seed):
    p, o = load()
    p[15], p[16], p[17], p[18] = .005, 1., .11, 1.6e-10
    p[12] += 1.1e-6
    x0 = 1 + np.random.default_rng(seed).normal(0, .5, len(FREE)) * (np.array(FREE) < 12)
    for _ in range(2):
        s = least_squares(residuals, x0, args=(p, o), x_scale='jac', diff_step=1e-4, max_nfev=9)
        p[FREE] += (s.x - 1) * SCALE[FREE]
        x0 = np.ones(len(FREE))

        def noise(z):
            q = p.copy()
            q[15:18] = np.abs(z)
            return -f.posterior(q) if np.isfinite(f.posterior(q)) else 1e9
        z = minimize(noise, p[15:18], method='Nelder-Mead', options=dict(maxfev=70, xatol=1e-3, fatol=1e-3)).x
        p[15:18] = np.abs(z)
    return total(p, o), p


if __name__ == '__main__':
    with ProcessPoolExecutor(4) as pool:
        out = list(pool.map(run, range(4)))
    for v, p in out:
        print(round(v, 3), dict(zip(f.names, np.round(p, 5))), p[18])
    best = max(out, key=lambda x: x[0])[1]
    (R / 'anchored.json').write_text(json.dumps(dict(zip(f.names, best.tolist())), indent=2) + '\n', newline='\n')
