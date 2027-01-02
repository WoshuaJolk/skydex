"""Which outer periods do the eclipses allow on their own, and which does Gaia allow? Kepler scan with formal errors."""
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from audit import R, f, design, kepler

P = np.exp(np.arange(np.log(60), np.log(1500), .006))
SHAPES = [(e, k / 20) for e in (0, .2, .4, .6) for k in range(20 if e else 1)]


def setup():
    f.setup(R)
    y = (f.obs - f.T - f.cycles / 2 * f.P) * 1440
    al = np.hypot(f.err, .11)
    eclipses = (f.obs, f.errt, design(f.cycles, 2), y, lambda X, Y: [X, Y])
    gaia = (f.tg, al, np.c_[f.D, f.pf], f.y, lambda X, Y: [f.v * X, f.v * Y, f.u * X, f.u * Y])
    return dict(eclipses=eclipses, gaia=gaia)


def chi2(data, P, e, tp):
    t, s, base, y, terms = data
    H = np.column_stack([base, *terms(*kepler(t, P, e, tp))]) / s[:, None]
    q = np.linalg.qr(H)[0]
    z = y / s
    return z @ z - np.sum((q.T @ z)**2)


def scan():
    sets = setup()
    table = pd.DataFrame(dict(period_d=P))
    for name, data in sets.items():
        table[name + '_chi2'] = [min(chi2(data, p, e, 1053 + k * p) for e, k in SHAPES) for p in P]
    return table.round(3), sets


def refine(sets, name, p0):
    """Best chi-square near one trial period, and the eccentricity there."""
    data = sets[name]
    tries = [minimize(lambda x: chi2(data, np.exp(x[0]), x[1], 1053 + x[2] * np.exp(x[0])), [np.log(p0), e, k], method='Nelder-Mead',
                      bounds=[(np.log(p0 * .96), np.log(p0 * 1.04)), (0, .8), (-.3, 1.3)], options=dict(maxfev=400)) for e in (.15, .4) for k in (0, .25, .5, .75)]
    b = min(tries, key=lambda o: o.fun)
    return dict(data=name, trial_period_d=p0, period_d=float(np.exp(b.x[0])), e=float(b.x[1]), chi2=float(b.fun), points=len(data[3]))


if __name__ == '__main__':
    table, sets = scan()
    table.to_csv(R / 'aliases.csv', index=False, lineterminator='\n')
    rows = [refine(sets, n, p) for n in ('eclipses', 'gaia') for p in (422., 201., 132.)]
    pd.DataFrame(rows).to_csv(R / 'alias_minima.csv', index=False, lineterminator='\n')
