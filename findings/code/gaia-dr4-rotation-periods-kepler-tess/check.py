"""Prints the numbers on the page from the attached tables: uv run --with numpy python check.py   (a few seconds)

A Gaia period "fits" when it lies within 20% of the reference period, of half of it or of twice it (the rule of Distefano et al. 2026).
Chance: the same test with the periods exchanged between stars. Share beyond chance: (fits - chance) / (1 - chance)."""
import csv, glob, os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(1)

def table(pattern):
    rows = [r for f in sorted(glob.glob(pattern)) for r in csv.DictReader(open(f))]
    return {k: np.array([r[k] for r in rows]) for k in rows[0]}

def fits(p, ref, tol=0.2):
    r = p / ref
    return (abs(r - 1) < tol) | (abs(2 * r - 1) < tol) | (abs(r / 2 - 1) < tol)

# ---------------------------------------------------------------- Kepler: 6,200 stars
k = table('kepler_stars.csv')
P, K, T, lf = (k[c].astype(float) for c in ('gaia_period_d', 'santos_period_d', 'teff_k', 'log10_fap_full_series'))
print('KEPLER', len(P), 'stars; classes', {c: int((k['class'] == c).sum()) for c in 'GSB'}, '; the two Kepler lists differ by at most %.3f' % abs(K / k['mcquillan_period_d'].astype(float) - 1).max())
group = np.digitize(np.nan_to_num(T, nan=5500), [4000, 4750, 5500, 6250])   # periods are exchanged between stars of similar temperature

def kepler_chance(m, ref, tol):
    """for each star of m: share of the Kepler periods of similar stars (taken from ref) that its Gaia period would fit"""
    c = np.zeros(len(P))
    for g in np.unique(group[m]):
        i = np.flatnonzero(m & (group == g)); s = np.sort(K[ref & (group == g)])
        for h in (1, 0.5, 2):
            c[i] += (np.searchsorted(s, P[i] / (h * (1 - tol))) - np.searchsorted(s, P[i] / (h * (1 + tol)))) / len(s)
    return c[m]

def kepler(name, m, ref=None):
    out = f'{name:32s} N {m.sum():5d}'
    for tol in (0.2, 0.1, 0.05):
        o, c = fits(P, K, tol)[m], kepler_chance(m, P > 0 if ref is None else ref, tol)
        w = np.where(o, 0, 1 / (1 - c))   # each misfit stands for 1/(1-c) wrong periods, because a share c of them fits by chance
        e = np.std([w[rng.integers(0, len(w), len(w))].mean() for _ in range(300)])
        out += f' | {100*tol:2.0f}%: fits {o.mean():.4f} chance {c.mean():.3f} not the star\'s {w.mean():.3f}+-{e:.3f}'
    print(out)

r = P / K
print('same %.3f, half %.3f, twice %.3f, none %.3f' % tuple(x.mean() for x in (abs(r - 1) < .2, abs(2 * r - 1) < .2, abs(r / 2 - 1) < .2, ~fits(P, K))))
p31, p47 = (P >= 29.5) & (P < 33), (P >= 46) & (P < 47.5); pile = p31 | p47
kepler('all', P > 0); kepler('outside the two pile-ups', ~pile)
for lo, hi in ((0, 5), (5, 10), (10, 20), (20, 29.5)): kepler(f'Gaia period {lo} to {hi} d', (P >= lo) & (P < hi))
kepler('other periods', (P >= 29.5) & ~pile)
# in the pile-ups hardly any period is right, so chance can be taken from the same stars (their Kepler periods are longer than average)
kepler('pile-up at 29.5 to 33 d', p31, p31); kepler('pile-up at 46 to 47.5 d', p47, p47); print('   median Gaia period in the pile-ups: %.1f and %.1f d; share of the sample %.3f' % (np.median(P[p31]), np.median(P[p47]), pile.mean()))
w = np.where(fits(P, K), 0, 1 / (1 - np.clip(kepler_chance(P > 0, P > 0, .2), 0, .999))); q = [np.where(fits(P[m], K[m]), 0, 1 / (1 - kepler_chance(m, m, .2))) for m in (p31, p47)]
print('   all 6,200, with chance in the pile-ups taken from the same stars: not the star\'s %.3f' % ((w[~pile].sum() + q[0].sum() + q[1].sum()) / len(P)))
half = (k['gaia_dr4_source_id'].astype(np.int64) >> 49) % 2 == 1; s = (P < 20) & (k['full_series_agrees'] == '1')
kepler('under 20 d, FAP < 1e-10', s & (lf < -10)); kepler('   sky half used to find it', s & (lf < -10) & ~half); kepler('   other half', s & (lf < -10) & half)
kepler('under 20 d, FAP 1e-10 to 1e-5', s & (lf >= -10) & (lf < -5)); kepler('under 20 d, FAP > 1e-5', s & (lf >= -5))

# ---------------------------------------------------------------- Kepler light curves: 212 stars, Gaia period under 20 d
L = table('kepler_light_curves.csv'); a, b = L['wave_at_gaia_period'].astype(float), L['strongest_wave'].astype(float)
for g in ('fits', 'does not fit', 'no Kepler period'):
    m = L['kepler_list'] == g
    print(f'LIGHT CURVES, {g}: {m.sum()} stars; strongest Kepler wave at the Gaia period in {(L["strongest_within_10pct_of_gaia"][m] == "1").sum()};',
          f'Kepler wave at the Gaia period / Gaia wave, median {np.median(a[m]):.2f}, at least 0.3 in {(a[m] >= .3).sum()}; no wave of any period above 0.3: {(b[m] < .3).sum()}')

# ---------------------------------------------------------------- TESS: random stars, G 14 to 16
def tess(name, p, t, w):
    w = w / w.sum(); o = fits(p, t)
    c = np.mean([(fits(p[rng.permutation(len(p))], t) * w).sum() for _ in range(100)]); x = (o * w).sum(); e = []
    for _ in range(200 if len(p) > 100 else 5000): i = rng.integers(0, len(p), len(p)); e.append(((o[i] * w[i]).sum() / w[i].sum() - c) / (1 - c))
    print(f'  {name:32s} N {len(p):5d} | fits {x:.4f} chance {c:.4f} beyond chance {(x-c)/(1-c):.4f}+-{np.std(e):.3f}')

def shares(pattern):
    d = table(pattern); p, t, f = (d[c].astype(float) for c in ('gaia_period_d', 'tess_period_d', 'log10_fap_full_series')); nv = d['num_valid_segments'].astype(int)
    w = 1 / d['tess_sectors'].astype(float)   # a star seen in many sectors was drawn more easily
    q, same = d['class'], d['full_series_agrees'] == '1'; print('TESS', pattern, len(p), 'random stars')
    for name, m in (('Gold', q == 'G'), ('Silver', q == 'S'), ('Bronze', q == 'B'), ('Gold, 2 agreeing segments', (q == 'G') & (nv == 2)), ('Gold, 3', (q == 'G') & (nv == 3)), ('Gold, 4', (q == 'G') & (nv == 4)),
                    ('Gold, 5 or more', (q == 'G') & (nv >= 5)), ('FAP < 1e-20', same & (f < -20)), ('FAP < 1e-10', same & (f < -10)), ('Bronze, FAP < 1e-10', (q == 'B') & (f < -10))): tess(name, p[m], t[m], w[m])
for pattern in ('tess_draw*.csv', 'tess_draw1_*.csv', 'tess_draw2_*.csv'): shares(pattern)

def whole(p, t, w):
    """for each Gaia period p: weighted share of the TESS periods t of all stars that it would fit"""
    i = np.argsort(t); c = np.r_[0, np.cumsum(w[i])] / w.sum(); s = t[i]
    return sum(c[np.searchsorted(s, p / (h * .8))] - c[np.searchsorted(s, p / (h * 1.2))] for h in (1, .5, 2))

def by_period():
    """Inside a narrow range of periods right ones also fit each other, so chance is taken from the TESS periods of all stars (as for Kepler above)"""
    d = table('tess_draw*.csv'); p, t, score = (d[c].astype(float) for c in ('gaia_period_d', 'tess_period_d', 'tess_signal_score')); nv = d['num_valid_segments'].astype(int); w = 1 / d['tess_sectors'].astype(float); g = d['class'] == 'G'
    c, o = whole(p, t, w), fits(p, t); ex = lambda m: tess('   chance from the same range', p[m], t[m], w[m]); print('TESS, by Gaia period, chance from the TESS periods of all stars')
    for name, m in (('Gold, under 2 d', g & (p < 2)), ('Gold, 2 to 10 d', g & (p >= 2)), ('Gold, 5 or more, under 2 d', g & (nv >= 5) & (p < 2)), ('Gold, 5 or more, 2 to 10 d', g & (nv >= 5) & (p >= 2)), ('Gold, 5 or more, 5 to 10 d', g & (nv >= 5) & (p >= 5))):
        x, y = np.average(o[m], weights=w[m]), np.average(c[m], weights=w[m]); i = np.flatnonzero(m); e = []
        for _ in range(200): j = rng.choice(i, len(i)); b = np.average(c[j], weights=w[j]); e.append((np.average(o[j], weights=w[j]) - b) / (1 - b))
        print(f'  {name:32s} N {m.sum():5d} | fits {x:.4f} chance {y:.4f} beyond chance {(x-y)/(1-y):.4f}+-{np.std(e):.3f}'); ex(m)
    # planted truth: 65% of the Gold periods under 2 d and 24% of the others are right (3% scatter, 15% of these at half the period); the rest get the TESS period of a misfit with 2 segments
    q = p[g]; one = np.ones(len(q)); wrong = t[g & (nv == 2) & ~o]; back = []
    for _ in range(20):
        right = rng.random(len(q)) < np.where(q < 2, .65, .24); f = np.where(right, q * np.where(rng.random(len(q)) < .15, .5, 1) * np.exp(rng.normal(0, .03, len(q))), rng.choice(wrong, len(q))); z = fits(q, f); a = whole(q, f, one)
        back.append([(z[m].mean() - k) / (1 - k) for m in (q < 2, q >= 2) for k in (a[m].mean(), whole(q[m], f[m], one[m]).mean())])
    print('  planted 65%% under 2 d comes back as %.3f with chance from all stars, %.3f with chance from the same range; planted 24%% from 2 to 10 d as %.3f and %.3f' % tuple(np.mean(back, 0)))
    print('TESS, by the score of the TESS team for the light curve (they accept a period above 0.8)')
    for name, m in (('Gold', g), ('Silver', d['class'] == 'S'), ('Bronze', d['class'] == 'B'), ('Gold, 2 agreeing segments', g & (nv == 2)), ('Gold, 5 or more', g & (nv >= 5))):
        a = score > .8; print(f'  {name}: not accepted {np.average(~a[m], weights=w[m]):.3f}')
        for n, z in (('   accepted', a), ('   not accepted', ~a)): tess(n, p[m & z], t[m & z], w[m & z])
    print('  median Gaia wave %.4f mag' % (np.median(d['gaia_wave_mmag'].astype(float)) / 1000))
c = table('tess_controls.csv'); print('TESS, stars with a known period')
for s in ('Kepler', 'K2'): m = c['list'] == s; tess(s + ' rotators', c['list_period_d'][m].astype(float), c['tess_period_d'][m].astype(float), 1 / c['tess_sectors'][m].astype(float)); a = c['list_wave_mmag'][m].astype(float); o = fits(c['list_period_d'][m].astype(float), c['tess_period_d'][m].astype(float)); print(f'     fits {o.sum()} of {len(o)}; median wave {np.median(a)/1000:.4f} mag; under 0.02 mag {o[a < 20].sum()} of {(a < 20).sum()}; accepted by the TESS team {(c["tess_signal_score"][m].astype(float) > .8).mean():.3f}')
by_period()

def by_wave():
    """Same as by_period, but by the size of Gaia's wave (mean_fit_amplitude, peak to peak); then the class shares with a 10% window"""
    d = table('tess_draw*.csv'); p, t, a = (d[c].astype(float) for c in ('gaia_period_d', 'tess_period_d', 'gaia_wave_mmag')); nv = d['num_valid_segments'].astype(int); w = 1 / d['tess_sectors'].astype(float); g = d['class'] == 'G'; c, o = whole(p, t, w), fits(p, t)
    print('TESS, by size of the Gaia wave, chance from the TESS periods of all stars')
    print('  median wave (mag): ' + ', '.join(f'{n} {np.median(a[m])/1000:.4f}' for n, m in (('Gold', g), ('Gold, 2', g & (nv == 2)), ('Gold, 3', g & (nv == 3)), ('Gold, 4', g & (nv == 4)), ('Gold, 5 or more', g & (nv >= 5)))))
    for name, q in (('Gold', g), ('Gold, 2', g & (nv == 2)), ('Gold, 5 or more', g & (nv >= 5)), ('Silver and Bronze', ~g)):
        for lo, hi in ((10, 15), (15, 25), (25, 50), (50, 1e9)):
            top = 'and more' if hi > 1e8 else 'to %.3f' % (hi / 1000); i = np.flatnonzero(q & (a >= lo) & (a < hi)); f = lambda j: (np.average(o[j], weights=w[j]) - np.average(c[j], weights=w[j])) / (1 - np.average(c[j], weights=w[j])); print(f'  {name:18s} wave {lo/1000:.3f} mag {top:8s} N {len(i):5d} | beyond chance {f(i):.3f}+-{np.std([f(rng.choice(i, len(i))) for _ in range(200)]):.3f}')
    for name, m in (('Gold', g), ('Silver', d['class'] == 'S'), ('Bronze', d['class'] == 'B'), ('Gold, 2', g & (nv == 2)), ('Gold, 5 or more', g & (nv >= 5))):
        v = w[m] / w[m].sum(); x = (fits(p[m], t[m], .1) * v).sum(); y = np.mean([(fits(p[m][rng.permutation(m.sum())], t[m], .1) * v).sum() for _ in range(100)]); print(f'  10% window, {name}: beyond chance {(x - y) / (1 - y):.3f}')
by_wave()
