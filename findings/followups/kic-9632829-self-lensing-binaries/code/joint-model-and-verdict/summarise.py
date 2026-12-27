#!/usr/bin/env python3
"""Summary of the joint_model.py draws: posterior table, convergence, derived quantities, checks and the curves for make_figure.py.
Usage: python3 summarise.py DATA_DIR      Writes joint_results.json."""
import json, sys, glob
import numpy as np
import joint_model as J
from numpyro.diagnostics import effective_sample_size, split_gelman_rubin
jax, jnp, D = J.jax, J.jnp, J.D
q = lambda x, p=(16, 50, 84): [float(v) for v in np.percentile(np.asarray(x), p)]
data = J.load(); R = {'runs': {}, 'plot': {}}

def derived(L, p):
    d = J.DARK.derived(p) if L.dark else J.WD.derived(p); pos = lambda t: (J.DARK if L.dark else J.orbit_model).positions(t, p, d)
    def sep(t): a, b = pos(t); return jnp.sum((a[:2] - b[:2])**2)
    c = jnp.asarray(J.TREF)
    for _ in range(6): g = jax.grad(sep)(c); c = c - jnp.clip(g / jax.grad(jax.grad(sep))(c), -.2, .2)
    o = dict(e=d['e'], a_au=d['a_au'], K_kms=d['K_kms'], photocentre_mas=d['photocenter_mas'], impact=jnp.sqrt(sep(c)) / (p['r1'] * J.core.RSUN_AU), pulse_ppm=1e6 * (L.curve(c, p) - 1), mid_time_bkjd=c - 34 * p['period'], inclination_deg=jnp.degrees(jnp.arccos(p['cosi'])),
             logg1=4.438 + jnp.log10(p['m1'] / p['r1']**2), einstein_radius_rsun=jnp.sqrt(J.core._LENS_COEFF * p['m2'] * d['a_au']) , distance_kpc=1 / p['parallax'], ellipsoidal_ppm=1.3e6 * p['m2'] / p['m1'] * (p['r1'] * J.core.RSUN_AU / d['a_au'])**3 * (1 - p['cosi']**2))
    if not L.dark: o.update(rwd=d['rwd_solar'], logg2=d['logg_wd'], eclipse_ppm=d['secondary_depth_ppm'], shadow_ppm=1e6 * (d['rwd_solar'] / p['r1'])**2)
    return o
# cooling age on the tracks that give the white dwarf its radius (Bedard et al. 2020, thick H), as in the paper
tracks = [(int(f.split('seq_')[1][:3]) / 100, np.array([[float(x) for x in l.split()] for l in open(f).read().splitlines()[5::3]])) for f in sorted(glob.glob(J.CODE + 'data/raw/*/seq_*_thick.txt'))]
def cooling(m, t):
    mm = np.array([a for a, _ in tracks]); v = np.array([np.interp(np.log(t), np.log(r[r[:, 4] > 0][::-1, 1]), np.log(r[r[:, 4] > 0][::-1, 4])) for _, r in tracks]); hi = np.clip(np.searchsorted(mm, m, side='right'), 1, len(mm) - 1); w = (m - mm[hi - 1]) / (mm[hi] - mm[hi - 1]); j = np.arange(len(m))
    return np.exp((1 - w) * v[hi - 1, j] + w * v[hi, j]) / 1e9
KEEP = 'period mid_time_bkjd m1 r1 m2 t2 parallax gamma K_kms e h k inclination_deg impact a_au photocentre_mas pulse_ppm einstein_radius_rsun eclipse_ppm rwd cooling_gyr distance_kpc log_phot_jitter log_red_amp log_red_tau log_astrom_white log_astrom_transit'.split(); SHORT = 'm1 r1 m2 t2 K_kms e h eclipse_ppm rwd cooling_gyr'.split()
draws = {}
for name in [*J.RUNS, *J.WHITE]:
    fs = f'{D}/draws/{name}.npz'
    if not J.os.path.exists(fs): continue
    x = dict(np.load(fs)); L = J.make(name, data); ks = L.tr.keys + ['lambda0']; p = {k: x[k].ravel() for k in ks}; m = p['m2']
    g = jax.jit(jax.vmap(lambda y: derived(L, y))); parts = [g({k: jnp.asarray(v[i:i + 1000]) for k, v in p.items()}) for i in range(0, len(m), 1000)]; dv = {k: np.concatenate([np.asarray(o[k]) for o in parts]) for k in parts[0]}
    if not L.dark: dv['cooling_gyr'] = cooling(m, p['t2'])
    draws[name] = {**p, **dv}; r = dict(q={k: q(v) for k, v in draws[name].items() if k in (KEEP if name in ('dark', 'dark_tight') else SHORT)}, m2_95=q(m, (2.5, 97.5)), prob_m2=dict(above_1p17=float((m > 1.17).mean()), above_1p37=float((m > 1.37).mean()), above_1p04=float((m > 1.04).mean())), e_95=float(np.percentile(dv['e'], 95)), corr_m1_m2=float(np.corrcoef(p['m1'], m)[0, 1]), corr_r1_m2=float(np.corrcoef(p['r1'], m)[0, 1]), draws=len(m))
    if L.dark:
        z = x['z']; n = np.asarray(effective_sample_size(z)); r.update(chains=len(z), rhat_max=float(np.max(split_gelman_rubin(z))), rhat_m2=float(split_gelman_rubin(x['m2'])), ess_min=float(n.min()), ess_min_of=L.tr.keys[int(n.argmin())], ess_m2=float(effective_sample_size(x['m2'])), divergences=int(x['nuts_diverging'].sum()), depth_hits=int((x['nuts_num_steps'] >= 1023).sum()), negative_cosi=float(x['lnl_negative_cosi'].mean()))
    else: r.update(effective=float(x['effective']), effective_parents=float(x['effective_parents']), t2_90_95=q(p['t2'], (90, 95)), eclipse_95=float(np.percentile(dv['eclipse_ppm'], 95)), cooling_5=float(np.percentile(dv['cooling_gyr'], 5)))
    R['runs'][name] = r; R['plot'][f'm2_{name}'] = [int(v) for v in np.histogram(m, np.arange(.6, 2.601, .04))[0]]

# ---------------------------------------------------------------- folded data and model curves of the adopted run, for the figure
MAIN = 'dark_tight'; L = J.make(MAIN, data); p = draws[MAIN]; n = len(p['m2']); med = {k: jnp.asarray(np.median(p[k])) for k in L.tr.keys + ['lambda0']}; rng = np.random.default_rng(1)
some = [{k: jnp.asarray(p[k][i]) for k in L.tr.keys + ['lambda0']} for i in rng.choice(n, 200, replace=False)]; T = float(np.median(p['mid_time_bkjd'])); P = float(med['period'])
band = lambda f: (lambda g: [[round(float(v), 4 if abs(v) < 1 else 1) for v in x] for x in np.percentile(np.array([np.asarray(g(s)) for s in some]), [16, 50, 84], axis=0)])(jax.jit(f))
model = np.asarray(L.light(med)); jt, am, ta = (float(np.exp(med[k])) for k in ('log_phot_jitter', 'log_red_amp', 'log_red_tau')); X = {'primary': [], 'secondary': []}
for i, e in enumerate(L.data['phot']):                                  # subtract each event's quadratic baseline (generalised least squares, same noise model)
    t = e['time']; m = model[i, :len(t)]; x = t - e['center']; C = np.diag(e['error']**2 + jt**2) + am**2 * np.exp(-abs(t[:, None] - t[None]) / ta); B = .02 * m[:, None] * np.stack([x**0, x, x * x], 1); Ci = np.linalg.inv(C); c = np.linalg.solve(np.eye(3) + B.T @ Ci @ B, B.T @ Ci @ (1 + e['flux'] - m))
    ph = (t - T - (P / 2 if e['kind'] == 'secondary' else 0) + P / 2) % P - P / 2; X[e['kind']].append(np.stack([ph * 24, 1e6 * (1 + e['flux'] - m - B @ c + m - 1)]))
for k in X:
    a = np.concatenate(X[k], 1); b = np.arange(-16, 16.01, 1.); i = np.digitize(a[0], b) - 1; R['plot'][k] = [[round(float((b[j] + b[j + 1]) / 2), 3), round(float(a[1][i == j].mean()), 1), round(float(a[1][i == j].std(ddof=1) / (i == j).sum()**.5), 1)] for j in range(len(b) - 1)]
g = np.arange(-6, 6.01, .25); tt = jnp.asarray(g / 24)
curve = lambda s, off: 1e6 * (L.curve(J.TREF + tt + off * s['period'] + (T + 34 * P - J.TREF), s) - 1)
R['plot']['grid_h'] = [float(v) for v in g]; R['plot']['primary_model'] = band(lambda s: curve(s, 0.))
WDR = J.make('wd_tight', data); pw = {**{k: jnp.asarray(np.median(draws['wd_tight'][k])) for k in WDR.tr.keys}, 'h': jnp.asarray(0.), 'k': jnp.asarray(0.), 'lambda0': jnp.asarray(np.pi / 2)}
R['plot']['eclipse_if'] = {str(t): [round(float(v), 1) for v in 1e6 * WDR.eclipse({**pw, 't2': jnp.asarray(float(t))}, tt)] for t in (8000, 12000, 16000)}   # eclipse of a white dwarf this hot, circular orbit
# velocities: visits stacked in phase bins about the median model; positions: displacement along the orbit's line on the sky in phase bins
f = np.arange(0, 1.0001, .025); tf = jnp.asarray(T + 34 * P + f * P); R['plot']['phase'] = [round(float(v), 3) for v in f]; R['plot']['rv_model'] = band(lambda s: J.orbit_model.radial_velocity(tf, s) - med['gamma'])
rv = lambda t: np.asarray(J.orbit_model.radial_velocity(jnp.asarray(t), med)); tv = data['spectra']['t']; ph = ((tv - T) / P) % 1; Lv = data['spectra']['L']; dv = np.arange(-300, 300.1, 2.); R['plot']['rv'] = []
for j in range(8):
    i = np.flatnonzero((ph * 8).astype(int) == j)
    if not len(i): continue
    c = rv(np.array([T + 34 * P + (j + .5) / 8 * P]))[0]; l = sum(np.interp(rv(tv[k:k + 1])[0] + dv, A_V, Lv[k]) for A_V in (J.A.V,) for k in i); w = np.exp(l - l.max()); w /= w.sum(); m = (w * dv).sum(); R['plot']['rv'].append([(j + .5) / 8, float(c + m - med['gamma']), float(((w * (dv - m)**2).sum())**.5), len(i)])
a = data['ast']; th = np.radians(a['theta_deg']); om = float(med['node']); d = J.DARK if L.dark else J.WD
def displacement(s, t): dd = J.DARK.derived(s) if L.dark else J.WD.derived(s); r1, r2 = (J.DARK if L.dark else J.orbit_model).positions(t, s, dd); b = 0. if L.dark else dd['beta_g']; o = ((1 - b) * r1 + b * r2) * s['parallax']; return o[..., 0] * jnp.cos(om) + o[..., 1] * jnp.sin(om)
R['plot']['ast_model'] = band(lambda s: displacement(s, tf)); st, ct = np.sin(th), np.cos(th); y = a['years_from_ref']; base = np.stack([st, ct, a['parallax_factor'], y * st, y * ct, a['colour_factor']], 1); W = float(np.exp(med['log_astrom_white'])); Tj = float(np.exp(med['log_astrom_transit'])); ix = a['transit_index']
C = np.diag(a['error']**2 + W**2) + Tj**2 * (ix[:, None] == ix[None]); Ci = np.linalg.inv(C); pj = ct * np.cos(om) + st * np.sin(om); ph = ((a['time'] - T) / P) % 1; bins = (ph * 8).astype(int); G = np.concatenate([base, np.stack([pj * (bins == j) for j in range(8)], 1)], 1)
S = np.linalg.pinv(G.T @ Ci @ G, rcond=1e-10); c = S @ (G.T @ Ci @ a['al']); off = c[6:].mean(); H = np.eye(8) - 1 / 8; V = H @ S[6:, 6:] @ H.T; R['plot']['ast'] = [[(j + .5) / 8, float(c[6 + j] - off), float(V[j, j]**.5), int(len(set(ix[bins == j])))] for j in range(8)]
# does each data set ask for the amplitude that the joint fit gives it?
def scaled(name):
    L = J.make(name, data); p = draws[name]; md = {k: jnp.asarray(np.median(p[k])) for k in L.tr.keys + ['lambda0']}; al = np.asarray(data['ast']['al']); o = np.asarray((J.DARK if L.dark else J.WD).photocentre_al(L.ast_time, L.theta, md)); G = np.concatenate([base, o[:, None]], 1); S = np.linalg.inv(G.T @ Ci @ G); c = S @ (G.T @ Ci @ al)
    K = np.arange(-.5, 3.01, .02); v = np.asarray(J.orbit_model.radial_velocity(L.tv, md)) - float(md['gamma']); g = np.arange(-80, 41, 2.); Z = np.array([[sum(np.interp(gg + k * vv, J.A.V, l) for vv, l in zip(v, Lv)) for gg in g] for k in K]); w = np.exp(Z - Z.max()).sum(1); w /= w.sum(); m = (w * K).sum()
    return dict(wobble=[float(c[-1]), float(S[-1, -1]**.5)], velocity=[float(m), float(((w * (K - m)**2).sum())**.5)])
R['amplitude_over_joint_fit'] = {k: scaled(k) for k in draws if k in ('dark', 'dark_tight')}
# orbital brightness changes, as in the paper: uncorrected flux, straight line per quarter, beaming and ellipsoidal terms
x = 1.438776877e-2 / (J.KP_W * float(np.median(draws['dark_tight' if 'dark_tight' in draws else MAIN].get('t1', [data['star']['teff']])))); w = J.KP_T * J.KP_W**-4 / np.expm1(x); co = float((w * x / -np.expm1(-x)).sum() / w.sum()); K = float(np.median(p['K_kms'])); N, r = [], []
for fn in sorted(glob.glob(f'{D}/kplr{J.A.MAIN:09d}-*_llc.fits')):
    d = J.fits.open(fn)[1].data; t, y, e = (np.asarray(d[c], float) for c in ('TIME', 'SAP_FLUX', 'SAP_FLUX_ERR')); g = np.isfinite(t) & np.isfinite(y) & (e > 0) & ((np.asarray(d['SAP_QUALITY'], int) & ~J.ROLLING) == 0); t, y = t[g], 1e6 * (y[g] / np.median(y[g]) - 1); f = 2 * np.pi * (t - T) / P; keep = (abs((t - T + P / 2) % P - P / 2) > .3); t, y, f = t[keep], y[keep], f[keep]
    X = np.stack([-(rv(t) - float(med['gamma'])) / K, np.cos(f), np.sin(2 * f), np.cos(2 * f)], 1); B = np.stack([t**0, t - t.mean()], 1); Q = np.linalg.qr(B)[0]; X, y = X - Q @ (Q.T @ X), y - Q @ (Q.T @ y); N.append(X.T @ X); r.append(X.T @ y)
N, r = np.array(N), np.array(r); inv = np.linalg.inv(N.sum(0)); c = inv @ r.sum(0); sc = r - np.einsum('nij,j->ni', N, c); V = inv @ sc.T @ sc @ inv * len(N) / (len(N) - 1)
R['phase_curve'] = dict(beaming_predicted_ppm=co * K / 299792.458 * 1e6, coefficient=co, beaming_measured_ppm=[float(c[0]), float(V[0, 0]**.5)], ellipsoidal_predicted_ppm=float(np.median(p['ellipsoidal_ppm'])), ellipsoidal_measured_ppm=[float(-c[3]), float(V[3, 3]**.5)], quarters=len(N))
# is there an eclipse? dips of eclipse length tried at every shift inside a 2-day window, at half an orbit and, for comparison, all round the orbit
AL = [(t[g], y[g] / np.median(y[g]) - 1, e[g] / np.median(y[g])) for t, y, e, u in ([*(np.asarray(J.fits.open(f)[1].data[c], float) for c in ('TIME', 'PDCSAP_FLUX', 'PDCSAP_FLUX_ERR')), np.asarray(J.fits.open(f)[1].data['SAP_QUALITY'], int)] for f in sorted(glob.glob(f'{D}/kplr{J.A.MAIN:09d}-*_llc.fits'))) for g in [np.isfinite(t) & np.isfinite(y) & (e > 0) & ((u & ~J.ROLLING) == 0)]]
DUR, SH = np.array((.17, .20, .23, .257, .29)), np.arange(-.72, .721, .01)
def dips(off):
    n, v = np.zeros((2, len(SH), len(DUR)))
    for t, y, e in AL:
        for c0 in T + off + P * np.arange(int((t[0] - T) // P), int((t[-1] - T) // P) + 2):
            w = abs(t - c0) < 1; x = t[w] - c0
            if w.sum() < 60 or (abs(x) < .14).sum() < 8 or (x < -.25).sum() < 10 or (x > .25).sum() < 10: continue
            Ci = np.linalg.inv(np.diag(e[w]**2 + jt**2) + am**2 * np.exp(-abs(x[:, None] - x[None]) / ta)); B = .02 * np.stack([x**0, x, x * x], 1); Gm = Ci - Ci @ B @ np.linalg.solve(np.eye(3) + B.T @ Ci @ B, B.T @ Ci); b = np.clip((DUR / 2 + .0102 - abs(x[:, None, None] - SH[None, :, None])) / .0204, 0, 1).reshape(len(x), -1); Gb = Gm @ b; n += (Gb.T @ y[w]).reshape(n.shape); v += (Gb * b).sum(0).reshape(v.shape)
    return n / v**.5, 1e6 * n / v
z, ppm = dips(P / 2); i, j = np.unravel_index(z.argmin(), z.shape); c = np.argmin(abs(SH)); other = np.array([dips(o)[0].min() for o in np.r_[np.arange(2.2, P / 2 - 2.2, .75), np.arange(P / 2 + 2.2, P - 2.2, .75)]])
R['eclipse_search'] = dict(at_half_orbit_ppm=[float(ppm[c, 2]), float(ppm[c, 2] / z[c, 2])], deepest=dict(shift_d=float(SH[i]), duration_d=float(DUR[j]), ppm=float(ppm[i, j]), error=float(ppm[i, j] / z[i, j]), snr=float(z[i, j]), e_cos_omega=float(np.pi * SH[i] / 2 / P)), other_windows=len(other), deepest_snr_elsewhere=[float(v) for v in np.sort(other)[:4]])
R['data'] = dict(primary_windows=sum(e['kind'] == 'primary' for e in data['phot']), secondary_windows=sum(e['kind'] == 'secondary' and not e['side'] for e in data['phot']), side_windows=sum(e['side'] for e in data['phot']), cadences=sum(len(e['time']) for e in data['phot'] if not e['side']), gaia_ccd_positions=len(a['al']), gaia_transits=len(a['transit_ids']), visits=len(tv), star=data['star'], tight=J.TIGHT); R['adopted'] = MAIN
fix = lambda o: {k: fix(v) for k, v in o.items()} if isinstance(o, dict) else [fix(v) for v in o] if isinstance(o, (list, tuple)) else o if isinstance(o, (int, str)) and not isinstance(o, np.generic) else float(f'{float(o):.7g}') if 100 < abs(o) < 200 or 20 < abs(o) < 21 else float(f'{float(o):.4g}')
json.dump(fix(R), open('joint_results.json', 'w'), separators=(',', ':'))
for k, v in R['runs'].items(): print(k, {a: b for a, b in v.items() if a != 'q'}); print({a: [round(x, 4) for x in b] for a, b in v['q'].items()})
print({k: v for k, v in R.items() if k not in ('runs', 'plot')})
