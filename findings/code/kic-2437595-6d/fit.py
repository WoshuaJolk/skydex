"""fit.py : a planet crossing a limb-darkened star, fitted to the light 11 hours around every dip (light_curve_1.csv to light_curve_4.csv), for the two stars that could lose the light: KIC 2437595 and the cluster member 2.5 arcsec away (which gives 0.302 of its light). Needs numpy only.
Star densities follow from size and mass (1.23 +- 0.28 solar radii and 1.0 solar mass; 0.85 +- 0.06 and 0.85). Limb darkening 0.42 and 0.22 is assumed. Half-hour exposures are averaged. Errors are enlarged by the 1.36 found in analyze.py."""
import os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); P0, T0, F = 5.71162, 131.440, 1.36; E_ = np.sin(.5 * np.pi * np.arange(65) / 64)
def overlap(R, p, z):
    R, p, z = np.broadcast_arrays(R, p, z); A = np.zeros(R.shape); i = z <= np.abs(R - p); A[i] = np.pi * np.minimum(R[i], p[i])**2; j = ~i & (z < R + p); r, q, d = R[j], p[j], z[j]
    A[j] = r**2 * np.arccos(np.clip((d**2 + r**2 - q**2) / (2 * d * r), -1, 1)) + q**2 * np.arccos(np.clip((d**2 + q**2 - r**2) / (2 * d * q), -1, 1)) - .5 * np.sqrt(np.clip((-d + r + q) * (d + r - q) * (d - r + q) * (d + r + q), 0, None)); return A
def loss(hours, k, a, b, u=.42, w=.22):
    """light lost at these hours from mid-transit; k radius ratio, a orbit in star radii, b impact parameter"""
    m = np.sqrt(np.clip(1 - E_**2, 0, 1)); G = m**2 - u * (m**2 - 2 * m**3 / 3) - w * (m**2 - 4 * m**3 / 3 + m**4 / 2); I = (G[:-1] - G[1:]) / (E_[1:]**2 - E_[:-1]**2); f = 2 * np.pi * hours / 24 / P0; z = np.maximum(np.hypot(a * np.sin(f), b * np.cos(f)), 1e-6)
    return np.diff(overlap(E_[None], np.float64(k), z[:, None]), axis=1) @ I / np.pi / (1 - u / 3 - w / 6)
D = np.concatenate([np.genfromtxt(os.path.join(HERE, 'light_curve_%d.csv' % k), delimiter=',', names=True) for k in (1, 2, 3, 4)]); t, y, e = D['bjd_tdb_minus_2454833'], D['relative_flux'], D['error'] * F
N, H, Y, W = [], [], [], []
for n in range(int((t[-1] - T0) / P0) + 1):
    c = T0 + n * P0; u, v = np.searchsorted(t, (c - .46, c + .46)); h, f = t[u:v] - c, y[u:v]; o = np.abs(h) > .10
    if min((o & (h < 0)).sum(), (o & (h > 0)).sum()) >= 6: N.append(np.full(len(h), n)); H.append(h * 24); Y.append(np.polyval(np.polyfit(h[o], f[o], 1), h) - f); W.append(e[u:v]**-2.)
N, H, Y, W = map(np.concatenate, (N, H, Y, W)); g = np.arange(-12.25, 12.26, .05); ex = np.arange(-4.5, 4.6) * .049; edges = np.arange(-11, 11.01, .25); j = np.digitize(H, edges) - 1; ok = (j >= 0) & (j < len(edges) - 1); w = np.bincount(j[ok], W[ok], len(edges) - 1); d = np.bincount(j[ok], (W * Y)[ok], len(edges) - 1) / w; x = np.bincount(j[ok], (W * H)[ok], len(edges) - 1) / w; out = {}
curve = lambda k, a, b: np.mean([loss(g + s, k, a, b) for s in ex], 0)
for name, R, sR, M, share in (('KIC 2437595', 1.23, .28, 1., 1.), ('cluster member at 2.5 arcsec', .85, .06, .85, .302)):
    S = []
    for b in np.arange(0, .96, .08):
        for r in np.linspace(R - 1.2 * sR, R + 1.6 * sR, 6):
            a = (6.674e-8 * 1.411 * M / r**3 * (P0 * 86400)**2 / 3 / np.pi)**(1 / 3)
            for k in np.linspace(.02, .06, 17) if share == 1 else np.linspace(.05, .11, 25): m = np.interp(x, g, curve(k, a, b)) * share; z = np.average(d - m, weights=w); S.append(((w * (d - m - z)**2).sum() + ((r - R) / sR)**2, k, b, k * r * 109.1, a, r))
    S = np.array(S); p = np.exp(-.5 * (S[:, 0] - S[:, 0].min())); p /= p.sum(); q = lambda c: [round(float(v), 4) for v in (lambda o: np.interp([.5, .16, .84], np.cumsum(p[o]), S[o, c]))(np.argsort(S[:, c]))]; B = S[S[:, 0].argmin()]
    out[name] = dict(best_chi2='%.1f for %d points' % (B[0], len(d)), no_dip_chi2=round(float((w * (d - np.average(d, weights=w))**2).sum()), 1), middle_low_high=dict(radius_ratio=q(1), impact_parameter=q(2), radius_in_earth_radii=q(3), orbit_in_star_radii=q(4)))
    if share == 1:      # clock: the best shape is moved in time and period
        m0 = curve(B[1], B[4], B[2]); mid = round((900 - T0) / P0); dt = np.arange(-.6, .601, .04); dp = np.arange(-1.2e-4, 1.21e-4, 8e-6); C = np.array([[(W * (Y - np.interp(H - s - q_ * 24 * (N - mid), g, m0))**2).sum() for s in dt] for q_ in dp]); p = np.exp(-.5 * (C - C.min())); p /= p.sum(); a, c = (p.sum(0) * dt).sum(), (p.sum(1) * dp).sum()
        out['clock'] = dict(period_days=[round(P0 + float(c), 6), round(float(((p.sum(1) * (dp - c)**2).sum())**.5), 6)], mid_dip_bjd_tdb=[round(2454833 + T0 + mid * (P0) + float(a) / 24, 4), round(float(((p.sum(0) * (dt - a)**2).sum())**.5) / 24, 4)])
json.dump(out, open(os.path.join(HERE, 'fit.json'), 'w'), indent=1); print(json.dumps(out))
