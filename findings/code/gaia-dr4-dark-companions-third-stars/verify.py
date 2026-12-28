"""Recounts the numbers on the page from the attached tables. Run: uv run --with scipy python verify.py"""
import csv
from scipy.stats import chi2, poisson

def limits(n, c=.95):
    a = (1 - c) / 2
    return (chi2.ppf(a, 2 * n) / 2 if n else 0., chi2.ppf(1 - a, 2 * n + 2) / 2)

def read(f):
    with open(f) as h:
        return list(csv.DictReader(h))

def ratio(n, e):
    lo, hi = limits(n)
    p = poisson.cdf(n, e) if n < e else poisson.sf(n - 1, e)
    return f'{n} seen, {e:.1f} expected, ratio {n / e:.2f} ({lo / e:.2f} to {hi / e:.2f}), chance of so {"few" if n < e else "many"} {p:.0e}'

F = lambda r, k: float(r[k])
def pick(rows, lo, hi, keep=lambda r: True):
    return [r for r in rows if lo <= F(r, 'dark_mass') < hi and keep(r)]

def count(k, wide=False):
    """orbits with a third star, and the number expected from their matched ordinary binaries"""
    n = sum(r['third_beyond_4arcsec'] == '1' for r in k) if wide else sum(r['third_star_id'] != '' for r in k)
    c = 'ordinary_with_third' + ('_beyond_4arcsec' if wide else '')
    return n, sum(int(r[c]) for r in k) / sum(int(r['ordinary']) for r in k) * len(k)

S, L = read('strict_list.csv'), read('looser_orbits.csv')
print('orbits in both sets:', len({r['source_id'] for r in S} & {r['source_id'] for r in L}))
for name, rows in (('STRICT SET', S), ('LOOSER SET', L)):
    print(f'{name} ({len(rows)} orbits, {sum(int(r["ordinary"]) for r in rows)} ordinary binaries), third star at 1.5 arcsec to 20,000 au')
    for lo, hi in ((0, .8), (.8, .85), (.85, 1.2), (1.2, 2.5), (.85, 2.5), (2.5, 99)):
        k = pick(rows, lo, hi)
        c = [sum(int(r[x]) for r in k) for x in ('chance_1', 'chance_2')]
        print(f'  {lo}-{hi} Suns: {len(k)} orbits, {ratio(*count(k))}; at two shifted places {c[0]}, {c[1]}')
    print('  0.85-2.5 Suns, only beyond 4 arcsec:', ratio(*count(pick(rows, .85, 2.5), True)))
    k = pick(rows, .85, 2.5, lambda r: F(r, 'eccentricity') > .5)
    print(f'  0.85-2.5 Suns, eccentricity above 0.5: {len(k)} orbits, {ratio(*count(k))}')
k = pick(L, .85, 2.5)
print('LOOSER, 0.85-2.5 Suns: p_tr of 0.01-0.1 or quality flag not passed:', sum(F(r, 'p_tr') >= .01 or r['quality_flag'] == '0' for r in k), 'of', len(k))

k = pick(S, 0, .8, lambda r: F(r, 'p_tr') < 1e-6)
print('STRICT, below 0.8 Suns, p_tr below 1e-6:', len(k), 'orbits,', ratio(*count(k)))
for flag, word in (('0', 'failed'), ('1', 'passed')):
    k = pick(L, 0, .8, lambda r: r['quality_flag'] == flag)
    print(f'LOOSER, below 0.8 Suns, quality flag {word}:', len(k), 'orbits,', ratio(*count(k)))
print('DARK COMPANIONS BELOW 0.8 SUNS, by distance of the third star')
for r in read('light_by_separation.csv'):
    print(f"  {r['orbits_set']}, {r['au_from']}-{r['au_to']} au:", ratio(int(r['with_third']), int(r['ordinary_with_third']) / int(r['ordinary']) * int(r['orbits'])))

print('SECOND ANALYSIS, strict limits, 1,000-10,000 au, parallax above 0.8 mas')
R = read('second_analysis.csv')
for who in ('all', 'no flag M'):
    for lo, hi in ((.5, .85), (.85, 1.4), (1.4, 99)):
        k = [r for r in R if r['hosts'] == who and lo <= F(r, 'mass_lo') and F(r, 'mass_hi') <= hi]
        print(f'  {who}, {lo}-{hi} Suns: {sum(int(r["n"]) for r in k)} orbits,', ratio(sum(int(r['with_third']) for r in k), sum(F(r, 'ordinary_share_percent') / 100 * int(r['n']) for r in k)))

print('OTHER COUNTS')
for r in read('other_counts.csv'):
    e = int(r['ordinary_seen']) / int(r['ordinary_hosts']) * int(r['hosts'])
    print(f"  {r['check']}, {r['mass_lo']}-{r['mass_hi']} Suns, {r['arcsec_from']}-{r['arcsec_to']} arcsec: {ratio(int(r['seen']), e)}")
