"""Do the eclipse times of an OGLE pair follow the long orbit that Gaia DR4 lists for it?
usage: uv run --with numpy,scipy python third_star.py [star]   (default OGLE-BLG-ECL-315905; reads list.csv, results_new.json, gaia_orbits.csv; downloads the light curve as depth_test.py does)
If the pair circles a third star, its eclipses come early and late by the light time across that circle. Gaia gives period, phase, shape and size of the circle; the size holds if the third star is dark, and is too small if it shines.
Model of each eclipse: one symmetric shape, a free depth for every calendar year, a clock running at its own constant rate, plus k x Gaia's light time (k = 0: no third star; k = 1: as predicted). The two eclipses share only k.
The sign of k is not known beforehand: positions on the sky do not tell which side of the circle is nearer to us.
Control: the same with 48 other orbits (12 periods, 4 phases each)."""
import csv, json, sys
import numpy as np
from scipy.optimize import least_squares
from depth_test import download, year
wrap = lambda x: x - np.round(x)


def light_time(t, P, Tp, e, w, inc, a_au):
    """days; t = HJD - 2450000; Tp in days from 2017.5, w and inc in degrees"""
    M = 2 * np.pi * (((t - 7936.875 - Tp) / P) % 1); E = M + e * np.sin(M)
    for _ in range(40): E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    return a_au * 499.005 / 86400 * np.sin(np.radians(inc)) * (1 - e * np.cos(E)) * np.sin(nu + np.radians(w))


def shape(z, w, f):
    z = np.abs(z) / w; return np.where(z < f, 1, np.where(z < 1, .5 + .5 * np.cos(np.pi * (z - f) / (1 - f)), 0))


class Dip:
    """points near one eclipse and its model; numbers: width, flat share, clock offset and rate (0.01 d, per 10 years), depth of every year"""
    def __init__(s, t, D, e, yr, P, c, hw):
        i = (np.abs(wrap(t / P - c)) < 1.9 * hw) & np.isfinite(D); s.t, s.D, s.e, s.P, s.c, s.hw = t[i], D[i], e[i], P, c, hw; s.years, s.b = np.unique(np.floor(yr[i]), return_inverse=True); s.u = (s.t - 6500) / 3652.5
        s.p0 = [1.3, .2, 0, 0] + [max(np.percentile(s.D[s.b == j], 90), .01) for j in range(len(s.years))]

    def res(s, p, shift):
        d = p[4:][s.b]; z = wrap((s.t - .01 * (p[2] + p[3] * s.u) - shift) / s.P - s.c); return (s.D - d * shape(z, abs(p[0]) * s.hw, np.clip(p[1], 0, .95))) / np.hypot(s.e, .03 * d)


def fit(dips, orbit):
    """k, its error and the gain in chi-square over k = 0 (errors beyond 3 damped)"""
    n = np.cumsum([0] + [len(d.p0) for d in dips]); L = [light_time(d.t, *orbit) for d in dips]; kw = dict(loss='huber', f_scale=3., x_scale='jac', max_nfev=300)
    f = lambda p: np.concatenate([d.res(p[a:b], p[-1] * l) for d, a, b, l in zip(dips, n, n[1:], L)])
    Z = [min((least_squares(d.res, [w, *d.p0[1:]], args=(0,), **kw) for w in (1., 1.3, 1.6)), key=lambda q: q.cost) for d in dips]; x0, c0 = np.concatenate([z.x for z in Z]), sum(z.cost for z in Z)      # without a third star the eclipses are independent
    y = min((least_squares(f, np.r_[x0, k0], **kw) for k0 in (-1, .1, 1)), key=lambda q: q.cost); N = len(y.fun); red = 2 * y.cost / (N - len(y.x))
    return y.x[-1], np.sqrt(np.linalg.pinv(y.jac.T @ y.jac)[-1, -1] * max(red, 1)), 2 * (c0 - y.cost), red


if __name__ == '__main__':
    star = sys.argv[1] if len(sys.argv) > 1 else 'OGLE-BLG-ECL-315905'; reg, num = ('blg' if '-BLG-' in star else 'gd'), int(star[-6:]); P = next(float(r['period_d']) for r in csv.DictReader(open('list.csv')) if r['star'] == star)
    G = next(r for r in csv.DictReader(open('gaia_orbits.csv')) if r['star'] == star); g = [float(G[k]) for k in ('gaia_period_d', 'periastron_days_from_2017.5', 'eccentricity', 'argument_of_periastron_deg', 'inclination_deg')] + [float(G['semi_major_axis_mas']) / float(G['parallax_mas'])]
    R = json.load(open('results_new.json'))[f'{reg}:{num}']; hw = min(R['hw_h']) / 24 / P; t, m, cam = download(star); yr = year(t); out = np.minimum(*[np.abs(wrap(t / P - c)) for c in R['centre']]) > 1.9 * hw; D = np.full(len(t), np.nan); e = D.copy(); s = np.floor(yr) * 10 + cam
    for q in np.unique(s):
        i = s == q; j = i & out
        if j.sum() > 7: D[i] = 1 - 10 ** (-.4 * (m[i] - np.median(m[j]))); e[i] = max(1.4826 * np.median(np.abs(D[j])), .003)
    dips = [Dip(t, D, e, yr, P, c, hw) for c in R['centre']]; lt = light_time(t, *g)
    print(f"{star}: Gaia orbit {g[0]:.0f} days, eclipses should shift by up to +-{86400 * np.ptp(lt) / 2:.0f} s; points near the two eclipses: {len(dips[0].t)} and {len(dips[1].t)}")
    for name, d in (('both eclipses', dips), ('main eclipse only', dips[:1]), ('other eclipse only', dips[1:])): k, er, gain, red = fit(d, g); print(f'  {name}: k = {k:.2f} +- {er:.2f}, gain in chi-square {gain:.1f} (chi-square per point {red:.2f})')
    C = [(fit(dips, (p, 0, 0, w, 90, g[5]))[2], p, w) for p in np.round(np.geomspace(.45, 2.6, 12) * g[0]) if abs(p / g[0] - 1) > .12 for w in (0, 45, 90, 135)]
    print(f'  control, {len(C)} other orbits: largest gains ' + ', '.join(f'{a:.1f} ({p:.0f} d)' for a, p, w in sorted(C, reverse=True)[:4]))
