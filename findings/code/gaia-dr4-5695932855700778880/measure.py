"""Rebuilds the numbers of the page from the three tables in this folder and writes numbers.json.
usage: uv run --with numpy,scipy python measure.py      (about half a minute)"""
import csv, json
import numpy as np
from scipy.optimize import least_squares
from collections import defaultdict

N = {}
def say(k, v, txt):
    N[k] = v
    print(f'{txt:<82s} {v}')
r3 = lambda x, n=3: round(float(x), n)
num = lambda s: float(s) if s else np.nan
STAR, NEXT, FAINT = '5695932855700778880', '5695932855700778496', '5695932851401821568'

# ---------------------------------------------------------------- Gaia DR4
print('GAIA DR4 (each visit = up to nine detectors; 1 = full light)')
G = defaultdict(list)
for r in csv.DictReader(open('gaia.csv')):
    G[r['star']].append(r)
def table(rows):
    k = lambda c: np.array([num(r[c]) for r in rows])
    d = dict(t=k('mjd_tcb'), g=k('g_flux'), bad=k('rejected_ccds'), bp=k('bp_flux'), rp=k('rp_flux'), sm=k('sky_mapper_flux'), psi=k('scan_angle_deg'))
    d['ccd'] = np.array([[num(r[f'ccd{i}']) for i in range(1, 10)] for r in rows])
    d['quiet'] = (d['t'] < 58070) | (d['t'] > 58300)          # before 13 November 2017, after 1 July 2018
    q = d['quiet'] & (d['bad'] == 0)
    d['full'] = np.median(d['g'][q]); d['r'] = d['g'] / d['full']; return d
s, b = table(G['star']), table(G['neighbour'])
jan = (s['t'] > 58138) & (s['t'] < 58144); ok = s['bad'] == 0; v = s['r']
say('gaia_G_full', r3(25.6273 - 2.5*np.log10(s['full'])), 'G magnitude at full light')
say('gaia_scatter_quiet', r3(1.4826*np.median(abs(v[s['quiet'] & ok] - 1)), 4), 'usual scatter from visit to visit outside the fade')
say('jan_visits', [int(jan.sum()), int((jan & ok).sum())], 'visits 20 to 25 January 2018: all, without rejected detectors')
say('jan_loss_all', [r3(1 - v[jan].max()), r3(1 - v[jan].min())], '  light lost, all visits, least and most')
say('jan_loss_clean', [r3(1 - v[jan & ok].max()), r3(1 - v[jan & ok].min())], '  light lost, visits without rejected detectors')
say('jan_loss_median', r3(1 - np.median(v[jan & ok])), '  median loss')
qq = s['quiet']; say('quiet_visits', [int(qq.sum()), r3(v[qq].min()), r3(v[qq].max())], 'visits outside the fade: number, lowest, highest')
near = lambda t0: [r3(x) for x in v[abs(s['t'] - t0) < .3]]
for lab, t0 in (('1 Nov 2017', 58058.8), ('2 Dec 2017', 58089.5), ('25 Mar 2018', 58202.96), ('22 Apr 2018', 58230.17), ('21 May 2018', 58259.4), ('2 Jul 2018', 58301.36)):
    say('level_' + lab.replace(' ', '_'), near(t0), 'level on ' + lab)
i = np.flatnonzero(jan & ok); p = [(k, m) for k in i for m in i if 0 < s['t'][m] - s['t'][k] < .1]
ch = np.array([v[m] - v[k] for k, m in p]); k, m = p[int(np.argmax(abs(ch)))]
say('fast_pairs', [len(p), int((abs(ch) > .03).sum())], 'pairs of visits 1.78 h apart: number, differing by more than 3% of full light')
iq = np.flatnonzero(s['quiet'] & ok); cq = np.array([v[y] - v[x] for x in iq for y in iq if 0 < s['t'][y] - s['t'][x] < .1])
say('fast_pairs_quiet', [len(cq), int((abs(cq) > .03).sum()), r3(abs(cq).max())], '  the same outside the fade: number, more than 3%, largest difference')
say('fastest', [r3(v[k]), r3(v[m]), r3(24*(s['t'][m] - s['t'][k]), 2)], 'largest change: from, to, hours')
say('fastest_sky_mapper', [r3(s['sm'][k]/s['full']), r3(s['sm'][m]/s['full'])], '  the same in the separate sky-mapper detector')
say('ccd_scatter', r3(np.median(np.nanstd(s['ccd'][jan], axis=1, ddof=1) / s['full']), 4), 'median scatter between the nine detectors within a January visit')
say('ccd_range_fastest', [[r3(np.nanmin(s['ccd'][x])/s['full']), r3(np.nanmax(s['ccd'][x])/s['full'])] for x in (k, m)], '  lowest and highest detector in those two visits')
# a rigid screen, sharp or soft, cannot change the light faster than (speed / radius) x (brightness of the strip through the star's middle)
strip = (2*.4 + .6*np.pi/2)/(np.pi*(1 - .6/3))                 # limb darkening 0.6
say('rigid_screen_km_s', [round(abs(v[m] - v[k])/(86400*(s['t'][m] - s['t'][k]))*R0*695700/strip) for R0 in (.8, .9, 1.)], '  least speed of a rigid screen for a star of 0.8, 0.9, 1.0 solar radii, km/s')
for c in ('bp', 'rp'):
    q = s['quiet'] & np.isfinite(s[c]); j = jan & np.isfinite(s[c]); say(c + '_loss', r3(1 - np.median(s[c][j])/np.median(s[c][q]), 2), f'{c.upper()} light lost in January (neighbour mixed in)')
bt = (b['t'] > 58138) & (b['t'] < 58144) & (b['bad'] == 0)
say('neighbour_jan', [int(bt.sum()), r3(b['r'][bt].min(), 4), r3(b['r'][bt].max(), 4)], 'neighbour, January visits without rejected detectors: number, lowest, highest')
a = s['quiet'] & (s['psi'] > s['psi'][jan].min() - 1) & (s['psi'] < s['psi'][jan].max() + 1)
say('same_angle', [int(a.sum()), r3(v[a].min())], 'visits outside the fade at the same scan angles: number, lowest level')

# ---------------------------------------------------------------- SkyMapper: fit both stars at once
print('\nSKYMAPPER DR4 (light of the star divided by the light of its neighbour)')
R = 9; yy, xx = np.mgrid[-R:R+1, -R:R+1]
D = defaultdict(list)
for r in csv.DictReader(open('skymapper_stamps.csv')):
    r['z'] = np.array(r['pixels'].split(), float).reshape(19, 19); r['x'], r['y'], r['sd'] = float(r['x']), float(r['y']), max(float(r['sky_scatter']), 1)
    o = [t.split(':') for t in r['others'].split(';') if t]; r['o'] = [(float(p), float(q)) for _, p, q in o]; r['oid'] = [t[0] for t in o]; D[r['image']].append(r)
def shape(dx, dy, q): return (1 + (q[0]*dx)**2 + (q[1]*dy)**2 + 2*np.tanh(q[2])*q[0]*q[1]*dx*dy)**-q[3]
def fit(r, q, sh, extra=()):
    z = r['z']; pos = [(0, 0)] + r['o'] + list(extra); e = np.sqrt(r['sd']**2 + np.clip(z, 0, None) + (.01*np.clip(z, 0, None))**2).ravel()
    X = np.column_stack([shape(xx - r['x'] - p - sh[0], yy - r['y'] - w - sh[1], q).ravel() for p, w in pos] + [np.ones(z.size)])/e[:, None]
    c = np.linalg.lstsq(X, z.ravel()/e, rcond=None)[0]; return c, z.ravel()/e - X @ c, X
def centre(r, q, start, extra=()): return least_squares(lambda u: fit(r, q, u, extra)[1], start, loss='soft_l1').x
rows = []
for im, L in D.items():
    P = [r for r in L if r['what'] == 'pair'][0]; S = [r for r in L if r['what'] == 'star']
    if len(S) < 3: continue
    n = len(S); u = least_squares(lambda u: np.concatenate([fit(r, u[:4], u[4+2*i:6+2*i])[1] for i, r in enumerate(S)]), np.r_[.4, .4, 0, 2.5, np.zeros(2*n)], loss='soft_l1',
        bounds=(np.r_[.05, .05, -3, 1.2, np.full(2*n, -2.5)], np.r_[3, 3, 3, 9, np.full(2*n, 2.5)])).x
    q, sh = u[:4], u[4:].reshape(-1, 2); mid = np.median(sh, 0); c, _, X = fit(P, q, centre(P, q, mid)); C = np.linalg.inv(X.T @ X); i = 1 + P['oid'].index(STAR); off = P['o'][i-1]
    fake = []                                                  # false light found beside single stars, at the same offset
    for r, s0 in zip(S, sh): cc = fit(r, q, centre(r, q, s0, [off]), [off])[0]; fake.append(cc[1 + len(r['o'])]/cc[0])
    st = {r['gaia_dr4']: fit(r, q, s0)[0][0] for r, s0 in zip(S, sh)}
    rows.append(dict(image=im, filter=P['filter'], mjd=float(P['mjd']), seeing=2*np.sqrt(2**(1/q[3]) - 1)/np.sqrt(q[0]*q[1])*.497, ratio=c[i]/c[0], err=np.sqrt(C[i, i])/c[0], fake=np.median(fake), b=c[0], st=st))
tot = {'as fitted': [], 'false light removed': []}; db = []
for f in 'griz':
    a = sorted((o for o in rows if o['filter'] == f), key=lambda o: o['mjd']); ev = [o for o in a if o['image'].startswith('20180102')][0]; ou = [o for o in a if o is not ev]
    x = np.array([o['ratio'] for o in ou]); say('sm_' + f, dict(jan2=r3(ev['ratio']), err=r3(ev['err']), seeing=r3(ev['seeing'], 1), others=len(ou), lowest=r3(x.min()), median=r3(np.median(x)), highest=r3(x.max())), f'{f}: 2 January 2018 against the other images')
    for lab, g in (('as fitted', lambda o: o['ratio']), ('false light removed', lambda o: o['ratio'] - o['fake'])):
        y = np.array([g(o) for o in ou]); m = np.median(y); tot[lab].append((f, g(ev)/m, np.hypot(ev['err'], 1.4826*np.median(abs(y - m)))/m, np.hypot(ev['err'], y.std(ddof=1))/m))
    dm = lambda o, k: -2.5*np.log10(o['b']/o['st'][k]); med = {k: np.median([dm(o, k) for o in ou if k in o['st']]) for k in ev['st'] if sum(k in o['st'] for o in ou) > 2}
    z = lambda o: np.median([dm(o, k) - med[k] for k in med if k in o['st']]) if any(k in o['st'] for k in med) else np.nan
    db.append(r3(1 - 10**(-.4*z(ev)))); say('sm_neighbour_' + f, [db[-1], len(med), r3(np.nanstd([z(o) for o in ou]))], '   neighbour: light lost that night, comparison stars, scatter of other nights')
for lab, t in tot.items():
    for fs in ('riz', 'griz'):
        q = np.array([(y, e2) for f, y, e1, e2 in t if f in fs]); w = 1/q[:, 1]**2; say(f'sm_loss {lab} {fs}', [r3(1 - (w*q[:, 0]).sum()/w.sum()), r3(w.sum()**-.5)], f'light lost by the star, {fs} together, {lab}')
json.dump([{k: (r3(o[k], 4) if isinstance(o[k], float) else o[k]) for k in ('image', 'filter', 'mjd', 'seeing', 'ratio', 'err', 'fake')} for o in rows], open('skymapper_ratios.json', 'w'), indent=0)

# ---------------------------------------------------------------- ASAS-SN
print('\nASAS-SN V (all light within about 16 arcsec together)')
F = defaultdict(lambda: defaultdict(dict))
for r in csv.DictReader(open('asassn_v.csv')): F[r['gaia_dr4']][r['cam']][int(r['night'])] = float(r['flux_mjy'])
def series(k):
    o = {}
    for cam, d in F[k].items():
        t, y = np.array(sorted(d)), np.array([d[x] for x in sorted(d)]); q = (t < 58058) | (t > 58270); o[cam] = (t, y/np.median(y[q]))
    return o
S = {k: series(k) for k in F}; comp = [k for k in F if k not in (STAR, NEXT)]; rng = np.random.default_rng(7)
def loss(k, a, z): y = np.concatenate([v[(t >= a) & (t <= z)] for t, v in S[k].values()]); return y
def stat(k, a, z): y = loss(k, a, z); return 1 - np.median(y), np.std([np.median(rng.choice(y, len(y))) for _ in range(1000)]), len(y)
for key, a, z in (('dec_to_feb', 58088, 58177), ('dec_to_mar', 58088, 58208), ('apr_may', 58209, 58269)):
    c = np.array([stat(k, a, z)[0] for k in comp]); o = {}
    for lab, k in (('centred on the star', STAR), ('centred on the neighbour', NEXT)):
        l, e, n = stat(k, a, z); et = np.hypot(e, c.std(ddof=1)); o[lab] = [r3(l), r3(et), r3((l - c.mean())/et, 1), n]
    say('asassn_' + key, o, f'{key}: light lost, error, sigma, nights')
    say('asassn_comp_' + key, [len(c), r3(c.min()), r3(c.max())], '   comparison stars: number, lowest and highest')
sh = s['full']/(s['full'] + b['full']); say('blend_loss_expected', [r3(.3*sh), r3(.4*sh)], 'loss of the pair if the star alone lost 30 or 40% (G brightnesses)')
cams = {cam: r3(1 - np.median(v[(t >= 58088) & (t <= 58177)])) for cam, (t, v) in S[STAR].items()}; say('asassn_cameras', cams, 'December to February, each camera')
def windows(k):
    o = []
    for a in range(57391, 58385, 15):
        y = loss(k, a, a + 89)
        if len(y) >= 20: o.append((1 - np.median(y), a))
    return o
w = windows(STAR); say('asassn_90day_star', [r3(max(w)[0]), r3(max(x for x, a in w if a + 89 < 58088 or a > 58208))], 'deepest 90-day stretch of the star: in the fade, at other times')
say('asassn_90day_comp', r3(max(x for k in comp for x, _ in windows(k))), 'deepest 90-day stretch of any comparison star, 2016 to 2018')
t = np.unique(np.concatenate([t for t, _ in S[STAR].values()])); g = [(int(x), int(y)) for x, y in zip(t[:-1], t[1:]) if 58058 < x < 58270 and y - x > 20]; say('asassn_gap', g, 'gap in the nights (MJD)')
json.dump(N, open('numbers.json', 'w'), indent=1)
