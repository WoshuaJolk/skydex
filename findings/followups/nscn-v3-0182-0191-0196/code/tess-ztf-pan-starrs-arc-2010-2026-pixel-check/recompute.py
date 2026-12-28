"""Recompute the numbers quoted in this follow-up from positions.csv, page_positions.csv and orbit.json. Standard Python only."""
import csv, json, os
D = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(os.path.join(D, 'positions.csv')))); P = list(csv.DictReader(open(os.path.join(D, 'page_positions.csv')))); O = json.load(open(os.path.join(D, 'orbit.json')))
f = lambda r, k: float(r[k]); U = [r for r in R if r['used_in_fit'] == 'True']; new = [r for r in U if r['already_on_page'] == '']
print('my positions listed', len(R), '| used in my fit', len(U), '| of those, not on the page or its follow-ups', len(new))
print('my arc %s to %s = %.1f years' % (min(r['utc'] for r in U)[:10], max(r['utc'] for r in U)[:10], (max(f(r, 'jd_utc') for r in U) - min(f(r, 'jd_utc') for r in U)) / 365.25))
for kind in sorted({r['kind'] for r in U}):
    g = [r for r in new if r['kind'] == kind]
    if not g: continue
    line = '  new %-40s n %2d on %2d nights, %s to %s, S/N %.1f to %.1f' % (kind, len(g), len({int(f(r, 'jd_utc') - 0.2) for r in g}), min(r['utc'] for r in g)[:10], max(r['utc'] for r in g)[:10], min(f(r, 'sn') for r in g), max(f(r, 'sn') for r in g))
    if g[0]['dE_from_page_orbit_arcsec']: line += ' | largest offset from the orbit fitted to the page rows only: %.2f arcsec' % max(max(abs(f(r, 'dE_from_page_orbit_arcsec')), abs(f(r, 'dN_from_page_orbit_arcsec'))) for r in g)
    print(line)
same = [r for r in R if r['already_on_page'] and r['page_minus_mine_dE_arcsec']]
for r in same: print('  same exposure as %-40s %s  page minus mine: %+.2f E %+.2f N arcsec' % (r['already_on_page'][:40], r['utc'][:19], f(r, 'page_minus_mine_dE_arcsec'), f(r, 'page_minus_mine_dN_arcsec')))
print('page positions against my orbit: n %d, largest offset %.2f arcsec' % (len(P), max(max(abs(f(r, 'dE_from_my_orbit_arcsec')), abs(f(r, 'dN_from_my_orbit_arcsec'))) for r in P)))
chi = sum((f(r, 'dE_arcsec') / f(r, 'sigma_arcsec')) ** 2 + (f(r, 'dN_arcsec') / f(r, 'sigma_arcsec')) ** 2 for r in U); print('my fit: chi-square %.1f for %d degrees of freedom' % (chi, 2 * len(U) - 6))
for k in ('my_orbit_barycentric', 'page_rows_only_barycentric', 'my_orbit_heliocentric_osculating_JD2461000.5', 'page_rows_only_heliocentric_osculating_JD2461000.5'): e = O[k]; print('  %-52s a %.4f  e %.5f  i %.4f  q %.4f' % (k, e['a'], e['e'], e['i'], e['q']))
