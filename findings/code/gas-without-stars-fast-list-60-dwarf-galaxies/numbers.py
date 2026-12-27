"""Counts the numbers of the page again from the tables beside this file. Only the standard library: python3 numbers.py"""
import csv, math, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))
R = lambda f: list(csv.DictReader(open(f + '.csv')))

# the places
F = [r for r in R('fields') if r['found_at_a_known_galaxy'] != 'True']
A = [r for r in F if r['alone'] == 'True']
n = lambda L, k: sum(r['result'] == k for r in L)
print(len(R('fields')), 'places;', len(F), 'without those found at a known galaxy;', len(F) - n(F, 'no picture'), 'of them with a picture')
for k in ('galaxy', 'empty', 'cannot decide', 'no picture'):
    print('  %-14s all %2d, alone in space %2d' % (k, n(F, k), n(A, k)))


def up(k, N, c=.05):
    """upper end of a share, 95 percent, one-sided"""
    a, b = k / N, 1.
    for _ in range(60):
        m = (a + b) / 2
        s = sum(math.comb(N, i) * m**i * (1 - m)**(N - i) for i in range(k + 1))
        a, b = (m, b) if s > c else (a, m)
    return a


N = len(A) - n(A, 'no picture')
k = n(A, 'empty') + n(A, 'cannot decide')
print('lonely places that could be starless: %d of %d, so below %.0f in 100; with one or two more behind a chance galaxy %.0f and %.0f'
      % ((k, N) + tuple(100 * up(k + i, N) for i in (0, 1, 2))))

# the dwarf galaxies
D = R('dwarfs')
w = {}
for r in D:
    w.setdefault(r['how'], []).append(float(r['arcsec_from_radio_place']))
print(len(D), 'dwarfs:', {k: len(v) for k, v in w.items()})
p = w['only fitting galaxy seen in the beam']
print('  probable partners within 45 arcseconds of the radio place:', sum(x <= 45 for x in p), 'of', len(p))
g = [float(r['distance_Mpc']) * 3.2616 for r in D]
print('  distance %.0f to %.0f million light-years; more gas than stars: %d' % (min(g), max(g), sum(float(r['log_gas']) > float(r['log_stars']) for r in D)))
s = [abs(float(r['light_speed_km_s']) - float(r['gas_speed_km_s'])) for r in D if r['light_speed_km_s']]
print('  speed of light against gas: %d dwarfs, largest difference %.0f km/s' % (len(s), max(s)))
q = [(float(r['radio_signal']), r['how']) for r in D]
print('  gas signals below 10 times the noise: %d of %d, the weakest %.1f' % (sum(x < 10 for x, _ in q), len(q), min(q)[0]))

# the readers
T, S, t = R('tests_first_reader'), R('tests_second_reader'), R('third_reader')
for name, L in (('first', T), ('second', S), ('third', t)):
    kinds = sorted({r['kind'] for r in L})
    print(name + ' reader (G galaxy, E empty, U cannot decide, N no picture):')
    for k in kinds:
        print('  %-20s' % k, {a: sum(r['kind'] == k and r['answer'] == a for r in L) for a in 'GEUN'})

# the test of the lists
L = R('test_of_the_lists')
h = lambda drop: sum(any(x and x not in drop for x in r['lists'].split(';')) for r in L)
print('test of the lists: %d of %d recognized; %d without NED; %d without NED and the lists built on HyperLEDA' % (h(()), len(L), h(('ned',)), h(('ned', 'pgc', 'hecate', 'mpc50'))))
