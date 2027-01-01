#!/usr/bin/env python3
"""Refit the 28 orbits, and the ten that joined on two nights only, from the attached CSV files. Needs numpy only. Works offline.

positions.csv holds Rubin's 2025 positions (from the Minor Planet Center) and Rubin's
public alerts, with the place of the telescope at each moment (barycentric, ICRS, au).
Each body moves on a Kepler orbit about the Solar System's centre of mass. Over this
short time the pull of single planets shifts it by far less than the measuring errors.
pictures.csv holds the places measured in older DECam pictures for nine of the 28 and for
the ten.
Prints both tables, the 19 orbits again with the pictures, and the differences
from catalog.csv."""
import csv, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
GM = 0.01720209895 ** 2 * (1 + 1 / 1047.348644 + 1 / 3497.9018 + 1 / 22902.98 + 1 / 19412.26 + 1 / 332946.05 + 1 / 408523.7)
C = 173.144632674          # light, au a day
NIGHT = 0.02               # shared error of one night, arcsec


def kepler(x0, v0, dt):
    """state after dt days (universal variables, vector dt)"""
    r0 = np.linalg.norm(x0); vr = x0 @ v0 / r0; al = 2 / r0 - v0 @ v0 / GM; mu = np.sqrt(GM)
    s = mu * abs(al) * dt
    for _ in range(60):
        z = al * s * s; q = np.sqrt(np.abs(z)) + 1e-30
        c = np.where(z > 1e-6, (1 - np.cos(q)) / q**2, np.where(z < -1e-6, (np.cosh(q) - 1) / q**2, .5 - z / 24))
        d = np.where(z > 1e-6, (q - np.sin(q)) / q**3, np.where(z < -1e-6, (np.sinh(q) - q) / q**3, 1 / 6 - z / 120))
        f = r0 * vr / mu * s**2 * c + (1 - al * r0) * s**3 * d + r0 * s - mu * dt
        g = r0 * vr / mu * s * (1 - z * d) + (1 - al * r0) * s**2 * c + r0
        step = f / g; s = s - step
        if np.max(np.abs(step)) < 1e-13: break
    F = 1 - s**2 * c / r0; G = dt - s**3 * d / mu
    return F[:, None] * x0 + G[:, None] * v0


def sky(p, t, obs):
    x0, v0 = p[:3], p[3:]; lt = np.zeros(len(t))
    for _ in range(4):
        d = kepler(x0, v0, t - lt) - obs; r = np.linalg.norm(d, axis=1); lt = r / C
    return np.degrees(np.arctan2(d[:, 1], d[:, 0])) % 360, np.degrees(np.arcsin(d[:, 2] / r))


def fit(rows, start):
    t = np.array([float(r['jd_tdb']) for r in rows]); t0 = start['epoch']; t = t - t0
    obs = np.array([[float(r['obs_%s_au' % k]) for k in 'xyz'] for r in rows])
    ra, de, er, ed = (np.array([float(r[k]) for r in rows]) for k in ('ra_deg', 'dec_deg', 'err_ra_arcsec', 'err_dec_arcsec'))
    night = np.array([r['source'][0] + str(int(float(r['jd_tdb']) - .7)) for r in rows]); cd = np.cos(np.radians(de)); W = []
    for e in (er, ed):
        V = np.diag(e**2) + NIGHT**2 * (night[:, None] == night); W.append(np.linalg.inv(np.linalg.cholesky(V)))

    def res(p):
        a, d = sky(p, t, obs)
        return np.r_[W[0] @ (((ra - a + 180) % 360 - 180) * cd * 3600), W[1] @ ((de - d) * 3600)]
    p = np.r_[start['x'], start['v']]; h = np.r_[[1e-4] * 3, [1e-7] * 3]; lam = 1e-3; r = res(p)
    for _ in range(80):
        J = np.array([(res(p + k) - res(p - k)) / (2 * k.max()) for k in np.diag(h)]).T * h; N = J.T @ J
        q = p - h * np.linalg.solve(N + lam * np.diag(np.diag(N)), J.T @ r); r2 = res(q)
        if r2 @ r2 < r @ r:
            done = r @ r - r2 @ r2 < 1e-7; p, r, lam = q, r2, lam / 10
            if done and lam < 1e-8: break
        else:
            lam *= 10
            if lam > 1e10: break
    return p, r @ r, np.linalg.inv(N / np.outer(np.sqrt(np.diag(N)), np.sqrt(np.diag(N)))) / np.outer(np.sqrt(np.diag(N)), np.sqrt(np.diag(N))) * np.outer(h, h)


def shape(p):
    x, v = p[:3], p[3:]; r = np.linalg.norm(x); a = 1 / (2 / r - v @ v / GM); hh = np.cross(x, v)
    return a, a * (1 - np.linalg.norm(np.cross(v, hh) / GM - x / r))


def rough(cat, off):
    """a first guess for the fit: the catalogue's orbit, spoiled by `off` (a share of its size)"""
    a, e, i, nd, w, M = (float(cat[k]) for k in ('a_au', 'e', 'i_deg', 'node_deg', 'peri_deg', 'M0_deg')); a *= 1 + off
    i, nd, w, M = np.radians([i, nd, w, M]); E = M
    for _ in range(100): E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    P = np.array([np.cos(w) * np.cos(nd) - np.sin(w) * np.sin(nd) * np.cos(i), np.cos(w) * np.sin(nd) + np.sin(w) * np.cos(nd) * np.cos(i), np.sin(w) * np.sin(i)])
    Q = np.array([-np.sin(w) * np.cos(nd) - np.cos(w) * np.sin(nd) * np.cos(i), -np.sin(w) * np.sin(nd) + np.cos(w) * np.cos(nd) * np.cos(i), np.cos(w) * np.sin(i)])
    b = np.sqrt(1 - e * e); n = np.sqrt(GM / a**3); s = np.radians(23.4392911); R = np.array([[1, 0, 0], [0, np.cos(s), -np.sin(s)], [0, np.sin(s), np.cos(s)]])
    x = a * (np.cos(E) - e) * P + a * b * np.sin(E) * Q; v = a * n / (1 - e * np.cos(E)) * (-np.sin(E) * P + b * np.cos(E) * Q)
    return dict(x=R @ x, v=R @ v, epoch=float(cat['epoch_jd_tdb']))


if __name__ == '__main__':
    pos = list(csv.DictReader(open(os.path.join(HERE, 'positions.csv')))); cat = list(csv.DictReader(open(os.path.join(HERE, 'catalog.csv'))))
    print('Average distance and closest approach in au, about the centre of mass.')
    print('%-12s %-17s %-23s %-7s %-6s %-6s %-14s %-8s %s' % ('body', 'average before', 'average now', 'closest', 'alerts', 'nights', 'held night', 'chance', 'refit here'))
    worst = 0
    for n, c in enumerate(cat):
        if n and c['group'] != cat[n - 1]['group']: print('Ten more, joined to alerts on two nights only:')
        rows = [r for r in pos if r['body'] == c['body']]; best = min((fit(rows, rough(c, o)) for o in (-.03, .03)), key=lambda z: z[1]); a, q = shape(best[0]); d = abs(a - float(c['a_au'])); worst = max(worst, d / a)
        assert sum(r['source'] == 'Rubin alert' for r in rows) == int(c['n_alerts'])
        print('%-12s %-17s %-23s %-7.1f %-6s %-6s %-14s %-8s %.1f, %.1f' % (c['body'], c['a_before_low_au'] + ' to ' + c['a_before_high_au'], '%.1f (%.1f to %.1f)' % tuple(float(c[k]) for k in ('a_au', 'a_low_au', 'a_high_au')), float(c['q_au']), c['n_alerts'], c['n_alert_nights'], ('met, %.2f"' % float(c['held_miss_arcsec'])) if c['held_night'] == 'met' else c['held_night'], c['chance'], a, q))
    print('%d and %d bodies, %d alerts. Largest difference between this refit and the catalogue: %.2f percent of the average distance.' % (sum(c['group'] == 'main 28' for c in cat), sum(c['group'] != 'main 28' for c in cat), sum(int(c['n_alerts']) for c in cat), 100 * worst))

    pic = list(csv.DictReader(open(os.path.join(HERE, 'pictures.csv')))); rng = np.random.default_rng(1); worst = 0
    print('\nWith the places from older pictures (95 percent ranges worked out here):')
    print('%-12s %-7s %-24s %-24s %s' % ('body', 'places', 'average distance', 'closest approach', 'chi square, alerts only and with pictures'))
    for c in cat:
        new = [r for r in pic if r['body'] == c['body']]
        if not new: continue
        old = [r for r in pos if r['body'] == c['body']]; f0 = min((fit(old, rough(c, o)) for o in (-.03, .03)), key=lambda z: z[1]); f1 = fit(old + new, dict(x=f0[0][:3], v=f0[0][3:], epoch=float(c['epoch_jd_tdb'])))
        E = np.array([shape(p) for p in rng.multivariate_normal(f1[0], f1[2], 2000)]); lo, mid, hi = np.percentile(E, [2.5, 50, 97.5], axis=0); d = abs(mid[0] - float(c['a_pictures_au'])) / mid[0]; worst = max(worst, d)
        print('%-12s %-7d %-24s %-24s %.1f for %d, %.1f for %d' % (c['body'], len(new), '%.2f (%.2f to %.2f)' % (mid[0], lo[0], hi[0]), '%.2f (%.2f to %.2f)' % (mid[1], lo[1], hi[1]), f0[1], 2 * len(old) - 6, f1[1], 2 * (len(old) + len(new)) - 6))
    print('Largest difference from the catalogue, with pictures: %.3f percent.' % (100 * worst))

