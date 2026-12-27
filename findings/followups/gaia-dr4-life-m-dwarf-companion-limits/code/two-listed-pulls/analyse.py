"""analyse.py : every number of the follow-up, from visits.csv, readings.csv, late_dwarfs.csv and stars.csv. Writes numbers.json and curves.csv. About twelve minutes on one processor.
Model of one visit: position at 2017.5 + proper motion + parallax + a colour term (Gaia's colour factor times a free number), all measured along
the scan. The apparent curve caused by the star's own radial motion is taken out first. On top of Gaia's stated errors an extra noise is fitted,
one value before 2018.5 and one after. 'Pull' adds a constant acceleration (2 numbers), 'pull + change' also its steady change (4 numbers)."""
import csv, json
import numpy as np
from scipy.optimize import minimize
from scipy.stats import chi2

RADIAL = 1 / (4.740470446 * 206264806.247)          # per year, for 1 km/s and 1 mas of parallax
JUP, EARTH = 1 / 1047.57, 1 / 332946.
STARS = {r['name']: r for r in csv.DictReader(open('stars.csv'))}
ROWS = {}
for r in csv.DictReader(open('visits.csv')):
    ROWS.setdefault(r['star'], []).append([float(r[k]) for k in ('year', 'telescope', 'sin_scan', 'cos_scan', 'parallax_factor', 'colour_factor', 'position_mas', 'error_mas')])


class Star:
    def __init__(self, name, a=None, plx=None):
        self.name = name
        self.a = np.array(ROWS[name]) if a is None else a
        self.year, self.tel, self.s, self.c, self.pf, self.cf, self.y, self.e = self.a.T
        self.t = self.year - 2017.5
        self.plx = plx
        if a is None:                                # remove the curve caused by radial motion
            v, y0, shift = float(STARS[name]['radial_velocity_kms']), self.y.copy(), 0.
            for _ in range(4):
                b = solve(self.design(''), y0 - shift, 1 / (self.e ** 2 + .01))[0]
                shift = -RADIAL * b[2] * v * self.t ** 2 * (b[3] * self.s + b[4] * self.c)
            self.y, self.plx = y0 - shift, b[2]
            self.a[:, 6] = self.y

    def keep(self, m):
        return Star(self.name, self.a[m].copy(), self.plx)

    def design(self, kind):
        s, c, t = self.s, self.c, self.t
        X = [s, c, self.pf, t * s, t * c, self.cf]
        if kind == '':
            X = X[:5]
        if 'pull' in kind:
            X += [s * t * t / 2, c * t * t / 2]
        if 'change' in kind:
            X += [s * t ** 3 / 6, c * t ** 3 / 6]
        return np.column_stack(X)


def solve(X, y, w):
    A = X.T @ (X * w[:, None])
    C = np.linalg.inv(A)
    return C @ (X.T @ (w * y)), C


def fit(X, y, e, era, start=None):
    """maximum likelihood over the extra noise of each era; the linear part is solved exactly"""
    def core(q):
        v = e ** 2 + np.exp(2 * np.clip(q, -6, 2))[era]
        b, C = solve(X, y, 1 / v)
        r = y - X @ b
        return .5 * (r * r / v).sum() + .5 * np.log(v).sum(), b, C, r, v
    q = np.full(era.max() + 1, np.log(.08)) if start is None else start
    for _ in range(2):
        q = minimize(lambda x: core(x)[0], q, method='Nelder-Mead', options=dict(xatol=2e-3, fatol=1e-3, maxiter=900)).x
    L, b, C, r, v = core(q)
    return dict(L=L, b=b, C=C, r=r, v=v, q=q, noise=np.exp(np.clip(q, -6, 2)))


def eras(d, *cuts):
    e = np.digitize(d.year, cuts)
    return np.unique(e, return_inverse=True)[1]


def pull(d, *cuts, change=False):
    cuts = cuts or (2018.5,)
    era = eras(d, *cuts)
    L = fit(d.design('colour'), d.y, d.e, era)
    A = fit(d.design('pull'), d.y, d.e, era, L['q'])
    S = 2 * (L['L'] - A['L'])
    out = dict(visits=len(d.t), S=S, p=chi2.sf(S, 2), pull=A['b'][6:8], error=np.sqrt(np.diag(A['C'])[6:8]), noise=A['noise'], straight=L, curved=A)
    if change:
        J = fit(d.design('pull change'), d.y, d.e, era, A['q'])
        out.update(S4=2 * (L['L'] - J['L']), p4=chi2.sf(2 * (L['L'] - J['L']), 4), p_change=chi2.sf(2 * (A['L'] - J['L']), 2), J=J)
    return out


def orbit_xy(t_yr, P, e=0., phase=0.):
    M = 2 * np.pi * (t_yr * 365.25 / P - phase)
    M = np.mod(M + np.pi, 2 * np.pi) - np.pi
    E = M + e * np.sin(M)
    for _ in range(15):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)


def orbit_columns(d, P, e=0., phase=0.):
    X, Y = orbit_xy(d.t, P, e, phase)
    return np.column_stack([d.s * X, d.s * Y, d.c * X, d.c * Y])      # columns for B, G, A, F


def size_tilt(b):
    """semi-major axis (mas) and tilt (deg) from B, G, A, F"""
    B, G, A, F = b
    r1, r2 = np.hypot(A + G, B - F), np.hypot(A - G, B + F)
    return (r1 + r2) / 2, np.degrees(np.arccos((r1 - r2) / (r1 + r2)))


def companion(a_mas, P, plx, ms):
    """mass (Suns) of a dark companion from the star's orbit; iterated because the star's mass is not much larger"""
    a = a_mas / plx
    m = a * (ms / (P / 365.25)) ** (2 / 3)
    for _ in range(30):
        m = a * ((ms + m) / (P / 365.25)) ** (2 / 3)
    return m


class Search:
    """circular orbits on a period grid, noise fixed; gain in chi-squared over the straight path"""
    def __init__(self, d, v, periods):
        self.sw = 1 / np.sqrt(v)
        self.B = np.linalg.qr(d.design('colour') * self.sw[:, None])[0]
        self.P = periods
        self.U = np.array([np.linalg.qr(self.clean(orbit_columns(d, P) * self.sw[:, None]))[0] for P in periods])

    def clean(self, x):
        return x - self.B @ (self.B.T @ x)

    def project(self, y):
        return np.einsum('kij,i->kj', self.U, self.clean(self.sw * y))

    def gain(self, y):
        return (self.project(y) ** 2).sum(1)


N = {}
rng = np.random.default_rng(20261227)
fmt = lambda x: np.round(np.asarray(x, float), 4).tolist()

# ---------------------------------------------------------------- 1. DENIS J1048-3956: how good is the listed pull?
D = Star('DENIS J1048-3956')
D0 = dict(b=solve(D.design('colour'), D.y, 1 / (D.e ** 2 + .01))[0])
CURVES = []
n = N['DENIS J1048-3956'] = {}
full = pull(D, change=True)
z = np.abs(full['curved']['r']) / np.sqrt(full['curved']['v'])
worst = int(z.argmax())
three_days = D.year < D.year[0] + .15
cases = {'all visits': np.ones(len(D.t), bool), 'without the most deviant visit': np.arange(len(D.t)) != worst,
         'without the first visit': np.arange(len(D.t)) > 0, 'without the first three visits': np.arange(len(D.t)) > 2,
         'without the visits before 2015.2': D.year > 2015.2}
print('DENIS J1048-3956: first visits', D.year[:8].round(3), 'most deviant', D.year[worst].round(3), '%.1f sigma' % z.max())
for lab, m in cases.items():
    q = D.keep(m)
    two, own = pull(q, change=True), None
    n[lab] = dict(visits=two['visits'], S=round(two['S'], 2), p=float('%.2g' % two['p']), pull=fmt(two['pull']), error=fmt(two['error']), p_pull_and_change=float('%.2g' % two['p4']))
    if (q.year < 2015.2).sum() > 3:
        own = pull(q, 2015.2, 2018.5, change=True)
        n[lab]['early visits with their own noise'] = dict(S=round(own['S'], 2), p=float('%.2g' % own['p']), noise=fmt(own['noise']), p_pull_and_change=float('%.2g' % own['p4']))
    print('  %-34s' % lab, json.dumps(n[lab]))

late = [r for r in csv.DictReader(open('late_dwarfs.csv'))]
others = [r for r in late if r['name'] not in ('LP 368-128', 'LP 666-9', 'LP 655-48')]
strongest = max(others, key=lambda r: float(r['listed_pull_snr']))
n['how it was picked'] = dict(single_dwarfs_M6_or_later=len(late), without_the_three_with_orbits=len(others), strongest_of_these=strongest['name'], listed_snr=float(strongest['listed_pull_snr']),
                              chance_for_the_strongest={k: round(1 - (1 - n[k]['p']) ** len(others), 2) for k in ('all visits', 'without the most deviant visit')})
print('  picked', n['how it was picked'])

# is chi-squared the right yardstick? noise-only stars with the same visits
L = full['straight']
S0 = []
for _ in range(1500):
    y = rng.normal(size=len(D.t)) * np.sqrt(L['v'])
    q = D.keep(np.ones(len(D.t), bool)); q.y = y
    era = eras(q, 2018.5)
    l = fit(q.design('colour'), y, q.e, era, L['q']); a = fit(q.design('pull'), y, q.e, era, l['q'])
    S0.append(2 * (l['L'] - a['L']))
S0 = np.array(S0)
n['simulated chance of a pull this strong (all visits)'] = float(np.mean(S0 >= full['S']))
n['simulated 1 in 20 level of S (chi-squared says 5.99)'] = round(float(np.percentile(S0, 95)), 2)
print('  simulated chance', n['simulated chance of a pull this strong (all visits)'], '95% level', n['simulated 1 in 20 level of S (chi-squared says 5.99)'])

# why Gaia's table has 5.9: are the nine CCD readings of one visit independent?
R_ = np.array([[float(x) for x in r.values()] for r in csv.DictReader(open('readings.csv'))])
g, yr, sn, cn, pf, cf, y, e = R_.T
g = g.astype(int); t = yr - 2017.5
b0 = D0['b']; y = y + RADIAL * D.plx * float(STARS[D.name]['radial_velocity_kms']) * t * t * (b0[3] * sn + b0[4] * cn)
X0 = np.column_stack([sn, cn, pf, t * sn, t * cn, cf]); X1 = np.column_stack([X0, sn * t * t / 2, cn * t * t / 2])
late = (yr > 2018.5).astype(int); late_v = np.zeros(g.max() + 1, int); late_v[g] = late

def readings(q, X, shared, full=False):
    v = e ** 2 + np.exp(2 * np.clip(q[late], -7, 2)); w = 1 / v
    A = X.T @ (X * w[:, None]); u = X.T @ (w * y); L = .5 * (w * y * y).sum() + .5 * np.log(v).sum()
    if shared:                                       # one more error per visit, the same for all its readings
        S = np.exp(2 * np.clip(q[2:][late_v], -7, 2)); W = np.bincount(g, w); yg = np.bincount(g, w * y)
        Xg = np.column_stack([np.bincount(g, w * X[:, k]) for k in range(X.shape[1])]); f = S / (1 + S * W)
        A = A - Xg.T @ (Xg * f[:, None]); u = u - Xg.T @ (f * yg); L += .5 * np.log(1 + S * W).sum() - .5 * (f * yg * yg).sum()
    b = np.linalg.solve(A, u); L -= .5 * u @ b
    return (L, b, np.linalg.inv(A)) if full else L

n['single CCD readings'] = dict(readings=len(y), visits=int(g.max()) + 1)
for lab, shared in (('all independent', False), ('with an error shared by the readings of a visit', True)):
    q, r = np.full(4 if shared else 2, np.log(.08)), []
    for X in (X0, X1):
        for _ in range(3):
            q = minimize(readings, q, args=(X, shared), method='Nelder-Mead', options=dict(xatol=2e-3, fatol=1e-3, maxiter=2000)).x
        r.append(readings(q, X, shared, True))
    S = 2 * (r[0][0] - r[1][0])
    n['single CCD readings'][lab] = dict(S=round(S, 1), p=float('%.2g' % chi2.sf(S, 2)), pull=fmt(r[1][1][6:]), error=fmt(np.sqrt(np.diag(r[1][2])[6:])), log_likelihood=round(-r[0][0], 1), noise=fmt(np.exp(q)))
    print('  readings,', lab, n['single CCD readings'][lab])

# ---------------------------------------------------------------- 2. the comparison stars and the two known orbits
grid = 1 / np.arange(1 / 4000., 1 / 40., .1 / (5.2 * 365.25))
N['comparison stars, chance of the pull'] = {}
for name, r in STARS.items():
    if r['role'] == 'comparison':
        d = Star(name); q = pull(d)
        z_ = np.abs(q['curved']['r']) / np.sqrt(q['curved']['v'])
        if z_.max() > 4.5:
            d = d.keep(z_ < 4.5); q = pull(d)
        N['comparison stars, chance of the pull'][name] = dict(visits=len(d.t), S=round(q['S'], 1), p=round(q['p'], 3))
print('comparison stars', json.dumps(N['comparison stars, chance of the pull']))
for name, want in (('LP 655-48', 1158), ('LP 368-128', 1623)):
    d = Star(name); q = pull(d); s = Search(d, q['straight']['v'], grid)
    z_ = np.abs(q['curved']['r']) / np.sqrt(q['curved']['v'])
    g = s.gain(d.y); k = g.argmax()
    # noise refitted with the orbit in the model
    X = np.column_stack([d.design('colour'), orbit_columns(d, grid[k])]); f = fit(X, d.y, d.e, eras(d, 2018.5))
    s = Search(d, f['v'], np.arange(600., 4000., 2.)); g = s.gain(d.y); P = s.P[g.argmax()]
    b = solve(np.column_stack([d.design('colour'), orbit_columns(d, P)]), d.y, 1 / f['v'])[0][6:]
    a, i = size_tilt(b)
    N[name] = dict(period_days=float(P), radius_mas=round(a, 3), tilt_deg=round(i, 1), listed_period_days=want)
    print(name, N[name], 'largest residual', z_.max().round(1))

# ---------------------------------------------------------------- 3. DENIS J1048: the 62.7-day orbit in the machine-readable table, and limits
listed = dict(P=62.712, a=.138, tilt=89.912)
v = full['straight']['v']
s = Search(D, v, np.linspace(62.712 - .47, 62.712 + .47, 41))
g0 = s.gain(D.y).max()
def planted(P, a, ci, e, y0, k=1):
    X, Y = orbit_xy(D.t, P, e, rng.random())
    w, O = rng.uniform(0, 2 * np.pi, 2)
    cw, sw, cO, sO = np.cos(w), np.sin(w), np.cos(O), np.sin(O)
    A, B, F, G = cw * cO - sw * sO * ci, cw * sO + sw * cO * ci, -sw * cO - cw * sO * ci, -sw * sO + cw * cO * ci
    return y0 + a * (D.s * (B * X + G * Y) + D.c * (A * X + F * Y))
sims = np.array([s.gain(planted(listed['P'], listed['a'], np.cos(np.radians(listed['tilt'])), 0., rng.normal(size=len(D.t)) * np.sqrt(v))).max() for _ in range(2000)])
S_all = Search(D, v, grid); ga = S_all.gain(D.y)
null = np.array([S_all.gain(rng.normal(size=len(D.t)) * np.sqrt(v)).max() for _ in range(1000)])
n['listed 62.7-day orbit'] = dict(gain=round(g0, 1), expected_if_real=round(float(np.median(sims)), 1), one_in_ten_below=round(float(np.percentile(sims, 10)), 1), share_of_planted_orbits_with_less_gain=float(np.mean(sims <= g0)))
n['period search'] = dict(best_period=round(float(grid[ga.argmax()]), 1), gain=round(float(ga.max()), 1), chance=float(np.mean(null >= ga.max())))
print('  listed orbit', n['listed 62.7-day orbit'], n['period search'])

n['limits, Earth masses found 9 times in 10'] = {}
ms = float(STARS['DENIS J1048-3956']['star_mass_suns'])
for lab, cuts in (('two noise values', (2018.5,)), ('early visits with their own noise', (2015.2, 2018.5))):
    F = fit(D.design('colour'), D.y, D.e, eras(D, *cuts)); s = Search(D, F['v'], grid)
    line = np.percentile([s.gain(rng.normal(size=len(D.t)) * np.sqrt(F['v'])).max() for _ in range(1000)], 99)
    p0 = s.project(D.y); am = np.logspace(-2.5, 1.5, 200); res = {}
    for P in (63, 100, 160, 250, 365, 460, 560, 620, 680, 750, 850, 1000, 1150, 1300, 1500, 1700, 2000, 2300, 2700, 3200):
        need = []
        for _ in range(400):
            f = planted(P, 1., rng.uniform(-1, 1), rng.uniform(0, .5), 0.)
            pf = s.project(f)
            g = ((pf ** 2).sum(1)[:, None] * am ** 2 + 2 * (pf * p0).sum(1)[:, None] * am + (p0 ** 2).sum(1)[:, None]).max(0)
            low = np.flatnonzero(g < line)
            need.append(am[min(low[-1] + 1, len(am) - 1)] if len(low) else am[0])
        CURVES.append((('limit, ' + lab), P, np.nan))
        res[P] = round(float(np.percentile([companion(x, P, D.plx, ms) for x in need], 90)) / EARTH, 1); CURVES[-1] = ('limit, ' + lab, P, res[P])
    n['limits, Earth masses found 9 times in 10'][lab] = dict(detection_line=round(float(line), 1), **{str(k): v_ for k, v_ in res.items()})
    print('  limits', lab, n['limits, Earth masses found 9 times in 10'][lab])

# ---------------------------------------------------------------- 4. LP 666-9
R = Star('LP 666-9'); n = N['LP 666-9'] = {}
f = pull(R, change=True)
zz = np.abs(f['J']['r']) / np.sqrt(f['J']['v']); bad = int(zz.argmax()); near = np.flatnonzero((np.abs(R.year - R.year[bad]) < .02) & (np.arange(len(R.t)) != bad))
print('LP 666-9 most deviant visit', R.year[bad].round(3), 'telescope', R.tel[bad], '%.1f sigma; residual %.2f mas; neighbours' % (zz[bad], f['J']['r'][bad]), [(R.year[k].round(4), R.tel[k], f['J']['r'][k].round(2)) for k in near])
R1 = R.keep(np.arange(len(R.t)) != bad)
for lab, q in (('all visits', R), ('without the bad visit', R1), ('without the bad visit and all visits before 2015.2', R1.keep(R1.year > 2015.2))):
    x = pull(q, change=True)
    n[lab] = dict(visits=len(q.t), S=round(x['S'], 1), p=float('%.1g' % x['p']), pull=fmt(x['pull']), error=fmt(x['error']), S_pull_and_change=round(x['S4'], 1), p_change=float('%.1g' % x['p_change']))
    print('  %-52s' % lab, json.dumps(n[lab]))

# leave out six visits in a row, everywhere in turn
for d in (D, R1):
    k0 = len(d.t); p = []
    for a in range(0, k0 - 5):
        m = np.ones(k0, bool); m[a:a + 6] = False
        x = pull(d.keep(m)); p.append(x['p']); CURVES.append(('six visits left out, ' + d.name, d.year[a:a + 6].mean(), x['p']))
    p = np.array(p); N[d.name]['six visits in a row left out'] = dict(first_six=float('%.2g' % p[0]), largest_p_when_the_first_visit_stays=float('%.2g' % p[1:].max()), median=float('%.2g' % np.median(p)), largest=float('%.2g' % p.max()))
    print('  six in a row left out,', d.name, N[d.name]['six visits in a row left out'])
for d in (D, R1):                                     # each of Gaia's two telescopes alone
    N[d.name]['one telescope alone'] = {}
    for k in (1, 2):
        x = pull(d.keep(d.tel == k), change=True)
        N[d.name]['one telescope alone'][str(k)] = dict(visits=x['visits'], p=float('%.1g' % x['p']), pull=fmt(x['pull']), error=fmt(x['error']), p_pull_and_change=float('%.1g' % x['p4']))
    print('  one telescope alone,', d.name, json.dumps(N[d.name]['one telescope alone']))
n['days covered'] = round(float((R.year[-1] - R.year[0]) * 365.25)); N['DENIS J1048-3956']['days covered'] = round(float((D.year[-1] - D.year[0]) * 365.25))

def bic(q, X, start=None, extra=0):
    F = fit(X, q.y, q.e, eras(q, 2018.5), start)
    return 2 * F['L'] + (X.shape[1] + 2 + extra) * np.log(len(q.t)), F
q = R1
b0, F0 = bic(q, q.design('colour')); b1, F1 = bic(q, q.design('pull')); b2, F2 = bic(q, q.design('pull change'))
PP = np.geomspace(900, 20000, 140)
fits = [bic(q, np.column_stack([q.design('colour'), orbit_columns(q, P)]), F2['q'], 1) for P in PP]
bc = np.array([x[0] for x in fits]); k = bc.argmin()
n['BIC against a straight path'] = {'constant pull': round(b1 - b0, 1), 'pull with a steady change': round(b2 - b0, 1), 'best circular orbit': round(bc[k] - b0, 1), 'its period': round(float(PP[k]))}
print('  BIC', n['BIC against a straight path'])

# best orbit at each period, any eccentricity up to 0.95, noise fixed; and the lightest dark companion among orbits that fit about as well
sw = 1 / np.sqrt(F2['v']); B_ = np.linalg.qr(q.design('colour') * sw[:, None])[0]; y_ = sw * q.y; y_ = y_ - B_ @ (B_.T @ y_)
Pg = np.r_[1000:1400:100, 1400:2000:25, np.geomspace(2000, 20000, 20)]; prof, light = [], []
for P in Pg:
    best = 0
    for e_ in np.arange(0, .96, .05):
        for h in (np.arange(0, 1, .02) if e_ else (0.,)):
            M = orbit_columns(q, P, e_, h) * sw[:, None]; M = M - B_ @ (B_.T @ M)
            H = M.T @ M; sc = np.sqrt(np.diag(H))
            try:
                K = np.linalg.cholesky(H / np.outer(sc, sc))
            except np.linalg.LinAlgError:
                continue
            u = np.linalg.solve(K, M.T @ y_ / sc); best = max(best, u @ u)
            if u @ u > 55:
                dz = .7 * np.column_stack([np.zeros(4), rng.normal(size=(4, 40))]); x = np.linalg.solve(K.T, u[:, None] + dz) / sc[:, None]
                light.append(np.column_stack([companion(size_tilt(x)[0], P, q.plx, .079) / JUP, u @ u - (dz ** 2).sum(0)]))
    prof.append(best); CURVES.append(('orbit fit, LP 666-9', P, best))
prof = np.array(prof); light = np.vstack(light); above = prof.max() - prof
n['best orbit at each period, chi-squared above the best'] = {str(int(round(P))): round(float(x), 1) for P, x in zip(Pg, above)}
n['shortest period within chi-squared 9 of the best'] = float(Pg[above < 9].min())
n['lightest dark companion within chi-squared 9 of the best, Jupiter masses'] = round(float(light[light[:, 1].max() - light[:, 1] < 9, 0].min()), 2)
print('  profile', n['best orbit at each period, chi-squared above the best'], n['shortest period within chi-squared 9 of the best'], n['lightest dark companion within chi-squared 9 of the best, Jupiter masses'])

# period and mass if ONE DARK companion causes it. For each (P, e, phase) the orbit's four size numbers have a normal distribution; draws from it are
# reweighted to a prior that is flat in log(size) and random in direction: weight 1/(a^4 sin^2 tilt).
def posterior(P_lim, m_power, count=100000, draws=40, e_max=.95):
    v = F2['v']; sw = 1 / np.sqrt(v); B = np.linalg.qr(q.design('colour') * sw[:, None])[0]; y = sw * q.y; y = y - B @ (B.T @ y)
    out, BEST = [], -1e300
    for number in range(count):
        P = np.exp(rng.uniform(*np.log(P_lim))); e = rng.uniform(0, e_max)
        M = orbit_columns(q, P, e, rng.random()) * sw[:, None]; M = M - B @ (B.T @ M)
        H = M.T @ M; sc = np.sqrt(np.diag(H)); 
        try:
            K = np.linalg.cholesky(H / np.outer(sc, sc))
        except np.linalg.LinAlgError:
            continue
        u = np.linalg.solve(K, M.T @ y / sc); lnZ = .5 * u @ u - np.log(np.diag(K)).sum() - np.log(sc).sum()
        x = np.linalg.solve(K.T, u[:, None] + rng.normal(size=(4, draws))) / sc[:, None]
        a, tilt = size_tilt(x)
        m = companion(a, P, q.plx, .079) / JUP
        w = np.where((m > .03) & (m < 80), 1 / (a ** 4 * np.sin(np.radians(tilt)) ** 2), 0.) * m ** m_power
        lw = lnZ + np.log(np.maximum(w, 1e-300)); BEST = max(BEST, lw.max()); i = lw > BEST - 16        # dropped only after the prior is in
        if i.any():
            out.append(np.column_stack([np.full(i.sum(), P), np.full(i.sum(), e), m[i], tilt[i], lw[i], np.full(i.sum(), number)]))
    o = np.vstack(out); w = np.exp(o[:, 4] - o[:, 4].max()); per = np.bincount(o[:, 5].astype(int), w); eff = per.sum() ** 2 / (per ** 2).sum()
    def pct(x, ps):
        j = np.argsort(x); cw = np.cumsum(w[j]) / w.sum(); return [float('%.3g' % np.interp(p, cw, x[j])) for p in ps]
    r = {lab: dict(zip(('2.5%', '5%', '16%', '50%', '84%', '97.5%'), pct(o[:, c], (.025, .05, .16, .5, .84, .975)))) for c, lab in ((0, 'period_days'), (2, 'mass_jupiter'), (3, 'tilt_deg'))}
    r['effective number of orbits'] = round(float(eff)); return r
n['if one dark companion'] = {}
for lab, lim, pw in (('mass prior flat in log', (700, 20000), 0), ('mass prior flat in log, periods to 100,000 days', (700, 1e5), 0), ('mass prior flat', (700, 20000), 1)):
    n['if one dark companion'][lab] = posterior(lim, pw)
    print('  if one dark companion,', lab, json.dumps(n['if one dark companion'][lab]))

# ---------------------------------------------------------------- 5. LP 666-9: do the two telescopes agree, and what does the visit left out change?
def apart(d, kind, alone, count):
    """gain in 2 ln(likelihood) when each telescope may have its own pull, and how often noise alone gives as much. alone: each telescope also has its own
    position, motion, parallax, colour term and noise, as if fitted without the other"""
    era, X, one = eras(d, 2018.5), d.design(kind), (d.tel == 1)[:, None]
    if alone:
        era = np.unique(era * 2 + (d.tel == 2), return_inverse=True)[1]
    base = np.column_stack([X[:, :6] * one, X[:, :6] * ~one]) if alone else X[:, :6]
    same, own = np.column_stack([base, X[:, 6:]]), np.column_stack([base, X[:, 6:] * one, X[:, 6:] * ~one])
    def gain(y, start=None):
        a = fit(same, y, d.e, era, start); return 2 * (a['L'] - fit(own, y, d.e, era, a['q'])['L']), a
    g, a = gain(d.y)
    sims = np.array([gain(same @ a['b'] + rng.normal(size=len(d.t)) * np.sqrt(a['v']), a['q'])[0] for _ in range(count)])
    return dict(gain=round(g, 1), for_numbers=X.shape[1] - 6, simulated_chance=float(np.mean(sims >= g)), simulated_stars=count)
n['difference between the two telescopes'] = {
    'constant pull, each telescope fitted alone': apart(R1, 'pull', True, 1000),
    'pull with a steady change, each telescope fitted alone': apart(R1, 'pull change', True, 1000),
    'pull with a steady change, same position, motion and parallax': apart(R1, 'pull change', False, 1000),
    'the same without the two visits of October 2014': apart(R1.keep(R1.year > 2014.85), 'pull change', False, 1000)}
print('  two telescopes', json.dumps(n['difference between the two telescopes']))

def profile(d, periods):
    """2 ln(likelihood) of the best orbit at each period, any eccentricity up to 0.95, with the noise fitted again for each orbit"""
    era, C, out = eras(d, 2018.5), d.design('colour'), []
    q0 = fit(d.design('pull change'), d.y, d.e, era)['q']
    for P in periods:
        M = [orbit_columns(d, P, e_, h) for e_ in np.arange(0, .96, .05) for h in (np.arange(0, 1, .02) if e_ else (0.,))]
        best, q = np.inf, q0
        for _ in range(4):                           # best orbits for this noise, then the noise for these orbits, and again
            sw = 1 / np.sqrt(d.e ** 2 + np.exp(2 * np.clip(q, -6, 2))[era]); B = np.linalg.qr(C * sw[:, None])[0]; y = sw * d.y; y = y - B @ (B.T @ y); g = np.zeros(len(M))
            for i, m in enumerate(M):
                m = m * sw[:, None]; m = m - B @ (B.T @ m); H = m.T @ m; sc = np.sqrt(np.diag(H))
                try:
                    u = np.linalg.solve(np.linalg.cholesky(H / np.outer(sc, sc)), m.T @ y / sc); g[i] = u @ u
                except np.linalg.LinAlgError:
                    pass
            old = best
            for i in np.argsort(-g)[:4]:
                try:
                    f = fit(np.column_stack([C, M[i]]), d.y, d.e, era, q)
                except np.linalg.LinAlgError:
                    continue
                if f['L'] < best:
                    best, q = f['L'], f['q']
            if best > old - .05:
                break
        out.append(2 * best)
    return np.array(out)
Pg = np.r_[1200:1801:50, 2000, 2500, 3500]
for lab, d in (('without the bad visit', R1), ('all visits', R)):
    x = profile(d, Pg); n['best orbit at each period with the noise fitted again, ' + lab] = {str(int(P)): round(float(v_), 1) for P, v_ in zip(Pg, x - x.min())}
    print('  noise fitted again,', lab, n['best orbit at each period with the noise fitted again, ' + lab])

# ---------------------------------------------------------------- 6. the small chances, from simulated noise instead of chi-squared
def rare(d, small, big, count=1000):
    """chance that noise alone gains as much as the star does. For each simulated star the part that looks like a pull is taken out; then the size of
    a pull (in a random direction) that gives the star's gain is found, and noise reaches that size with a chance known exactly"""
    era, X0, X1 = eras(d, 2018.5), d.design(small), d.design(big); k = X1.shape[1] - X0.shape[1]
    a = fit(X0, d.y, d.e, era); g = 2 * (a['L'] - fit(X1, d.y, d.e, era, a['q'])['L']); v = a['v']
    K, p = np.linalg.cholesky(solve(X1, d.y, 1 / v)[1][-k:, -k:]), []
    for _ in range(count):
        y = rng.normal(size=len(d.t)) * np.sqrt(v); y = y - X1[:, -k:] @ solve(X1, y, 1 / v)[0][-k:]
        u = rng.normal(size=k); shape = X1[:, -k:] @ (K @ u) / np.sqrt(u @ u); size = np.sqrt(g)
        for _ in range(12):
            f0 = fit(X0, y + size * shape, d.e, era, a['q']); S = 2 * (f0['L'] - fit(X1, y + size * shape, d.e, era, f0['q'])['L'])
            if abs(S - g) < .02:
                break
            size *= np.clip(np.sqrt(g / max(S, 1e-3)), .5, 2)
        p.append(chi2.sf(size ** 2, k))
    return dict(gain=round(g, 1), chi_squared=float('%.2g' % chi2.sf(g, k)), simulated=float('%.2g' % np.mean(p)), error=float('%.1g' % (np.std(p) / count ** .5)))
N['small chances from simulated noise'] = {'DENIS J1048-3956, pull, all visits': rare(D, 'colour', 'pull'), 'LP 666-9, pull, all visits': rare(R, 'colour', 'pull'),
    'LP 666-9, pull, without the bad visit': rare(R1, 'colour', 'pull'), 'LP 666-9, change of the pull, all visits': rare(R, 'pull', 'pull change')}
print('small chances', json.dumps(N['small chances from simulated noise']))

with open('curves.csv', 'w') as f:
    f.write('curve,x,y\n' + ''.join('"%s",%.6g,%.6g\n' % c for c in CURVES))
json.dump(N, open('numbers.json', 'w'), indent=1)
