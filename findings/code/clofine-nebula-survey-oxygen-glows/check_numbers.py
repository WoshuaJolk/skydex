"""Computes the numbers of the text from the tables beside it (standard library, seconds)."""
import csv, math, os, random
rd = lambda n: list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), n + '.csv'), encoding='utf-8'))); f = lambda r, k: float(r[k])
G, K, F, Z, S, H = rd('glows'), rd('known_nebulas'), rd('false_glows'), rd('random_places'), rd('fast_stars'), rd('shapes')
A = [r for r in G if r['evidence'] == 'picture and spectra']; B = [r for r in G if r not in A]
print('glows', len(G), 'picture and spectra', len(A), 'others', len(B), [r['number'] for r in B])
print('peaks in the picture', min(f(r, 'picture_peak_R') for r in G), 'to', max(f(r, 'picture_peak_R') for r in G), 'brightest', [(r['number'], r['picture_peak_R']) for r in sorted(G, key=lambda r: -f(r, 'picture_peak_R'))[:4]])
sn = {r['number']: f(r, 'h5007_R') / f(r, 'e5007_R') for r in G if r['h5007_R']}; print('height over error, 5007:', {k: round(v, 1) for k, v in sn.items()}, 'least among the 15', round(min(sn[r['number']] for r in A), 1))
w = [(f(r, 'h5007_R'), f(r, 'h4959_R'), f(r, 'e5007_R'), f(r, 'e4959_R')) for r in A]
r0 = 1 / 2.98
for _ in range(20): W = [1 / (c * c + (r0 * d) ** 2) for a, b, d, c in w]; r0 = sum(q * a * b for q, (a, b, d, c) in zip(W, w)) / sum(q * a * a for q, (a, b, d, c) in zip(W, w))
chi = sum((b - a / 2.98) ** 2 / (c * c + (d / 2.98) ** 2) for a, b, d, c in w); print('4959/5007 = %.3f +- %.3f (errors times 1.2: %.3f), expected %.3f, chi2 for that ratio %.1f for %d glows' % (r0, 1 / math.sqrt(sum(q * a * a for q, (a, b, d, c) in zip(W, w))), 1.2 / math.sqrt(sum(q * a * a for q, (a, b, d, c) in zip(W, w))), 1 / 2.98, chi, len(w)))
n = sum(int(r['tests_5007']) for r in Z); print('random tests', n, 'above 3 in 5007', sum(int(r['tests_5007']) for r in Z if f(r, 'snr_from') >= 3), 'above 3 in 4959', sum(int(r['tests_4959']) for r in Z if f(r, 'snr_from') >= 3), 'above 4', sum(int(r['tests_4959']) for r in Z if f(r, 'snr_from') >= 4))
c = [(f(r, 'snr_from') + .25, int(r['tests_5007'])) for r in Z]; mu = sum(x * k for x, k in c) / n; print('scatter from the binned values %.2f' % math.sqrt(sum(k * (x - mu) ** 2 for x, k in c) / n))
q = {r['name']: r for r in H}; fw = [(r['place'], round(2.355 * f(q[r['place']], 's1'), 1), round(2.355 * f(q[r['place']], 's2'), 1), r['picture_R'], round(f(r, 'h5007_R') / f(r, 'e5007_R'), 1)) for r in F]; print('false patches (width, width, peak, height over error):', fw)
print('sizes in pc', sorted(round(f(r, 'length_arcmin') / 60 * math.pi / 180 * 1000 / f(r, 'parallax_mas'), 1) for r in G if r['parallax_mas']))
an = {}
for r in G:
    if not r['pmra_masyr']: continue
    x = (f(r, 'ra_deg') - f(r, 'star_ra_deg')) * math.cos(math.radians(f(r, 'dec_deg'))); y = f(r, 'dec_deg') - f(r, 'star_dec_deg'); p, d = f(r, 'pmra_masyr'), f(r, 'pmdec_masyr'); an[r['number']] = math.degrees(math.acos((x * p + y * d) / math.hypot(x, y) / math.hypot(p, d)))
tail = lambda k, n: sum(math.comb(n, i) * (1 / 9) ** i * (8 / 9) ** (n - i) for i in range(k, n + 1)); random.seed(1)
for name, skip in (('all', ()), ('without N10 and N11', ('Clofine-N10', 'Clofine-N11'))):
    a = [v for k, v in an.items() if k not in skip]; m = len(a); k = sum(v > 160 for v in a); u = math.sqrt(2 / m) * sum(math.cos(math.radians(v - 180)) for v in a); t = 100000; p = sum(math.sqrt(2 / m) * sum(math.cos(2 * math.pi * random.random()) for _ in range(m)) >= u for _ in range(t)) / t
    print(name, m, 'stars with a motion, within 20 degrees of behind', k, 'expected %.1f' % (m / 9), 'odds 1 in %.0f' % (1 / tail(k, m)), '| V test u %.2f, odds 1 in %.0f' % (u, 1 / p))
g = G[0]; mu = math.hypot(f(g, 'pmra_masyr'), f(g, 'pmdec_masyr')); D = 1000 / f(g, 'parallax_mas'); back = math.degrees(math.atan2(-f(g, 'pmra_masyr'), -f(g, 'pmdec_masyr'))) % 360
print('GD 300: %.1f mas/yr, %.0f pc, %.0f km/s, way back %.1f deg, 13 arcmin = %.1f pc = %.0f years, 7 to 9 arcmin = %.1f to %.1f pc' % (mu, D, 4.74 * mu / f(g, 'parallax_mas'), back, 13 / 3437.75 * D, 13 * 60000 / mu, 7 / 3437.75 * D, 9 / 3437.75 * D))
lim = [f(r, 'light_behind_5007_R') + 3 * f(r, 'error_R') for r in S]; v = sorted(f(r, 'speed_across_sky_kms') for r in S); print('fast stars', len(S), 'speeds', v[0], v[len(v) // 10], v[len(v) // 2], v[9 * len(v) // 10], v[-1], 'between 90 and 260:', sum(90 <= x <= 260 for x in v), '; trail as bright as 1.26 R excluded for', sum(x < 1.26 for x in lim), '; above 3 times the error:', [(r['ra_deg'], r['dec_deg'], r['light_behind_5007_R'], r['error_R']) for r in S if f(r, 'light_behind_5007_R') >= 3 * f(r, 'error_R')])
# physics of the trail, for a black body
G0, Ms, pc, yr, h, cc, kB, sb = 6.674e-8, 1.989e33, 3.0857e18, 3.156e7, 6.62607e-27, 2.99792e10, 1.380649e-16, 5.6704e-5; T, lg, M = 50354, 5.95, .5
R = math.sqrt(G0 * M * Ms / 10 ** lg); x0 = 13.6 * 1.602177e-12 / kB / T; s = sum(math.exp(-i * x0) * (x0 * x0 / i + 2 * x0 / i ** 2 + 2 / i ** 3) for i in range(1, 30)); Q = 4 * math.pi * R * R * 2 * math.pi / cc ** 2 * (kB * T / h) ** 3 * s
dep = 1.3; ne = math.sqrt(2.75 * .34 / dep); V = math.pi * (dep / 2 * pc) ** 2 * 2.2 * pc; print('ionizing photons %.1e per second; density from 0.34 R of H-alpha over %.1f pc: %.2f per cm3; photons in 6300 years over atoms: %.0f; recombination of O2+ (2.52e-12 cm3/s): %.0f years' % (Q, dep, ne, Q * 6300 * yr / V / ne, 1 / 2.52e-12 / ne / yr))
x1 = 35.12 * 1.602177e-12 / kB / T; s1 = sum(math.exp(-i * x1) * (x1 * x1 / i + 2 * x1 / i ** 2 + 2 / i ** 3) for i in range(1, 30)); v = 3.42e7
print('share of photons above 35.1 eV %.3f; O2+ made out to b = sigma Q / (4 v), sigma 7.3e-18 cm2: %.1f pc on each side; hydrogen strip for this density: %.1f pc = %.0f arcmin wide' % (s1 / s, 7.3e-18 * Q * s1 / s / 4 / v / pc, 2 * math.sqrt(Q / math.pi / ne / v) / pc, 2 * math.sqrt(Q / math.pi / ne / v) / pc / D * 3437.75))
for r in G:
    if r['distance_pc'] and r['number'] in ('Clofine-N7', 'Clofine-N10', 'Clofine-N11'): print(r['number'], 'years from the center of the glow to the star: %.0f' % (f(r, 'offset_arcmin') / 3437.75 * f(r, 'distance_pc') * 3.0857e13 / f(r, 'speed_across_sky_kms') / 3.156e7))
for r in G:
    q = [h for h in H if h['name'] == r['number']][0]; x = (f(r, 'star_ra_deg') - float(q['ra'])) * math.cos(math.radians(float(q['dec']))) * 60 - float(q['x']); y = (f(r, 'star_dec_deg') - float(q['dec'])) * 60 - float(q['y']); a = math.radians(float(q['pa'])); u, w1 = x * math.sin(a) + y * math.cos(a), x * math.cos(a) - y * math.sin(a); r['at_star'] = math.exp(-.5 * ((u / float(q['s1'])) ** 2 + (w1 / float(q['s2'])) ** 2))
print('height of the glow at the place of its star, as a share of the peak:', {r['number'][8:]: round(r['at_star'], 2) for r in G})
print('one rayleigh at 5007 A: %.2f mag per square arcsecond' % (-2.5 * math.log10(7.42e-18) - 13.74))
