"""Every number on the page, from the tables in this folder.
    uv run --with numpy,scipy python dips.py            (about a minute; writes results.json)
V = Gaia DR4 4302673571170467584, the star that fades. N = its neighbour 1.72 arcsec north, 4302674327084656384.
Gaia sees the two apart. ZTF and ASAS-SN see them as one point of light."""
import csv, json, datetime, numpy as np
from scipy.optimize import least_squares
V, N = '4302673571170467584', '4302674327084656384'
rng = np.random.default_rng(1173); OUT = {}
def rows(f): return list(csv.DictReader(open(f)))
def col(r, k): return np.array([float(x[k]) if x[k] else np.nan for x in r])
def day(m): return (datetime.date(1858, 11, 17)+datetime.timedelta(days=float(m))).isoformat()
def keep(k, v, note=''): OUT[k] = v; print(f'{k}: {v}{"   ("+note+")" if note else ""}')
def bins(t, y, e, w, least=1):                      # medians in steps of w days: mean day, value, error
    k = np.floor(t/w); o = [(t[k == u].mean(), np.median(y[k == u]), max(1.25*y[k == u].std(), np.median(e[k == u]))/(k == u).sum()**.5) for u in np.unique(k) if (k == u).sum() >= least]
    return np.array(o).T
def dip(t, P, T0, s): x = (t-T0+P/2) % P-P/2; return np.exp(-.5*(x/s)**2)     # the shape: a bell curve that repeats

# ---- 1. Gaia: the two stars, visit by visit
g = [r for r in rows('gaia.csv') if r['clean'] == '1']; G = {}
for s in (V, N):
    r = [x for x in g if x['gaia_dr4'] == s]; m = col(r, 'g_mag'); m0 = 15.86 if s == V else 15.576; f = 10**(-.4*(m-m0)); G[s] = bins(col(r, 'mjd_barycentric'), f, f*col(r, 'g_err')/1.0857, 1.)
    keep(('V' if s == V else 'N')+' Gaia visits used; brightest and faintest visit group (G)', [len(r), round(m0-2.5*np.log10(G[s][1].max()), 3), round(m0-2.5*np.log10(G[s][1].min()), 3)])
t, y, e = G[V]; e = np.hypot(e, .004)
gfit = lambda p, x: p[0]*(1-p[1]*dip(x, *p[2:5]))
def fitgaia(t, y, e, x0): return least_squares(lambda p: (y-gfit(p, t))/e, x0, x_scale=[.01, .01, 10, 10, 10], loss='soft_l1').x
p = min((fitgaia(t, y, e, (1, .3, P, 57872, 168)) for P in range(1000, 1401, 50)), key=lambda q: (np.abs((y-gfit(q, t))/e)).sum())
b = np.floor(t/40); B = []
for _ in range(400): i = np.concatenate([np.where(b == u)[0] for u in rng.choice(np.unique(b), len(np.unique(b)))]); B.append(fitgaia(t[i], y[i], e[i], p))
B = np.array(B); mid = lambda x: [round(float(v), 1) for v in np.percentile(x, [16, 84])]
keep('Gaia alone: light lost by V (share of its bright light)', [round(p[1], 3), round(B[:, 1].std(), 3)])
keep('Gaia alone: period (days), 16 to 84 %', [round(p[2], 1), mid(B[:, 2])])
keep('Gaia alone: width at half depth (days), share of the cycle', [round(2.3548*p[4]), round(2.3548*p[4]/p[2], 3)])
for k, nm in enumerate(('2017', '2020', '2023', '2026')): x = B[:, 3]+k*B[:, 2]; keep(f'Gaia alone: minimum {nm} (MJD)', [round(p[3]+k*p[2]), mid(x), day(p[3]+k*p[2])], 'fitted' if k == 0 else 'computed from Gaia visits up to December 2019')
tn, yn, en = G[N]; A = np.c_[np.ones(len(tn)), dip(tn, *p[2:5])]; c, res, *_ = np.linalg.lstsq(A, yn, rcond=None); keep('N: depth of the same pattern', [round(-c[1], 4), round((np.linalg.inv(A.T@A)[1, 1]*res[0]/(len(tn)-2))**.5, 4)])

# ---- 2. ZTF alerts: where the missing light is, and how much
a = rows('ztf_alerts.csv'); ta, ra, de, sg = col(a, 'mjd'), col(a, 'ra'), col(a, 'dec'), col(a, 'sign'); band = np.array([x['band'] for x in a]); ref = np.array([x['reference_image'] for x in a]); lost = 3631e3*10**(-.4*col(a, 'difference_mag'))     # mJy
cd = np.cos(np.radians(10.2)); off = lambda r, d: np.hypot((ra-r)*cd, de-d)*3600; pair = {r['source_id']: r for r in rows('gaia_pair.csv')}; pos = lambda s: (float(pair[s]['ra']), float(pair[s]['dec']))
dv, dn = off(*pos(V)), off(*pos(N)); keep('ZTF alerts in all; with less light than the reference; of these nearer to V than to N', [len(a), int((sg < 0).sum()), int(((sg < 0) & (dv < dn)).sum())])
EV = {'2019-20': (58600, 59400), '2022-23': (59400, 60676), '2025-26': (60676, 61500)}
for k, (u, w) in EV.items():
    i = (ta > u) & (ta < w) & (sg < 0); r, d = np.median(ra[i]), np.median(de[i]); q = lambda s: round(float(np.hypot((r-pos(s)[0])*cd, d-pos(s)[1])*3600), 2); keep(f'alerts {k}: number, first and last day, median place from V and from N (arcsec)', [int(i.sum()), day(ta[i].min()), day(ta[i].max()), q(V), q(N)])
S0 = p[4]; bell = lambda x: np.exp(-.5*(x/S0)**2); single = {}
for c_, rid, er in (('g', '541120130', .012), ('r', '541120230', .035)):
    for nm, (u, w, T) in {'2020': (58600, 59400, 59043), '2023': (59650, 60650, 60218)}.items():
        i = (ref == rid) & (sg < 0) & (ta > u) & (ta < w) & (abs(ta-T) < 160); n = np.floor(ta[i]); x = np.array([ta[i][n == z].mean() for z in np.unique(n)]); z_ = np.array([np.median(lost[i][n == z]) for z in np.unique(n)])
        f = lambda q, x, z: (z-q[0]*bell(x-q[1]))/er; q = least_squares(f, [.3, T], args=(x, z_), x_scale=[.02, 10], loss='soft_l1').x; bb = []
        for _ in range(200): j = rng.integers(0, len(x), len(x)); bb.append(least_squares(f, q, args=(x[j], z_[j]), x_scale=[.02, 10], loss='soft_l1').x)
        bb = np.array(bb); keep(f'alerts {c_} {nm}: light lost against the reference image (mJy), error; day of minimum, error', [round(q[0], 3), round(bb[:, 0].std(), 3), round(q[1]), round(bb[:, 1].std())])

# ---- 3. all light curves in one fit: one period, one width, own level and depth for every data set
S = {'Gaia': (t, y, e)}; z = rows('ztf.csv')
for c_ in 'gr':
    for fld in ('541', '1535'): r = [x for x in z if x['band'] == c_ and x['field'] == fld and float(x['mag_err']) < .06]; m = col(r, 'mag'); f = 10**(-.4*(m-np.median(m))); k = bins(col(r, 'mjd_heliocentric'), f, f*0+.02, 10., 2 if fld == '541' else 1); S[f'ZTF {c_} {fld}'] = (k[0], k[1], np.hypot(k[2], .005))
asn = rows('asassn.csv')
for bc in sorted(set((x['band'], x['camera']) for x in asn)): r = [x for x in asn if (x['band'], x['camera']) == bc]; f = col(r, 'flux_mjy'); k = bins(col(r, 'bjd')-2400000.5, f, col(r, 'flux_err'), 15., 4); S['ASAS-SN '+' '.join(bc)] = (k[0], k[1], np.hypot(k[2], .01*np.median(f)))
def level(q, s): A = np.c_[np.ones(len(s[0])), dip(s[0], *q)]/s[2][:, None]; c, *_ = np.linalg.lstsq(A, s[1]/s[2], rcond=None); return c, s[1]/s[2]-A@c
def fit(S, x0=(1172, 57872, 168)): return least_squares(lambda q: np.concatenate([level(q, s)[1] for s in S.values()]), x0, x_scale=[5, 5, 5], loss='soft_l1').x
def joint(S, tag, turns=150):
    q = fit(S)
    for _ in range(2): S = {k: (s[0], s[1], s[2]*max(1, 1.4826*np.median(np.abs(level(q, s)[1])))) for k, s in S.items()}; q = fit(S, q)
    o = []
    for _ in range(turns):       # leftovers shuffled in blocks of 60 days, sign at random
        X = {}
        for k, s in S.items():
            c, r = level(q, s); b = np.floor(s[0]/60); n = np.empty(len(r))
            for u in np.unique(b): i = np.where(b == u)[0]; n[i] = rng.choice(r[b == rng.choice(np.unique(b))], len(i))*rng.choice([-1, 1])
            X[k] = (s[0], s[1]+(n-r)*s[2], s[2])
        o.append(fit(X, q))
    o = np.array(o); keep(f'{tag}: period (days), error; minima (MJD, error)', [round(q[0], 1), round(o[:, 0].std(), 1), [[round(q[1]+k*q[0]), round((o[:, 1]+k*o[:, 0]).std()), day(q[1]+k*q[0])] for k in range(4)]]); return q, S
cut = {k: tuple(x[s[0] < 60676] for x in s) for k, s in S.items()}; joint(cut, 'all data before 2025'); q, S2 = joint(S, 'all data to November 2026')
joint({k: s for k, s in S.items() if k != 'Gaia'}, 'without Gaia')
def alone(names, T, turns=200):    # one minimum, its own day and depth; width from Gaia
    d = [tuple(x[abs(S2[k][0]-T) < 560] for x in S2[k]) for k in names]; d = [s for s in d if len(s[0]) >= 5]
    A = lambda T, s: np.c_[np.ones(len(s[0])), bell(s[0]-T)]/s[2][:, None]
    def rs(T, d): return np.concatenate([s[1]/s[2]-A(T[0], s)@np.linalg.lstsq(A(T[0], s), s[1]/s[2], rcond=None)[0] for s in d])
    T1 = least_squares(rs, [T], args=(d,), x_scale=[10], loss='soft_l1').x; o = []
    for _ in range(turns):
        X = []
        for s in d: b = np.floor(s[0]/30); i = np.concatenate([np.where(b == u)[0] for u in rng.choice(np.unique(b), len(np.unique(b)))]); X.append(tuple(x[i] for x in s))
        o.append(least_squares(rs, T1, args=(X,), x_scale=[10], loss='soft_l1').x[0])
    return T1[0], mid(o), d, A
for tag, names, ev in (('Gaia', ['Gaia'], (57872,)), ('ASAS-SN V', [k for k in S2 if k[:9] == 'ASAS-SN V'], (57872,)), ('ZTF and ASAS-SN g', [k for k in S2 if k != 'Gaia' and k[:9] != 'ASAS-SN V'], (59044, 60216))):
    for T in ev: r = alone(names, T); keep(f'{tag}: minimum near {day(T)[:4]}, day (MJD), 16 to 84 %', [round(r[0]), r[1], day(r[0])])
for c_ in 'gr':
    for T in (59044, 60216):
        T1, _, d, A = alone([f'ZTF {c_} 541'], T, 2); s = d[0]; M = A(T1, s); c, *_ = np.linalg.lstsq(M, s[1]/s[2], rcond=None); d_, er = -c[1]/c[0], np.linalg.inv(M.T@M)[1, 1]**.5/c[0]; keep(f'ZTF {c_} light curve {day(T)[:4]}: share of the pair\'s light lost, error, magnitudes', [round(d_, 3), round(er, 3), round(-2.5*np.log10(1-d_), 3)])

for c_, rid in (('g', '541120130'), ('r', '541120230')):      # the fall of 2026 against 2020 and 2023 at the same point of the cycle, for the days of the 'all data' fit and of Gaia alone
    o = []
    for T in ([q[1]+k*q[0] for k in (1, 2, 3)], [p[3]+k*p[2] for k in (1, 2, 3)]):
        i = (ref == rid) & (sg < 0); h = [np.median(lost[i & (abs(ta-t_-dt) < 60)]/bell(ta[i & (abs(ta-t_-dt) < 60)]-t_)) for t_, dt in zip(T, (-90, -90, -90))]; o.append(round(float(h[2]/np.mean(h[:2])), 2))
    keep(f'alerts {c_} 2026: light lost, as a share of that in 2020 and 2023 at 30 to 150 days before the minimum (two choices of the day)', o)
    i = (ref == rid) & (sg < 0) & (ta > 61339); full = np.mean([OUT[f'alerts {c_} {y_}: light lost against the reference image (mJy), error; day of minimum, error'][0] for y_ in ('2020', '2023')]); keep(f'alerts {c_} from 26 October to 25 November 2026: number, median light lost as a share of the full depth of 2020 and 2023', [int(i.sum()), round(float(np.median(lost[i])/full), 2)])

# ---- 4. ASAS-SN g, camera by camera, against 12 comparison stars
cmp_ = rows('comparison.csv'); ids = [k for k in cmp_[0] if k not in ('mjd_night', 'camera')]
def ratio(n, cam, f, w):        # median in the window / median in bright times, camera by camera, weighted mean
    o = []
    for c in np.unique(cam):
        i = (cam == c) & (n >= w[0]) & (n < w[1]) & np.isfinite(f); j = (cam == c) & (((n > 59450) & (n < 59760)) | ((n > 60620) & (n < 61000))) & np.isfinite(f)
        if i.sum() >= 5 and j.sum() >= 8: r = np.median(f[i])/np.median(f[j]); o.append((r, 1.25*np.hypot(f[i].std()/i.sum()**.5/np.median(f[i]), f[j].std()/j.sum()**.5/np.median(f[j]))))
    if not o: return np.nan, np.nan
    o = np.array(o).T; w_ = 1/o[1]**2; return (o[0]*w_).sum()/w_.sum(), w_.sum()**-.5
r = [x for x in asn if x['band'] == 'g']; tt, ff = col(r, 'bjd')-2400000.5, col(r, 'flux_mjy'); cc = np.array([x['camera'] for x in r]); key = sorted(set(zip(tt.astype(int), cc))); nv = np.array([k[0] for k in key]); cv = np.array([k[1] for k in key]); fv = np.array([np.median(ff[(tt.astype(int) == k[0]) & (cc == k[1])]) for k in key])
W = {'May to November 2020': (58970, 59170), 'June 2023 to January 2024': (60110, 60320), '2025': (60700, 61000), 'August to November 2026': (61270, 61372)}
for k, w in W.items():
    x = ratio(nv, cv, fv, w); o = np.array([ratio(col(cmp_, 'mjd_night'), np.array([y['camera'] for y in cmp_]), col(cmp_, s), w)[0] for s in ids]); o = o[np.isfinite(o)]
    keep(f'ASAS-SN g {k}: pair against its bright level, error; 12 other stars: median, lowest, highest', [round(x[0], 3), round(x[1], 3), round(np.median(o), 3), round(o.min(), 3), round(o.max(), 3)])
    if '2026' in k: i = (nv >= w[0]) & (nv < w[1]); print('    nights by camera', dict(zip(*np.unique(cv[i], return_counts=True))), 'days', nv[i].min(), nv[i].max(), 'mean depth there from Gaia alone, share of full', round(dip(nv[i].astype(float), *p[2:5]).mean(), 2))

# ---- 5. the pair, and the wobble that is not there
f = lambda s, k: float(pair[s][k]); par = [(f(s, 'parallax')-f(s, 'tentative_parallax_bias'), f(s, 'parallax_error')) for s in (V, N)]; w = [1/b**2 for _, b in par]; m = sum(x[0]*k for x, k in zip(par, w))/sum(w); s_ = sum(w)**-.5
keep('pair: parallaxes with Gaia\'s own correction (mas)', [[round(v, 3) for v in x] for x in par]); keep('pair: distance (parsecs), range', [round(1000/m), round(1000/(m+s_)), round(1000/(m-s_))])
keep('pair: separation (arcsec, astronomical units)', [round(float(np.hypot((pos(V)[0]-pos(N)[0])*cd, pos(V)[1]-pos(N)[1])*3600), 2), round(float(np.hypot((pos(V)[0]-pos(N)[0])*cd, pos(V)[1]-pos(N)[1])*3600)*1000/m)])
keep('pair: difference of motions (mas a year), errors', [[round(f(V, k)-f(N, k), 3), round(float(np.hypot(f(V, k+'_error'), f(N, k+'_error'))), 3)] for k in ('pmra', 'pmdec')])
keep('share of V in the pair\'s G light when bright', round(1/(1+10**(.4*(15.86-15.576))), 3))
r = [x for x in rows('gaia_positions.csv') if x['gaia_dr4'] == V]; ty = (col(r, 'mjd_tcb')-57936.375)/365.25; th = np.radians(col(r, 'scan_angle_deg')); al = col(r, 'along_scan_mas'); w = 1/np.hypot(col(r, 'error_mas'), .03); s, c = np.sin(th), np.cos(th); P = 1173.; ph = 2*np.pi*ty*365.25/P
A = np.c_[s, c, col(r, 'parallax_factor'), s*ty, c*ty]; Q1 = np.linalg.qr(A*w[:, None])[0]; Q2 = np.linalg.qr(np.c_[A, s*np.sin(ph), s*np.cos(ph), c*np.sin(ph), c*np.cos(ph)]*w[:, None])[0]; n = len(al)
def gain(x): r1 = x-Q1@(Q1.T@x); r2 = x-Q2@(Q2.T@x); return (r1@r1-r2@r2)/(r2@r2/(n-9))
x = al*w; left = (x-Q1@(Q1.T@x))*(n/(n-5))**.5; null = np.array([gain(rng.permutation(left)) for _ in range(4000)]); line = np.percentile(null, 99)
keep('positions: visits; gain from a 1,173-day circle; share of shuffled data that do as well', [n, round(gain(x), 1), round(float((null >= gain(x)).mean()), 2)])
def found(a, turns=2000):       # planted orbits seen edge-on, the hardest case
    h = 0
    for _ in range(turns): o, f0 = rng.uniform(0, 2*np.pi, 2); u = a*np.cos(ph+f0); h += gain(rng.permutation(left)+(u*np.sin(o)*s+u*np.cos(o)*c)*w) > line
    return h/turns
for M1 in (1.3, 1.6):
    for m2 in (.3, .4, .5): a = ((M1+m2)*(P/365.25)**2)**(1/3)*m*m2/(M1+m2); keep(f'positions: dark companion of {m2} Suns, star of {M1}: wobble (mas), share of planted ones found', [round(a, 3), round(found(a), 3)])
json.dump(OUT, open('results.json', 'w'), indent=1)
