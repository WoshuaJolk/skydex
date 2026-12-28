"""numbers.py : recalculates the numbers of the page for CWISE J080805.56-154013.5: the rough spectrum (how much better a T4
dwarf's curve fits than that of a warmer dwarf, the three peaks, the counts of the tests), the motion, colors and sideways
speed, and how many of Piarrette's dwarf candidates lie in the strip that we searched. Plain Python 3, no other package."""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__))
rows = lambda f: list(csv.DictReader(open(os.path.join(H, f))))
D = {r['quantity']: (float(r['value']), float(r['error'] or 0)) for r in rows('dwarf.csv')}
P = rows('places.csv')
F = lambda r, c: float(r[c])

# 1. The rough spectrum
S = [(F(r, 'wavelength_um'), F(r, 'light_microjansky'), F(r, 'error_microjansky'), F(r, 'curve_T4'), F(r, 'curve_L9.5')) for r in rows('spectrum.csv')]
def misfit(k):              # chi squared of curve k with the best strength and the best even offset
    w = [s[2] ** -2 for s in S]
    m = lambda f: sum(a * f(s) for a, s in zip(w, S)) / sum(w)
    x, y = m(lambda s: s[k]), m(lambda s: s[1])
    b = m(lambda s: (s[k] - x) * (s[1] - y)) / m(lambda s: (s[k] - x) ** 2)
    return sum(a * (s[1] - y - b * (s[k] - x)) ** 2 for a, s in zip(w, S))
def light(lo, hi):          # weighted mean between two colors, with its error
    q = [s for s in S if lo <= s[0] <= hi]
    w = sum(s[2] ** -2 for s in q)
    return sum(s[1] * s[2] ** -2 for s in q) / w, w ** -0.5
def peak(a, b):
    p, g = light(*a), light(*b)
    return (p[0] - g[0]) / math.hypot(p[1], g[1])
print('%d colors; chi squared: T4 curve %.1f, L9.5 curve %.1f, difference %.1f' % (len(S), misfit(3), misfit(4), misfit(4) - misfit(3)))
print('peaks above the gaps beside them, in errors: 1.27 micrometers %.1f, 1.6: %.1f, 4.1: %.1f' % (
    peak((1.20, 1.32), (1.36, 1.50)), peak((1.53, 1.62), (1.65, 1.80)), peak((3.90, 4.25), (3.10, 3.50))))
print('light against VISTA at 1.25: %.2f, against WISE at 4.6: %.2f' % (
    light(1.17, 1.33)[0] / (1594e6 * 10 ** (-0.4 * D['J'][0])), light(4.05, 5.02)[0] / (171.787e6 * 10 ** (-0.4 * D['W2'][0]))))
T = rows('types.csv')
print('misfit by type: ' + '; '.join('%s %.1f%s' % (r['curve'], F(r, 'misfit_our_program_79_colors'), ' (second program %.1f)' % F(r, 'misfit_second_program_72_colors') if r['misfit_second_program_72_colors'] else '') for r in T))
R = rows('spectrum_tests.csv')
for field in sorted({r['field'] for r in R}, key=lambda f: f != 'this dwarf'):
    q = lambda *kinds: [r for r in R if r['field'] == field and r['kind'] in kinds]
    peaks = ('peak_J_errors', 'peak_H_errors', 'peak_4.1_errors')
    s = max(1, math.sqrt(sum(F(r, c) ** 2 for r in q('empty place') for c in peaks) / (3 * len(q('empty place')))))
    controls = q('empty place', 'ordinary star')
    top = max([0] + [F(r, 'gain') / s ** 2 for r in controls])
    def shows(r, top):      # the rule of the plan: gain, J peak, H or 4.1 peak
        return F(r, 'gain') / s ** 2 >= max(20, 2 * top) and F(r, peaks[0]) / s >= 2.5 and max(F(r, peaks[1]), F(r, peaks[2])) / s >= 3
    cold = [r for r in q('planted') if r['planted'].startswith('T')]
    warm = [r for r in q('planted') if not r['planted'].startswith('T')]
    print('%s: gaps shown: %s; half-year visits %s; empty places and stars with gaps %d of %d' % (
        field, 'yes' if shows(q('object')[0], top) else 'no', ', '.join('%.0f' % (F(r, 'gain')) for r in q('half-year visit')),
        sum(shows(r, 0) for r in controls), len(controls)))
    if cold:
        print('    planted T dwarfs recognized: %d of %d; planted warmer dwarfs taken for one: %d of %d' % (
            sum(shows(r, top) for r in cold), len(cold), sum(shows(r, top) for r in warm), len(warm)))

# 2. Motion and colors
v = [r for r in P if r['picture'].startswith('VISTA')][0]
o = [r for r in P if not r['picture'].startswith('VISTA')]
w = [F(r, 'error_arcsec') ** -2 for r in o]
mean = lambda c: sum(a * F(r, c) for a, r in zip(w, o)) / sum(w)
years = mean('year') - F(v, 'year')
pm = [(mean(c) - F(v, c)) / years for c in ('east_arcsec', 'north_arcsec')]
yearly = 10 ** ((14 - D['W2'][0]) / 5 - 1)      # greatest yearly to and fro: a dwarf as dim as W2 = 14 at 10 parsecs would stand this near
err = math.sqrt(F(v, 'error_arcsec') ** 2 + 1 / sum(w) + yearly ** 2) / years
total = math.hypot(*pm)
print('motion over %.1f years: %.3f east, %+.3f north, +- %.3f arcsec a year = %.1f errors' % (years, pm[0], pm[1], err, total / err))
d = [pm[0] - D['catwise_pm_east'][0], pm[1] - D['catwise_pm_north'][0]]
print("WISE's own motion differs by %.1f errors" % (math.hypot(*d) / math.hypot(err, D['catwise_pm_east'][1])))
for b, year in (('y', 2012.09), ('z', 2011.53)):
    dt = mean('year') - year
    print('Pan-STARRS stack %s, %.2f: %.2f arcsec north of the place in VISTA, worked back from the motion, +- %.2f' % (b, year, mean('north_arcsec') - D['stack_%s_pm_north' % b][0] * dt, D['stack_%s_pm_north' % b][1] * dt))
diff = lambda a, b: (D[a][0] - D[b][0], math.hypot(D[a][1], D[b][1]))
print('J minus Ks %.2f +- %.2f   W1 minus W2 %.2f +- %.2f   J minus W2 %.2f +- %.2f' % (diff('J', 'Ks') + diff('W1', 'W2') + diff('J', 'W2')))
print('sideways speed %.0f to %.0f km/s at 115 to 210 light-years' % tuple(4.74 * total * x / 3.2616 for x in (115, 210)))

# 3. Piarrette's candidates
Q = rows('piarrette_candidates.csv')
A = [r for r in Q if 5 <= abs(F(r, 'glat_deg')) <= 10 and (F(r, 'glon_deg') >= 210 or F(r, 'glon_deg') <= 33)]
n = lambda word: sum(r['our_searches'].startswith(word) for r in A)
print("Piarrette's candidates: %d, in the strip we searched: %d; found by us: %d, open dots of ours: %d, lost: %d" % (len(Q), len(A), n('found'), n('open'), n('lost')))
