"""Does (6562) Takoyaki fade when the frozen orbit says it should?
Reads readings.csv (measurements the orbit fit never used, with the Sun and Earth directions for each) and
compares them with two dark spheres eclipsing each other. Tries every clock shift round the 31.19 h lap.
Needs numpy only. Usage: python3 check_dips.py"""
import csv, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
# Orbit fixed before these readings were opened: companion/primary radius, separation (primary radii),
# pole longitude and latitude (deg, ecliptic), lap (h), reference time (JD, asteroid frame)
R, A, LAM, BET, P, T0 = 0.4685143, 4.1949259, 45.6947634, 85.7565175, 31.1914093, 2459699.5938519
N = 600
i = np.arange(N) + .5
z = 1 - 2 * i / N
f = np.pi * (1 + 5 ** .5) * i
SPH = np.column_stack([np.sqrt(1 - z * z) * np.cos(f), np.sqrt(1 - z * z) * np.sin(f), z])


def fading(t, S, O):
    """magnitudes lost at time t; S and O point from the asteroid to the Sun and to Earth"""
    l, b = np.radians([LAM, BET])
    u = np.array([-np.sin(l), np.cos(l), 0.])
    v = np.cross([np.cos(b) * np.cos(l), np.cos(b) * np.sin(l), np.sin(b)], u)
    th = 2 * np.pi * (t - T0) * 24 / P
    C = A * (np.cos(th)[:, None] * u + np.sin(th)[:, None] * v)
    sep = lambda D: np.linalg.norm(C - (C * D).sum(1)[:, None] * D, axis=1)
    out = np.zeros(len(t))
    near = np.where((sep(S) < 1 + R) | (sep(O) < 1 + R))[0]
    if not len(near):
        return out
    s, o, c = S[near], O[near], C[near]
    mu0, mu = SPH @ s.T, SPH @ o.T
    W = np.where((mu0 > 0) & (mu > 0), mu0 * mu / np.maximum(mu0 + mu, 1e-9), 0)
    total = seen = 0
    for size, sign, blocker in ((1., 1., R), (R, -1., 1.)):
        hid = np.zeros(W.shape, bool)
        pc = sign * (SPH @ c.T)
        for D, m in ((s, mu0), (o, mu)):
            along = sign * (c * D).sum(1) - size * m
            hid |= (along > 0) & ((c ** 2).sum(1) - 2 * size * pc + size ** 2 - along ** 2 < blocker ** 2)
        total = total + size ** 2 * W.sum(0)
        seen = seen + size ** 2 * np.where(hid, 0, W).sum(0)
    out[near] = -2.5 * np.log10(np.maximum(seen / total, 1e-3))
    return out


def fit(y, g, e):
    """robust strength of the predicted dips (1 = as predicted, 0 = none), its error, and the misfit"""
    keep = np.ones(len(y), bool)
    for _ in range(8):
        X = np.column_stack([np.ones(len(y)), g]) / e[:, None]
        c = np.linalg.lstsq(X[keep], (y / e)[keep], rcond=None)[0]
        res = y / e - X @ c
        keep = abs(res) < 3.46
    cov = np.linalg.pinv(X[keep].T @ X[keep])
    return c[1], cov[1, 1] ** .5 * max(1, res[keep].std())


def misfit(y, g, e):
    r = y - g
    for _ in range(4):
        r = r - np.median(r)
    return np.minimum((r / e) ** 2, 12).sum()


if __name__ == '__main__':
    rows = list(csv.DictReader(open(os.path.join(HERE, 'readings.csv'))))
    col = lambda k: np.array([float(r[k]) for r in rows])
    t = col('JD') - col('light_time_d')
    y, e = col('fading_mag'), col('scatter_mag')
    S = np.column_stack([col(k) for k in ('sun_x', 'sun_y', 'sun_z')])
    O = np.column_stack([col(k) for k in ('earth_x', 'earth_y', 'earth_z')])
    grp = np.array([r['group'] for r in rows])
    shifts = np.arange(-15.4, 15.41, .2)
    print('%-22s %8s %8s %18s %12s %s' % ('group', 'readings', 'in dips', 'strength', 'best shift', 'other phases as good'))
    G = {x: fading(t - x / 24, S, O) for x in shifts}
    g0 = fading(t, S, O)
    for name in list(dict.fromkeys(grp)) + ['all']:
        k = (grp == name) | (name == 'all')
        b, be = fit(y[k], g0[k], e[k])
        m = np.array([misfit(y[k], G[x][k], e[k]) for x in shifts])
        far = abs(shifts) > 1
        near = m[~far].min()
        print('%-22s %8d %8d %9.2f +/- %.2f %10.1f h %d of %d' % (name, k.sum(), (g0[k] > .05).sum(), b, be, shifts[m.argmin()], (m[far] <= near).sum(), far.sum()))
