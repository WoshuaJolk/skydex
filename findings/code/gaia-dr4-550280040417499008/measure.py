"""J0442+7554 (Gaia DR4 550280040417499008): how late the dips come, whether alternate dips differ, and how Gaia's light centre moves.
Reads the CSV tables beside this file, prints every number of the page and writes numbers.json. Run: uv run --with numpy python measure.py   (under a minute)"""
import csv, json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'; P = 82.12091/1440; PM = 82.12091; TAU = 2*np.pi; rng = np.random.default_rng(3); N = {}
year = lambda t: 2000 + (t + 2457000 - 2451545.0)/365.25
def table(f):
    r = list(csv.reader(open(H + f))); h = r[0]; c = list(zip(*r[1:]))
    return {k: (np.array(v) if k in ('band', 'survey') else np.array(v, float)) for k, v in zip(h, c)}

# ---------- 1. light curves: (name, time, dimming, error, group with its own zero point, exposure in minutes)
g = table('gaia_g.csv'); z = table('ztf.csv'); w = table('wise_w1.csv'); S = []
z = {k: v[z['band'] == 'r'] for k, v in z.items()}
def clean(y, b, lim):
    y = y - np.array([np.median(y[b == q]) for q in b]); return y, abs(y) < lim
y, k = clean(g['g_mag'], np.zeros(len(g['btjd'])), .6)
G = dict(t=g['btjd'][k], y=y[k], s=np.hypot(g['g_err'][k], .012), b=np.zeros(k.sum()), dt=.7)
y, k = clean(z['mag'], z['object'], .45)
Z = dict(t=z['btjd'][k], y=y[k], s=np.hypot(z['err'][k], .012), b=z['object'][k], dt=.5)
sv = (w['survey'] == 'NEOWISE').astype(float); y, k = clean(w['w1_mag'], sv, 1.)
W = dict(t=w['btjd'][k], y=y[k], s=np.hypot(w['err'][k], .01), b=sv[k], dt=.13)
T = {}
for f in ('tess_30_and_10min.csv', 'tess_200s_a.csv', 'tess_200s_b.csv'):
    q = table(f)
    for s in np.unique(q['sector']):
        m = q['sector'] == s; t = q['btjd'][m]; f_ = -q['flux_e_per_s'][m]
        T[int(s)] = dict(t=t, y=f_, s=np.full(m.sum(), 1.4826*np.median(abs(f_ - np.median(f_)))), b=np.zeros(m.sum()), dt=np.median(np.diff(t))*1440)

# ---------- 2. dip shape from TESS, as a cosine series in the 82.12-minute cycle; blurred by the exposure time
NH = 8; X = np.arange(-41, 41.05, .1)
class Shape:
    c = None
    def __call__(s, minutes, dt):
        k = np.arange(1, NH + 1); a = s.c[1:]*np.sinc(k*dt/PM); x = np.linspace(-.5, .5, 1601); v = (a[:, None]*np.cos(TAU*k[:, None]*x)).sum(0)
        u = (s.c[1:, None]*np.cos(TAU*k[:, None]*x)).sum(0); lo = np.percentile(u, 15); return np.interp((minutes/PM + .5) % 1 - .5, x, (v - lo)/(u.max() - lo))
dip = Shape(); dip.c = np.r_[0, .5, .35, .25, .15, .1, .05, 0, 0]
def season(d, zero, m=None, grid=X):
    """best lateness (min) of a stretch of data, with free zero points and one depth; error where chi2 rises by 1 (chi2 scaled to the scatter)"""
    m = np.ones(len(d['t']), bool) if m is None else m; t, y, s, b = (d[k][m] for k in 'tysb'); ph = (t/P*PM - zero)
    B = np.column_stack([(b == q).astype(float) for q in np.unique(b)])/s[:, None]; Q, _ = np.linalg.qr(B); Y = y/s; r0 = Y - Q@(Q.T@Y); c0 = r0@r0; C = np.empty(len(grid)); A = np.empty(len(grid))
    ph = (ph + PM/2) % PM - PM/2; fine = np.arange(-41.1, 41.1, .05); D0 = dip(fine, d['dt'])
    for i, x in enumerate(grid): f = np.interp((ph - x + PM/2) % PM - PM/2, fine, D0)/s; f = f - Q@(Q.T@f); a = f@r0/(f@f); A[i] = a; C[i] = c0 - (a*a*(f@f) if a > 0 else 0)
    i = C.argmin(); n = len(t) - B.shape[1] - 2; sc = max(1, C[i]/n); u = grid[(C - C[i])/sc < 1]; near = u[abs(u - grid[i]) < 8]
    return dict(late=grid[i], e=max(.1, (near.max() - near.min())/2), depth=A[i], gain=(c0 - C[i])/sc, year=year(t).mean(), t=t.mean(), n=len(t), chi2=C[i]/n)
def make_shape(late):
    A, Y, V = [], [], []
    for s in (59, 73, 79, 86):
        d = T[s]; ph = (d['t']/P*PM - late[s])/PM; A.append(np.column_stack([np.cos(TAU*k*ph)*np.sinc(k*d['dt']/PM) for k in range(NH + 1)])/d['s'][:, None]); Y.append((d['y'] - np.median(d['y']))/d['s'])
    return np.linalg.lstsq(np.vstack(A), np.concatenate(Y), rcond=None)[0]
for _ in range(4):
    pos = {s: season(T[s], 0)['late'] for s in (59, 73, 79, 86)}; dip.c = make_shape(pos)
zero = season(G, 0)['late']
x = np.linspace(-41, 41, 1641); half = x[dip(x, 0) > .5]; N['dip_width_half_depth_min'] = half.max() - half.min(); N['g_outside_dips'] = float(np.median(g['g_mag'][dip(g['btjd']/P*PM - zero, .7) < .1]))

# ---------- 3. the clock: is 82.12091 min the best steady period of 2014.6 to 2020?  Then lateness season by season
rows = []
def add(nm, d, m=None):
    r = season(d, zero, m); r['name'] = nm; rows.append(r)
for a, b in ((2014, 2016), (2016, 2017.2), (2017.2, 2018.2), (2018.2, 2021)): add('Gaia G', G, (year(G['t']) >= a) & (year(G['t']) < b))
sz = np.floor(year(Z['t']) - .42)
for q in np.unique(sz):
    if (sz == q).sum() > 15: add('ZTF r', Z, sz == q)
for s in T: add(f'TESS sector {s}', T[s])
yw = year(W['t'])
for a, b in ((2010, 2011), (2014, 2015.9), (2015.9, 2017.9), (2017.9, 2019.9), (2019.9, 2021.9), (2021.9, 2022.95), (2022.95, 2023.7), (2023.7, 2025)): add('WISE W1', W, (yw >= a) & (yw < b))
rows.sort(key=lambda r: r['t'])
k = [r for r in rows if 2014.5 < r['year'] < 2021 and r['gain'] > 20]; tt = np.array([r['t'] for r in k]); L = np.array([r['late'] for r in k]); E = np.array([max(r['e'], .3) for r in k])
A = np.column_stack([np.ones(len(k)), (tt - tt.mean())/365.25])/E[:, None]; cov = np.linalg.inv(A.T@A); c = cov@A.T@(L/E); sc = max(1, ((L/E - A@c)**2).sum()/(len(k) - 2))**.5
N['clock_points'] = len(k); N['clock_offset_min'] = c[0]; N['clock_slope_min_per_yr'] = c[1]; N['clock_slope_err'] = cov[1, 1]**.5*sc; N['clock_period_min'] = PM*(1 + c[1]/1440/365.25); N['clock_period_err_min'] = PM*N['clock_slope_err']/1440/365.25
N['clock_rms_2014_2020_min'] = float(np.sqrt(np.mean((L - c[0])**2))); N['clock_error_in_2025.9_min'] = N['clock_slope_err']*(2025.9 - year(tt.mean()))
print(f"dip width {N['dip_width_half_depth_min']:.1f} min at half depth; steady clock 2014.6-2020 from {len(k)} seasons: period {N['clock_period_min']:.6f} +- {N['clock_period_err_min']:.6f} min (used: {PM}), slope left {c[1]:+.2f} +- {N['clock_slope_err']:.2f} min/yr")
print('\n  year   data             n    late (min)      depth  gain')
for r in rows: print(f"{r['year']:.2f} {r['name']:15s} {r['n']:5d} {r['late']:+6.1f} +- {r['e']:.1f}  {r['depth']:7.3f} {r['gain']:6.0f}")
N['seasons'] = [{k: (round(float(v), 3) if k != 'name' else v) for k, v in r.items()} for r in rows]

# ---------- 4. winter 2025-26, two measurements of the same 35 public ZTF images
for f in ('ztf_winter_a.csv', 'ztf_winter_b.csv'):
    if not os.path.exists(H + f): continue
    q = table(f); y = q['mag'] - np.median(q['mag']); m = abs(y) < .5; d = dict(t=q['btjd'][m], y=y[m], s=np.hypot(q['err'][m], .012), b=np.zeros(m.sum()), dt=.5); r = season(d, zero); B = []
    for _ in range(500): i = rng.integers(0, m.sum(), m.sum()); B.append(season({k: (v[i] if k != 'dt' else v) for k, v in d.items()}, zero, grid=X[::4])['late'])
    N[f[:-4]] = dict(late=r['late'], e=r['e'], low95=np.percentile(B, 2.5), high95=np.percentile(B, 97.5), gain=r['gain'], n=r['n'], year=r['year']); print(f, {k: round(float(v), 2) for k, v in N[f[:-4]].items()})

# ---------- 5. do alternate dips differ? (164.24-minute cycle), after taking out the lateness season by season
tl = np.array([r['t'] for r in rows if r['e'] < 1.5]); ll = np.array([r['late'] for r in rows if r['e'] < 1.5]); late = lambda t: np.interp(t, tl, ll)
for d in (*T.values(), Z, G): d['depth'] = season(d, zero, grid=X[::5])['depth']
def alternate(ds, shuffle=False):
    AtA = np.zeros((2, 2)); Aty = np.zeros(2)
    for d in ds:
        u = d['t']/P - (zero + late(d['t']))/PM; n = np.round(u).astype(int); par = n % 2 if not shuffle else rng.integers(0, 2, n.max() - n.min() + 1)[n - n.min()]; f = dip((u - n)*PM, d['dt'])
        scale = d['depth']; B = np.column_stack([(d['b'] == q).astype(float) for q in np.unique(d['b'])])/d['s'][:, None]; Q, _ = np.linalg.qr(B)
        M = np.column_stack([f*(par == 0), f*(par == 1)])*scale/d['s'][:, None]; M = M - Q@(Q.T@M); Y = d['y']/d['s']; Y = Y - Q@(Q.T@Y); q = np.linalg.lstsq(M, Y, rcond=None)[0]; sc = max(1, ((Y - M@q)**2).mean()); AtA += M.T@M/sc; Aty += M.T@Y/sc
    C = np.linalg.inv(AtA); q = C@Aty; m = q.mean(); return (q[0] - q[1])/m, np.sqrt(C[0, 0] + C[1, 1] - 2*C[0, 1])/m
print('\nalternate dips, (deeper - shallower)/mean:'); D = []
for nm, ds in (('TESS', list(T.values())), ('ZTF r', [Z]), ('Gaia G', [G])):
    v, e = alternate(ds); R = [alternate(ds, True)[0] for _ in range(100)]; e = max(e, np.std(R)); D.append((v, e)); N['alternate_' + nm.replace(' ', '_')] = [v, e]; print(f'  {nm:7s} {v:+.3f} +- {e:.3f}')
D = np.array(D); v = (D[:, 0]/D[:, 1]**2).sum()/(1/D[:, 1]**2).sum(); e = (1/D[:, 1]**2).sum()**-.5; N['alternate_all'] = [v, e]; print(f'  all     {v:+.3f} +- {e:.3f}')

# ---------- 6. share of all light lost at mid-dip, by colour
print('\nlight lost at mid-dip (percent):')
zg = table('ztf.csv'); zg = {k: v[zg['band'] == 'g'] for k, v in zg.items()}; y, k = clean(zg['mag'], zg['object'], .45); ZG = dict(t=zg['btjd'][k], y=y[k], s=np.hypot(zg['err'][k], .012), b=zg['object'][k], dt=.5)
for nm, d in (('ZTF g', ZG), ('ZTF r', Z), ('Gaia G', G), ('WISE W1', W)):
    f = dip(d['t']/P*PM - zero - late(d['t']), d['dt']); M = np.column_stack([f] + [(d['b'] == q).astype(float) for q in np.unique(d['b'])])/d['s'][:, None]; Y = d['y']/d['s']; k = np.ones(len(Y), bool)
    for _ in range(4): C = np.linalg.inv(M[k].T@M[k]); q = C@M[k].T@Y[k]; r = Y - M@q; k = abs(r) < 4*1.4826*np.median(abs(r[k]))
    e = C[0, 0]**.5*max(1, (r[k]**2).mean()**.5); s, es = 100*(1 - 10**(-.4*q[0])), 100*.921*10**(-.4*q[0])*e; N['light_lost_percent_' + nm.replace(' ', '_')] = [s, es]; print(f'  {nm:7s} {s:5.1f} +- {es:.1f}')

# ---------- 7. Gaia's light centre. Position along the scan = straight line + parallax + V*(Fref/F - 1) + curvature
v = table('gaia_visits.csv'); th = np.radians(v['scan_angle_deg']); s, c = np.sin(th), np.cos(th); t = year(v['btjd']) - 2017.5; f = 10**(.4*(v['g_mag'] - np.median(v['g_mag']))) - 1; y = v['along_scan_mas']
base = [s, c, v['parallax_factor'], s*t, c*t]; bend = [s*t*t/2, c*t*t/2]
def fit(cols, js=np.geomspace(.02, 3, 50)):
    X_ = np.column_stack(cols); best = None
    for j in js:
        V = v['err_mas']**2 + j*j; q = 1/np.sqrt(V); p = np.linalg.lstsq(X_*q[:, None], y*q, rcond=None)[0]; r = y - X_@p; l = -.5*((r*r/V).sum() + np.log(V).sum())
        if best is None or l > best[0]: best = (l, j, p, r, V)
    l, j, p, r, V = best; C = np.linalg.inv((X_/V[:, None]).T@X_); return dict(l=l, j=j, p=p, e=np.sqrt(np.diag(C)), C=C, r=r, V=V)
a0, a1, a2, a3 = fit(base), fit(base + [s*f, c*f]), fit(base + bend), fit(base + [s*f, c*f] + bend); V, eV, A_, eA = a3['p'][5:7], a3['e'][5:7], a3['p'][7:9], a3['e'][7:9]
sh = []
for _ in range(1000): q = rng.permutation(f); sh.append(fit(base + [s*q, c*q] + bend, [a2['j'], .8*a2['j'], .6*a2['j'], a3['j']])['l'] - a2['l'])
pa = lambda e, n: np.degrees(np.arctan2(e, n)) % 360
N.update(gaia_visits=len(y), shift_mas_per_unit=[*V], shift_err=[*eV], shift_size=float(np.hypot(*V)), shift_position_angle=pa(*V), bend_mas_yr2=[*A_], bend_err=[*eA], bend_position_angle=pa(*A_), shift_gain_lnL=a3['l'] - a2['l'], shift_gain_lnL_no_bend=a1['l'] - a0['l'], shuffled_gain_highest=max(sh), parallax_mas=[a3['p'][2], a3['e'][2]], noise_left_mas=a3['j'])
print(f"\nGaia light centre, {len(y)} visits: shift ({V[0]:+.1f} +- {eV[0]:.1f}, {V[1]:+.1f} +- {eV[1]:.1f}) mas (east, north) per unit of dimming = {np.hypot(*V):.1f} mas towards position angle {pa(*V):.0f} deg; bend ({A_[0]:+.2f} +- {eA[0]:.2f}, {A_[1]:+.2f} +- {eA[1]:.2f}) mas/yr2 towards {pa(*A_):.0f} deg")
print(f"  gain in lnL {a3['l'] - a2['l']:.1f} (without the bend {a1['l'] - a0['l']:.1f}); 1,000 shuffles of the brightness: at most {max(sh):.1f}; parallax {a3['p'][2]:.2f} +- {a3['e'][2]:.2f} mas; noise left {a3['j']:.2f} mas")
# the same with the eclipse clock instead of the measured brightness
dep = season(G, zero)['depth']; fc = 10**(.4*dep*dip(v['btjd']/P*PM - zero - late(v['btjd']), .7)) - 1; b3 = fit(base + [s*fc, c*fc] + bend); N['shift_from_clock_only'] = [*b3['p'][5:7], *b3['e'][5:7]]; N['shift_from_clock_only_gain'] = b3['l'] - a2['l']; print(f"  from the clock alone: ({b3['p'][5]:+.1f} +- {b3['e'][5]:.1f}, {b3['p'][6]:+.1f} +- {b3['e'][6]:.1f}) mas, gain {b3['l'] - a2['l']:.1f}")
wr = []
for u in rng.uniform(.003, .3, 1000)*rng.choice([-1, 1], 1000): q = 10**(.4*dep*dip(v['btjd']/P*PM*(1 + u) - rng.uniform(0, PM), .7)) - 1; wr.append(fit(base + [s*q, c*q] + bend, [a2['j'], .8*a2['j'], .6*a2['j'], b3['j']])['l'] - a2['l'])
N['wrong_clock_gain_highest'] = max(wr); print(f'  1,000 wrong clocks: gain at most {max(wr):.1f}')
# visit by visit: where a dip should move the light centre by more than 0.85 mas along the scan, does it go the right way? (each visit predicted from a fit without it)
mv = []; X3 = np.column_stack(base + [s*fc, c*fc] + bend)
for i in range(len(y)):
    k = np.arange(len(y)) != i; q = 1/np.sqrt(b3['V'][k]); p = np.linalg.lstsq(X3[k]*q[:, None], y[k]*q, rcond=None)[0]; mv.append((year(v['btjd'][i]), X3[i, 5:7]@p[5:7], y[i] - np.delete(X3[i], [5, 6])@np.delete(p, [5, 6]), b3['V'][i]**.5, v['g_mag'][i]))
ok = [m for m in mv if abs(m[1]) > .85]; N['visits_with_expected_move'] = len(ok); N['of_these_right_way'] = int(sum(m[1]*m[2] > 0 for m in ok)); print('  visits with an expected move above 0.85 mas:', len(ok), '; the right way:', N['of_these_right_way'], '; year: expected / measured'); print('   ', '  '.join(f'{m[0]:.2f}: {m[1]:+.1f}/{m[2]:+.1f}' for m in ok))
np.savetxt(H + 'moves.csv', mv, fmt='%.4f', delimiter=',', header='year,expected_mas,measured_mas,err_mas,g_mag', comments='')
# a background star would be left behind by the pair's own motion (34 mas a year): does the shift change between the halves?
h = [];
for m in (t < 0, t >= 0):
    q = np.where(m, f, 0); r_ = np.where(m, 0, f); z_ = fit(base + [s*q, c*q, s*r_, c*r_] + bend); h.append((z_['p'][5:7], z_['e'][5:7], (t[m & (f > .08)]).mean()))
d = h[1][0] - h[0][0]; e = np.hypot(h[0][1], h[1][1]); N['shift_first_half'] = [*h[0][0], *h[0][1]]; N['shift_second_half'] = [*h[1][0], *h[1][1]]; N['years_between_halves'] = h[1][2] - h[0][2]; print(f'  shift before / after 2017.5: ({h[0][0][0]:+.1f}, {h[0][0][1]:+.1f}) +- ({h[0][1][0]:.1f}, {h[0][1][1]:.1f}) / ({h[1][0][0]:+.1f}, {h[1][0][1]:+.1f}) +- ({h[1][1][0]:.1f}, {h[1][1][1]:.1f}); change ({d[0]:+.1f} +- {e[0]:.1f}, {d[1]:+.1f} +- {e[1]:.1f}) in {h[1][2] - h[0][2]:.1f} years; proper motion ({a3["p"][3]:+.1f}, {a3["p"][4]:+.1f}) mas a year')
fo = []
for q in (59, 73, 79, 86):                                  # plain folds on the fixed clock, 3-minute bins, no timing fit
    d = T[q]; m = (d['t']/P*PM - zero + 25) % PM - 25; r = season(d, zero); lo = np.median(d['y'][(dip(m - r['late'], 0) < .1)])
    for a in np.arange(-24.6, 57, 3): k = (m >= a) & (m < a + 3); fo.append((q, r['year'], a + 1.5, 1 - (d['y'][k].mean() - lo)/r['depth'], d['s'][0]/np.sqrt(k.sum())/r['depth']))
np.savetxt(H + 'folds.csv', fo, fmt='%.4f', delimiter=',', header='sector,year,minutes_after_predicted_dip,light_1_outside_0_mid_dip,err', comments='')
def plain(o): return {k: plain(q) for k, q in o.items()} if isinstance(o, dict) else [plain(q) for q in o] if isinstance(o, (list, tuple)) else round(float(o), 5) if isinstance(o, (float, np.floating)) else int(o) if isinstance(o, np.integer) else o
json.dump(plain(N), open(H + 'numbers.json', 'w'), indent=1)
np.savetxt(H + 'lateness.csv', [(r['year'], r['t'], r['late'], r['e']) for r in rows], fmt='%.4f', delimiter=',', header='year,btjd,late_min,err_min', comments='')
