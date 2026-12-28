"""Recompute the numbers quoted in the entry from positions.csv and orbit.json. Standard Python only."""
import csv, json, os
D = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(os.path.join(D, 'positions.csv')))); O = json.load(open(os.path.join(D, 'orbit.json')))
U = [r for r in R if r['used_in_fit'] == 'True']; f = lambda r, k: float(r[k])
print('positions listed', len(R), '| used in the fit', len(U))
for kind in sorted({r['kind'] for r in R}):
    g = [r for r in U if r['kind'] == kind]
    if g: print('  %-42s n %2d  %s to %s  S/N %.1f to %.1f  largest distance from orbit %.2f arcsec' % (kind, len(g), min(r['utc'] for r in g)[:10], max(r['utc'] for r in g)[:10], min(f(r, 'sn') for r in g), max(f(r, 'sn') for r in g), max(max(abs(f(r, 'dE_arcsec')), abs(f(r, 'dN_arcsec'))) for r in g)))
chi = sum((f(r, 'dE_arcsec') / f(r, 'sigma_arcsec')) ** 2 + (f(r, 'dN_arcsec') / f(r, 'sigma_arcsec')) ** 2 for r in U)
print('chi-square %.1f for %d degrees of freedom (from residuals rounded to 0.001 arcsec)' % (chi, 2 * len(U) - 6))
print('time span %.1f years' % ((max(f(r, 'jd_utc') for r in U) - min(f(r, 'jd_utc') for r in U)) / 365.25))
e = O['elements']; print('q %.3f au, Q %.1f au, period %.0f years (from a %.4f, e %.5f)' % (e['a'] * (1 - e['e']), e['a'] * (1 + e['e']), e['a'] ** 1.5 / 1.00134 ** 0.5, e['a'], e['e']))
single = [r for r in U if r['kind'] == 'single exposure']
if single: print('single exposures: %d on %d nights' % (len(single), len({int(f(r, 'jd_utc') - 0.2) for r in single})))
