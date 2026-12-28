"""Recomputes every number on the page from the tables in this folder (about half a minute; needs numpy and scipy).
1. box search in each TESS sector, no period given   2. one eclipse model fitted to all three sectors   3. is the cycle count between sectors unique?
4. odd and even eclipses   5. Gaia, Pan-STARRS, DECam and SkyMapper at the predicted times   6. brightness in each state"""
import os, json, csv, numpy as np
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__)); N = {}
def read(f): return list(csv.DictReader(open(os.path.join(H, f))))
a = np.genfromtxt(os.path.join(H, 'tess.csv'), delimiter=',', names=True); S = (11, 38, 65); EXP = {11: 1800, 38: 600, 65: 200}
ZERO = 2459336.                      # times are kept relative to this day, so that the fit does not lose digits
D = {s: (a['bjd_tdb'][a['sector'] == s] - ZERO, a['flux_e_per_s'][a['sector'] == s]) for s in S}

print('1. BOX SEARCH, periods from 72 minutes to 1 day')
def box(t, f, F, nb=40, q=4):
    o = np.empty(len(F)); f = f - f.mean(); t = t - t[0]; n = len(t)
    for i, v in enumerate(F):
        b = ((t*v) % 1*nb).astype(int); s = np.bincount(b, f, nb); c = np.bincount(b, minlength=nb); s, c = (np.convolve(np.r_[x, x[:q-1]], np.ones(q), 'valid') for x in (s, c)); k = c > 0; o[i] = np.max(-s[k]/np.sqrt(c[k]*(1-c[k]/n)))
    return o/f.std()
for s in S:
    t, f = D[s]; F = np.arange(1, 20, .05/(t[-1]-t[0])); p = box(t, f, F); b = F[p.argmax()]; near = np.min(np.abs(F[:, None]/b - np.array([1/6, 1/5, 1/4, 1/3, 1/2, 2/3, 3/4, 4/3, 1, 3/2, 2, 5/2, 3])), 1) < .02
    rng = np.random.default_rng(s); day = np.floor(t - t[0]); sh = [box(t, f[rng.permutation(len(f))], F[::4]).max() for _ in range(3)]
    N[f'S{s}_search_min'] = round(1440/b, 2); print(f'   sector {s}: {len(t)} points, strongest {1440/b:.2f} min, strength {p.max():.1f}; strongest unrelated period {p[~near].max():.1f}; shuffled light curve at most {max(sh):.1f}')

print('2. ECLIPSE MODEL: straight sides, flat floor, smeared over each exposure')
P0, T0 = .1336312, .32
def shape(t, tc, P, w, g, ex): o = (np.arange(9)-4)/9*ex/86400; u = np.abs(((t[:, None]+o-tc)/P+.5) % 1-.5)*P; return np.clip((w/2+g/2-u)/g, 0, 1).mean(1)
def fit(ds, w0=None, fix_P=None):
    """parameters: period change (1e-6 d), time shift (1e-3 d), width at half depth (1e-3 d), side length (1e-3 d), then level and depth per sector"""
    Pb = P0 if fix_P is None else fix_P; n = len(ds)
    def model(x): return [x[4+2*k] - x[5+2*k]*shape(D[s][0], T0+x[1]*1e-3, Pb+x[0]*1e-6, x[2]*1e-3, x[3]*1e-3, EXP[s]) for k, s in enumerate(ds)]
    W = w0 or {s: D[s][1].std() for s in ds}; r = lambda x: np.concatenate([(D[s][1]-m)/W[s] for s, m in zip(ds, model(x))]); d = 9. if fix_P is None else 1e-6
    x = [0, 0, 14.5, 12] + [1., 11.]*n
    for _ in range(1 if w0 else 3): q = least_squares(r, x, x_scale=[1, 1, 1, 1]+[1, 1]*n, diff_step=1e-4, bounds=([-d, -9, 4, 1]+[-20, 0]*n, [d, 9, 28, 28]+[20, 60]*n)); x = q.x; W = w0 or {s: np.std(D[s][1]-m) for s, m in zip(ds, model(x))}
    C = np.linalg.inv(q.jac.T@q.jac + 1e-12*np.eye(len(x))); return x, np.sqrt(np.diag(C)), 2*q.cost, W
x, e, chi, W = fit(S); P, T = P0+x[0]*1e-6, T0+x[1]*1e-3
# day-to-day noise: refit with whole days drawn at random
rng = np.random.default_rng(5); keep = dict(D); B = []
for _ in range(25):
    for s in S:
        t, f = keep[s]; day = np.floor(t); U = np.unique(day); i = np.concatenate([np.flatnonzero(day == u) for u in rng.choice(U, len(U))]); D[s] = (t[i], f[i])
    B.append(fit(S, W)[0][:4])
D = keep; B = np.std(B, 0); eP, eT = max(e[0], B[0])*1e-6, max(e[1], B[1])*1e-3
print(f'   P = {P:.8f} +- {eP:.8f} d = {P*1440:.5f} +- {eP*1440:.5f} min; mid-eclipse T0 = BJD(TDB) {T+ZERO:.5f} +- {eT:.5f}')
print(f'   width at half depth {x[2]*1.44:.1f} +- {max(e[2],B[2])*1.44:.1f} min; sides {x[3]*1.44:.1f} +- {max(e[3],B[3])*1.44:.1f} min; first to last contact {(x[2]+x[3])*1.44:.0f} min = {(x[2]+x[3])*1e-3/P:.2f} of the orbit')
N.update(P_d=round(P, 8), P_err=round(eP, 8), P_min=round(P*1440, 4), T0=round(T+ZERO, 5), T0_err=round(eT, 5), width_min=round(x[2]*1.44, 1), sides_min=round(x[3]*1.44, 1), total_min=round((x[2]+x[3])*1.44, 0))
for k, s in enumerate(S): print(f'   sector {s}: depth {x[5+2*k]:.1f} +- {e[5+2*k]:.1f} electrons per second'); N[f'S{s}_depth'] = round(x[5+2*k], 1)
for s in S: y, ey, *_ = fit((s,)); print(f'   sector {s} alone: period {(P0+y[0]*1e-6)*1440:.3f} +- {ey[0]*1440e-6:.3f} min')

print('3. CYCLE COUNT: best fit with one cycle more or less in a gap between sectors')
mid = [np.median(D[s][0]) for s in S]
for lab, (i, j) in {'2019 to 2021': (0, 1), '2021 to 2023': (1, 2)}.items():
    n = round((mid[j]-mid[i])/P)
    for k in (-1, 1):
        pp = P*(1+k/n); c = fit((S[i], S[j]), W, pp)[2]; c0 = fit((S[i], S[j]), W)[2]; print(f'   {lab}, {n} cycles, {k:+d}: period {pp*1440:.4f} min, chi-square worse by {c-c0:.0f}'); N.setdefault('cycle_count_worse_by', []).append(round(c-c0))

print('4. ODD AND EVEN ECLIPSES (light lost within 7 min of the middle, electrons per second)')
for s in S:
    t, f = D[s]; n = np.round((t-T)/P); u = np.abs(t-T-n*P)*1440; out = f[(u > 25)].mean(); v = [(out-f[(u < 7) & (n % 2 == k)].mean(), f[(u < 7) & (n % 2 == k)].std()/np.sqrt(((u < 7) & (n % 2 == k)).sum())) for k in (0, 1)]
    print(f'   sector {s}: ' + ', '.join(f'{p:.1f} +- {q:.1f}' for p, q in v))

print('5. OTHER TELESCOPES at the times predicted by TESS (minutes from mid-eclipse)')
off = lambda b: ((np.asarray(b, float)-ZERO-T)/P+.5) % 1*P*1440 - P*720
g = read('gaia.csv'); gt = np.array([float(r['bjd_tdb']) for r in g]); gm = np.array([float(r['g_mag']) for r in g]); m = off(gt); hi = gt > 2458560; out = hi & (np.abs(m) > 20); med = np.median(gm[out]); deep = hi & (gm > med+1); w = np.abs(m[deep]).max()
print(f'   Gaia, 2019-03-21 to 2020-01-08: {hi.sum()} visits, normal G {med:.2f}; {deep.sum()} more than 1 mag fainter, all within {w:.1f} min of mid-eclipse (chance {(2*w/(P*1440))**deep.sum():.0e}); other visits that close: {(hi&~deep&(np.abs(m)<=w)).sum()}')
print('     ', ', '.join(f'{gm[i]:.2f} at {m[i]:+.1f}' for i in np.flatnonzero(hi & (np.abs(m) < 16))[np.argsort(m[hi & (np.abs(m) < 16)])]))
lost = 1-10**(-.4*(gm[deep].max()-med)); print(f'   faintest {gm[deep].max():.2f}: {100*lost:.0f}% of the light gone'); N.update(gaia_visits=int(hi.sum()), gaia_normal_G=round(med, 2), gaia_deep=int(deep.sum()), gaia_deep_within_min=round(w, 1), gaia_faintest=round(gm[deep].max(), 2), light_lost_percent=round(100*lost))
lo = gt < 2458400; print(f'   Gaia, 2015-01-03 to 2018-08-04: {lo.sum()} visits, G {gm[lo].min():.2f} to {gm[lo].max():.2f}, all at least {np.abs(m[lo]).min():.0f} min from mid-eclipse'); r_ = ~hi & ~lo; print('   Gaia, rise:', ', '.join(f'{gm[i]:.2f} (BJD {gt[i]:.1f})' for i in np.flatnonzero(r_)))
R = [('Pan-STARRS', r['band'], r['utc_mid'], float(r['bjd_tdb']), r['mag'], r['error'], '') for r in read('panstarrs.csv')] + [(r['telescope'], r['band'], r['utc_mid'], float(r['bjd_tdb']), r['mag'], r['error'], r['limit_3sigma']) for r in read('images.csv')]; R.sort(key=lambda r: r[3])
for r in R:
    k = float(off(r[3])); print(f"   {r[2]} {r[0]:10s} {r[1]:2s} " + (f"{float(r[4]):.2f} +- {float(r[5]):.2f}" if r[4] else f'not seen, fainter than {float(r[6]):.1f}') + f'   {k:+6.1f} min' + ('   ECLIPSE' if abs(k) < 10 else '   edge of eclipse' if abs(k) < 21 else ''))

print('6. BRIGHTNESS OUT OF ECLIPSE (more than 21 min from the middle)')
P_ = {'2012-14': (0, 2456900), 'low, 2015-01 to 2018-05': (2457000, 2458290), 'since 2019-03': (2458560, 2461000)}
for b in 'griz':
    for lab, (t1, t2) in P_.items():
        v = [float(r[4]) for r in R if r[1] == b and r[4] and t1 < r[3] < t2 and abs(off(r[3])) > 21 and float(r[5]) < .3]
        if v: print(f'   {b} {lab}: {min(v):.2f} to {max(v):.2f} ({len(v)})'); N[f'{b} {lab}'] = [min(v), max(v)]
n = round((2461402-ZERO-T)/P); print(f'   timing error of the prediction at the end of December 2026: {np.hypot(eT, n*eP)*86400:.0f} s')
N['prediction_error_dec2026_s'] = round(float(np.hypot(eT, n*eP)*86400)); json.dump(N, open(os.path.join(H, 'numbers.json'), 'w'), indent=1)
