"""Recomputes the quoted numbers from the tables beside this file. Standard library only. usage: python check_numbers.py"""
import csv
from math import comb


def table(f):
    return list(csv.DictReader(open(f)))


def interval(k, n, tail=.025):
    """exact binomial 95% interval, in percent"""
    def cdf(k, p): return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))

    def solve(f):
        lo, hi = 0., 1.
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) else (lo, mid)
        return 100 * lo
    return round(solve(lambda p: 1 - cdf(k - 1, p) < tail), 1), round(solve(lambda p: cdf(k, p) > tail), 1)


s = table('supernovae.csv')
N = len(s)
print(N, 'supernovae; redshift', min(float(r['redshift']) for r in s), 'to', max(float(r['redshift']) for r in s))
print('picture before / after:', [sum(r['picture_taken'] == w for r in s) for w in ('before', 'after')])
for r in s:  # picture not taken from 30 days before to 400 days after discovery
    assert float(r['picture_last_jd']) < float(r['discovery_jd']) - 30 or float(r['picture_first_jd']) > float(r['discovery_jd']) + 400
none = [r for r in s if r['galaxies_within_4_radii'] == '0']
print(f'no catalogue galaxy within 4 light radii: {len(none)} = {100 * len(none) / N:.1f}%, 95% interval', interval(len(none), N))
kinds = {}
for r in none:
    kinds.setdefault(r['picture_check'], []).append(r['name'])
for k, v in kinds.items():
    print('   ', k, len(v), v)
four = kinds['nothing']
print(f'nothing in the picture: {len(four)} = {100 * len(four) / N:.1f}%, 95% interval', interval(len(four), N))
doubt = [r['name'] for r in s if r['picture_check'] == 'possible host']
hosts = [(float(r['brightest_IE_mag']), r['name']) for r in s if r['brightest_IE_mag'] and r['name'] not in doubt]
print('possible host seen only by Euclid:', doubt, '; faintest other catalogue host:', max(hosts))
h = table('ground_hosts.csv')
assert {r['name'] for r in h} == {r['name'] for r in s} - {r['name'] for r in none}
print(len(h), 'catalogue hosts; in the ground catalogue:', sum(r['in_ground_catalogue'] == 'yes' for r in h), '; not in it:', [r['name'] for r in h if r['in_ground_catalogue'] != 'yes'])
print(f'hosts expected by chance: {len(none) / (1 - .095) * .095:.1f} (a random place has a catalogue galaxy within 4 light radii in 9.5% of cases)')

g = table('ground_check.csv')
for which in ('main', 'second'):
    q = [r for r in g if r['list'] == which and r['in_ground_catalogue']]
    print(which, 'list, faint or picture-only hosts and possible hosts:', len(q), '; in the ground catalogue:', sum(r['in_ground_catalogue'] == 'yes' for r in q),
          '; not in it:', [r['name'] for r in q if r['in_ground_catalogue'] != 'yes'])
faint = {n for m, n in hosts if m > 21}
assert faint <= {r['name'] for r in g if r['in_ground_catalogue'] == 'yes'}
print('all', len(faint), 'main-list hosts fainter than I_E 21 are in the ground catalogue; absolute magnitudes of their supernovae at the listed redshifts:',
      sorted(float(r['supernova_abs_mag']) for r in g if r['name'] in faint))

e = table('empty_places.csv')
print('absolute magnitudes of the four supernovae:', sorted(float(r['supernova_abs_mag']) for r in e))
print('point-source limits:', sorted(float(r['point_source_limit_IE']) for r in e), '; dwarfs 90% seen at:', sorted(float(r['dwarf_galaxies_90pct_seen_brighter_than_MI']) for r in e))

b = table('second_analysis.csv')
n2 = len(b)
near = [r['name'] for r in b if r['result'] == 'no plausible galaxy near']
speck = [r['name'] for r in b if r['result'].startswith('only a source')]
far = [r['name'] for r in b if r['result'].startswith(('no galaxy within 4', 'star taken'))]
print(f'second analysis: {n2} supernovae, {len({r["name"] for r in b} & {r["name"] for r in s})} shared; no galaxy within 4 light radii {len(near) + len(far)} = {100 * (len(near) + len(far)) / n2:.1f}%;'
      f' of these no plausible galaxy near {len(near)} = {100 * len(near) / n2:.1f}%, with the two doubtful sources {len(near) + len(speck)} = {100 * (len(near) + len(speck)) / n2:.1f}%')
print('nothing in both analyses:', sorted(set(four) & set(near)), '; only in the first:', sorted(set(four) - set(near)))


def fisher(a, n, b, m):
    """two-sided Fisher test of a of n against b of m"""
    p = [comb(n, i) * comb(m, a + b - i) / comb(n + m, a + b) for i in range(a + b + 1)]
    return sum(q for q in p if q <= p[a] * (1 + 1e-9))


print(f'{len(four)} of {N} against 6 of 1523 (Burgaz et al.): p = {fisher(len(four), N, 6, 1523):.2f}; against 18 of 1535: p = {fisher(len(four), N, 18, 1535):.2f}')
d = table('sn2025fte_decam.csv')
print('SN 2025fte (left out): pictures', len(d), '; with light at the place:', [(r['utc'], r['band'], r['magnitude'], r['note']) for r in d if r['magnitude']])
