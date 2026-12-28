"""verify.py: recounts the numbers on the page from the tables in this folder (under a minute, nothing to download).
Run: uv run --with numpy python verify.py"""
import csv, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
def read(*names):
    rows = [r for n in names for r in csv.DictReader(open(os.path.join(HERE, n)))]
    num = lambda v: float(v) if v else np.nan
    return {k: np.array([r[k] for r in rows]) if k in ('source_id', 'note') else np.array([num(r[k]) for r in rows]) for k in rows[0]}

R = read('orbits_round.csv')                                        # eccentricity below 0.15
S = read('orbits_stretched_1.csv', 'orbits_stretched_2.csv')        # above 0.15
P, e, rad, m = R['period_d'], R['e'], R['star_radius'], R['partner_min_mass']
# evidence of each star: large = dark for A_lnLR, C_lnLR_light, C_lnLR_position; large = light for B_index
EVIDENCE = {'first': 'A_lnLR', 'second': 'B_index', 'blind': 'C_lnLR_light', 'positions': 'C_lnLR_position'}
PLANTED = {n: read('planted_%s.csv' % f) for n, f in (('first', 'first'), ('second', 'second'), ('blind', 'blind_light'), ('positions', 'positions'))}
SIZE = np.array([.6, 1.05, 1.2, 2.01]); NS = 3                      # steps of the radius of the star
size = lambda r: np.clip(np.digitize(r, SIZE) - 1, 0, NS - 1)
GRID = np.arange(-15, 15.005, .01); FR = np.linspace(0, 1, 401)

def curve(x):
    """Smoothed distribution of the evidence x, with a floor for outliers"""
    h = max(.12, .9 * min(x.std(), np.subtract(*np.percentile(x, [75, 25])) / 1.34 + .15 * x.std()) * len(x) ** -.2)
    n = np.histogram(np.clip(x, -14.9, 14.9), np.append(GRID - .005, GRID[-1] + .005))[0]; k = np.exp(-.5 * (np.arange(-500, 501) * .01 / h) ** 2)
    n = np.convolve(n, k / k.sum(), 'same'); return .985 * n / n.sum() / .01 + .015 / 30
class Planted:
    """What dark and ordinary pairs look like in one analysis, by measured radius, and how far the partner's light moves the radius"""
    def __init__(s, t, blind_to_size=False):
        d, o = size(t['dark_radius']), size(t['ordinary_radius']); every = np.ones(len(d), bool)
        s.dark = [curve(t['dark_evidence'][every if blind_to_size else d == k]) for k in range(NS)]; s.lit = [curve(t['ordinary_evidence'][every if blind_to_size else o == k]) for k in range(NS)]
        s.move = np.array([np.bincount(d[o == k], minlength=NS) / (o == k).sum() for k in range(NS)])        # measured step -> step of the bare star
    def ratio(s, x, r):
        """ln(dark / ordinary) for evidence x at measured radius r"""
        k = size(r); out = np.full(len(x), np.nan)
        for j in range(NS):
            q = (k == j) & np.isfinite(x); y = np.clip(x[q], -14.9, 14.9); out[q] = np.log(np.interp(y, GRID, s.dark[j]) / np.interp(y, GRID, s.lit[j]))
        return out
def fit(l):
    """Most likely dark share, from ln(dark / ordinary) of each star"""
    return FR[np.log(np.outer(FR, np.exp(l)) + (1 - FR)[:, None] + 1e-300).sum(1).argmax()] if len(l) else 0.
def by_size(pl, l, r, bare=True):
    """Dark share in each step of radius, and over all; bare: ordinary pairs are counted at the radius of the star without its partner's light"""
    k = size(r); n = np.bincount(k, minlength=NS); f = np.array([fit(l[k == j]) for j in range(NS)]); d, o = f * n, (1 - f) * n
    if bare: o = o @ pl.move
    return np.append(d / np.maximum(d + o, 1e-9), d.sum() / n.sum())
def boot(fn, n, N=200, seed=5): g = np.random.default_rng(seed); return np.std([fn(g.integers(0, n, n)) for _ in range(N)], 0)
PL = {n: Planted(t) for n, t in PLANTED.items()}
L = {n: PL[n].ratio(R[c], rad) for n, c in EVIDENCE.items()}         # corrected evidence of every round star
row = lambda v, s=None: '  '.join('%3.0f' % (100 * a) if s is None else '%3.0f +-%2.0f' % (100 * a, 100 * b) for a, b in zip(v, v if s is None else s))
STEPS = ((0, .02), (.02, .05), (.05, .1), (.1, .15)); w = (P >= 16) & (P <= 100); cls = w & (e < .05)

def sizes(n, q=None):
    q = (cls if q is None else q) & np.isfinite(L[n]); l, r = L[n][q], rad[q]; return by_size(PL[n], l, r), boot(lambda i: by_size(PL[n], l[i], r[i]), len(l)), np.bincount(size(r), minlength=NS)
def share(n, q):
    """Dark share over all sizes, its error, number of stars. The fit is made in each step of radius and added up: small stars tell more, so one common fit would lean towards them"""
    q = q & np.isfinite(L[n]); l, r = L[n][q], rad[q]; f = lambda i: by_size(PL[n], l[i], r[i])[3]; return f(np.arange(len(l))), boot(f, len(l)), len(l)
def periods(n, lo, hi=50, N=200, seed=2):
    """How many times as common per factor of ten in period at lo-25 d as at 25-hi d (eccentricity below 0.1): dark partners, ordinary round pairs"""
    ok = np.isfinite(L[n]); c = np.log10(hi / 25) / np.log10(25 / lo); g = np.random.default_rng(seed)
    parts = [[(L[n][q], rad[q]) for q in ((P >= a) & (P < b) & (e >= x) & (e < y) & ok for x, y in STEPS[:3])] for a, b in ((lo, 25), (25, hi))]
    def one(pick):
        t = []
        for p in parts:
            d = o = 0
            for l, r in p: i = pick(len(l)); v = by_size(PL[n], l[i], r[i])[3] * len(i); d += v; o += len(i) - v
            t.append((d, o))
        return t[0][0] / t[1][0] * c, t[0][1] / t[1][1] * c
    return one(np.arange), np.std([one(lambda m: g.integers(0, m, g.poisson(m))) for _ in range(N)], 0)

def chances(lo=12, hi=100):
    """One chance of a dark partner per star (eccentricity below 0.1): mean of the light evidence plus the evidence from positions, with the share of the star's own step of eccentricity and radius"""
    import warnings
    with warnings.catch_warnings(): warnings.simplefilter('ignore'); light = np.nanmean(np.array([L[n] for n in ('first', 'second', 'blind')]), 0)
    t = np.clip(light + np.nan_to_num(L['positions']), -30, 30); out = np.full(len(P), np.nan)
    for a, b in STEPS[:3]:
        for j in range(NS):
            q = (P >= lo) & (P <= hi) & (e >= a) & (e < b) & (size(rad) == j) & np.isfinite(t); f = np.clip(fit(t[q]), .01, .99); x = np.exp(t[q]); out[q] = f * x / (f * x + 1 - f)
    return out
def flat_trials(n, N=1000, seed=7):
    """Planted classes as large as the real one, with ONE share for all sizes: how often is small minus large stars at least as big as seen?"""
    q = cls & np.isfinite(L[n]); r = rad[q]; v = by_size(PL[n], L[n][q], r); t = PLANTED[n]; g = np.random.default_rng(seed)
    x, y = PL[n].ratio(t['dark_evidence'], t['dark_radius']), PL[n].ratio(t['ordinary_evidence'], t['ordinary_radius']); D = []
    for _ in range(N):
        i = g.integers(0, len(x), len(r)); d = g.random(len(r)) < v[3]; u = by_size(PL[n], np.where(d, x[i], y[i]), np.where(d, t['dark_radius'][i], t['ordinary_radius'][i])); D.append(u[0] - u[2])
    return v[0] - v[2], (np.array(D) >= v[0] - v[2]).sum()
def planted_shares(n, f=.6):
    """Share that comes back in each step of radius when every size gets the share f: comparison ignores the radius | same radius | partner light removed too"""
    t = PLANTED[n]; rng = np.random.default_rng(1); d = rng.random(len(t['dark_radius'])) < f; x = np.where(d, t['dark_evidence'], t['ordinary_evidence']); r = np.where(d, t['dark_radius'], t['ordinary_radius']); z = Planted(t, True)
    return by_size(z, z.ratio(x, r), r, False), by_size(PL[n], PL[n].ratio(x, r), r, False), by_size(PL[n], PL[n].ratio(x, r), r)
def ignoring(n):
    """Real stars with templates that ignore the radius"""
    z = Planted(PLANTED[n], True); q = cls & np.isfinite(L[n]); return by_size(z, z.ratio(R[EVIDENCE[n]], rad)[q], rad[q], False)

def main():
    head = 'stars below 1.05 | 1.05-1.2 | above 1.2 Suns | all, in %'
    print('1. PLANTED TEST: every star size gets the same share of dark partners, 60%. What comes back,', head)
    for n, t in PLANTED.items():
        a, b, c = planted_shares(n); print('%-10s comparison ignores the radius: %s   same radius: %s   and partner light removed: %s' % (n, row(a), row(b), row(c)))
        z = Planted(t, True); k = size(t['dark_radius']); print('           dark pairs alone, comparison ignores the radius: %s   radius of an ordinary pair / its bare star: median %.2f' % ('  '.join('%3.0f' % (100 * fit(z.ratio(t['dark_evidence'], t['dark_radius'])[k == j])) for j in range(NS)), np.median(t['ordinary_radius'] / t['dark_radius'])))
    print('\n2. REAL STARS: eccentricity below 0.05, 16-100 d, smallest partner mass 0.45-0.8:', head)
    for n in L:
        v, s, c = sizes(n); u = ignoring(n); w0 = planted_shares(n)[0]; dv, k = flat_trials(n)
        print('%-10s corrected %s   (stars %s)   ignoring the radius: %s' % (n, row(v, s), ' '.join(map(str, c)), row(u)))
        print('           small minus large: %.0f points; one share for all sizes reaches this in %d of 1000 planted classes; uncorrected: %.0f points, of which a flat share gives %.0f' % (100 * dv, k, 100 * (u[0] - u[2]), 100 * (w0[0] - w0[2])))
    print('\n3. BY ECCENTRICITY (16-100 d)')
    for a, b in STEPS: print('%.2f-%.2f ' % (a, b), '  '.join('%s %3.0f +-%2.0f (%d)' % (n, *(100 * v for v in share(n, w & (e >= a) & (e < b))[:2]), share(n, w & (e >= a) & (e < b))[2]) for n in L))
    q = S['period_d'] >= 16; x = S['C_lnLR_light']
    big = S['partner_min_mass'] >= .75
    for lab, u in (('smallest mass below 0.75', q & ~big), ('smallest mass 0.75-0.8', q & big)): u = x[u & np.isfinite(x)]; print('above 0.15, blind analysis, light only, %s: %.1f +- %.1f (%d stars)' % (lab, 100 * fit(u), 100 * boot(lambda i: fit(u[i]), len(u)), len(u)))
    z = S['orbit_ratio'][q & big & (S['orbit_ratio_error'] < .05)]; print('   check of the heavy ones by positions: orbit ratio above 0.94 (1 = dark) for %d of %d, median %.2f' % ((z > .94).sum(), len(z), np.median(z)))
    print('eccentricity below 0.05 without smallest masses of 0.75-0.8 (%d of %d stars): ' % ((cls & (m >= .75)).sum(), cls.sum()), '  '.join('%s %3.0f +-%2.0f (%d)' % (n, *(100 * v for v in share(n, cls & (m < .75))[:2]), share(n, cls & (m < .75))[2]) for n in L))
    print('\n4. BY SMALLEST PARTNER MASS (e < 0.05, 16-100 d)')
    for a, b in ((.45, .5), (.5, .55), (.55, .6), (.6, .65), (.65, .8)): print('%.2f-%.2f ' % (a, b), '  '.join('%s %3.0f +-%2.0f (%d)' % (n, *(100 * v for v in share(n, cls & (m >= a) & (m < b))[:2]), share(n, cls & (m >= a) & (m < b))[2]) for n in L))
    print('\n5. PERIODS: per factor of ten in period, times as common as at 25-50 d')
    for n, lo in (('first', 16), ('second', 16), ('blind', 16), ('first', 10), ('second', 10)): v, s = periods(n, lo); print('%-7s %d-25 d: dark %.1f +- %.1f, ordinary round %.1f +- %.1f' % (n, lo, v[0], s[0], v[1], s[1]))
    N = read('orbits_per_period.csv'); a, b = N['period_from'], N['period_to']
    for c in 'ABC': u, v = N[c + '_all_orbits'][(a >= 16) & (b <= 25)].sum(), N[c + '_all_orbits'][(a >= 25) & (b <= 50)].sum(); print('orbits of any shape, analysis %s: %.2f' % (c, u / np.log10(25 / 16) / (v / np.log10(2))))
    print('\n6. ORBIT ON THE SKY / ORBIT FROM VELOCITIES (1 = the partner gives no light); eccentricity below 0.1, errors below 0.08')
    Q = read('white_dwarf_partners.csv'); g = (R['orbit_ratio_error'] < .08) & (e < .1); k = np.isin(R['source_id'], Q['source_id'])
    for n, x in (('dark by light', g & (R['A_p_dark'] > .8)), ('ordinary by light', g & (R['A_p_dark'] < .2)), ('in the list', g & k)):
        v, z = R['orbit_ratio'][x], R['orbit_ratio_error'][x]; h = 1 / z ** 2; print('%-18s %3d stars, median %.3f, mean %.3f +- %.3f, weighted mean %.3f +- %.3f; two red dwarfs of half the mass would give %.2f on average' % (n, len(v), np.median(v), v.mean(), v.std(ddof=1) / len(v) ** .5, (h * v).sum() / h.sum(), h.sum() ** -.5, np.nanmean(R['orbit_ratio_if_two'][x])))
    print('\n7. THE LIST: %d stars, %.1f-%.1f d' % (len(Q['source_id']), Q['period_d'].min(), Q['period_d'].max()))
    at = {s: i for i, s in enumerate(R['source_id'])}; i = np.array([at[s] for s in Q['source_id']]); c = chances(); print('chances agree with the table within %.3f; wrong ones expected %.1f; above 1.2 Suns %d stars, %.1f wrong; within 350 pc %d' % (np.abs(c[i] - Q['chance_dark']).max(), (1 - c[i]).sum(), (rad[i] >= 1.2).sum(), (1 - c[i])[rad[i] >= 1.2].sum(), (Q['distance_pc'] <= 350).sum()))
    for n in ('first', 'second', 'blind', 'positions'):
        p = np.full(len(P), np.nan)
        for a, b in STEPS[:3]:
            for j in range(NS): q = (P >= 12) & (e >= a) & (e < b) & (size(rad) == j) & np.isfinite(L[n]); f = np.clip(fit(L[n][q]), .01, .99); x = np.exp(L[n][q]); p[q] = f * x / (f * x + 1 - f)
        print('   by the %s evidence alone: %.1f wrong of the %d stars it covers' % (n, np.nansum(1 - p[i]), np.isfinite(p[i]).sum()))
    print('true partner masses known for %d, median %.2f, middle two thirds %.2f-%.2f' % (np.isfinite(Q['partner_mass']).sum(), np.nanmedian(Q['partner_mass']), *np.nanquantile(Q['partner_mass'], [.16, .84])))
    u = (P >= 12) & (e < .1) & ~np.isin(R['source_id'], Q['source_id']); print('same orbits outside the list with a chance of at least 0.8: %d, 0.5: %d' % ((u & (c >= .8)).sum(), (u & (c >= .5)).sum()))
    print('chance of 6307363571022853248 (far-ultraviolet, not in the list): %.2f' % c[at['6307363571022853248']])
    for n, D in (('list', Q), ('ordinary round pairs', read('gaia_tables_ordinary.csv'))): v = D['gaia_light_ratio']; u = D['gaia_white_dwarf_mark']; print("Gaia's own tables, %s: light of partner / star, %d stars, median %.3f; marked as white dwarf candidates %d of %d" % (n, np.isfinite(v).sum(), np.nanmedian(v), np.nansum(u), np.isfinite(u).sum()))
    t = read('period_test.csv'); x = t['chi2_gain_over_other']; print('\n8. WRONG PERIODS: published period better than every other one by 10 or more in chi2: %d of %d stars; median gain %.0f' % ((x >= 10).sum(), len(x), np.median(x)))
    T = read('eclipse_count_tess.csv'); r = T['round'] == 1; E = T['eclipses_expected']; F, B = T['flagged'], T['false_flags_expected']; y = T['eclipse_by_eye']; print('\n9. ECLIPSES IN TESS (12-100 d, smallest mass 0.45-0.65), seen / expected if every partner is ordinary')
    a, b = [(F[q] - B[q]).sum() for q in (r, ~r)]; x = a / E[r].sum() / (b / E[~r].sum()); s = x * np.hypot(np.sqrt(F[r].sum() + B[r].sum() / 4) / a, np.sqrt(F[~r].sum() + B[~r].sum() / 4) / b)
    print('automatic rule: round %.1f / %.1f (%d stars), stretched %.1f / %.1f (%d stars), ratio %.2f +- %.2f' % (a, E[r].sum(), r.sum(), b, E[~r].sum(), (~r).sum(), x, s))
    u, z = y[r].sum(), y[~r].sum(); t = u / E[r].sum() / (z / E[~r].sum()); print('judged by eye: round %d, stretched %d, ratio %.2f +- %.2f; flags not confirmed %d of %d' % (u, z, t, t * np.sqrt(1 / u + 1 / z), F.sum() - y.sum(), F.sum()))
    k = np.array([c[at[i]] if i in at else np.nan for i in T['source_id']]); k = np.where(r, k, np.nan); g = np.isfinite(k); d = (k * E)[g].sum() / E[g].sum(); print('the corrected shares predict a ratio of %.2f (%d round stars in the tables); the automatic count is %.1f sigma above it, and %.1f above 0.5' % (1 - d, g.sum(), (x - 1 + d) / s, (x - .5) / s))

if __name__ == '__main__': main()
