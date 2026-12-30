"""recount.py : counts the numbers of the follow-up again from results.csv, objects.csv, chart.csv and the page's own table (plain Python, no packages)."""
import csv, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, *['..'] * 4, 'code', 'jwst-dja-v46-six-highz-broadline-agn-lrd')      # the page's folder with its tables
read = lambda name, folder=HERE: list(csv.DictReader(open(os.path.join(folder, name))))
R = {(r['object'], r['spectrum'], r['quantity']): (float(r['value']), float(r['error'] or 0)) for r in read('results.csv')}
page = {r['name']: r for r in read('candidates.csv', PAGE)}; controls = {r['name']: r for r in read('controls_and_excluded.csv', PAGE)}
O = read('objects.csv'); BEST, COARSE, OXY = 'GDN-SPURS-9214-2004', 'EGS-4106-69562', 'CANUCS-M1149-5226816'

# From the papers: Tang and others (arXiv 2609.11094), tables 1 and 2 and the table of lines in their appendix; Kokorev and others (arXiv 2609.09271), table 1
TANG = dict(place=(189.032464, 62.216423), z=6.7110, alpha=((1505, 55), (4336, 140)), beta=(3125, 207), ratio=(10, 1), oxygen_wide=50.7, oxygen_all=400.4, beta_wide=93.1)
KOKOREV = dict(place=(189.0325, 62.2164), z=6.7102)

print('1. THE SIX: width of wide H-alpha, km/s')
for name, p in page.items():
    w, e = R[name, 'six', 'alpha: wide width']; q, qe = float(p['fwhm_broad_kms']), float(p['fwhm_broad_err_kms'])
    print('  %-21s redshift %.3f  here %.0f +- %.0f, page %.0f +- %.0f, difference %+.1f percent; better by %.0f; chi-squared per point %.2f' % (name, float(p['z_spec']), w, e, q, qe, 100 * (w / q - 1), R[name, 'six', 'alpha: better by'][0], R[name, 'six', 'alpha: chi2 per point'][0]))
    b = [(k[1], R[k]) for k in R if k[0] == name and k[2] == 'beta: wide light over wide alpha']; print('      wide H-beta over wide H-alpha:', '; '.join('%.3f +- %.3f (%s spectrum)' % (*v, {'six': 'same', 'second': 'other'}[s]) for s, v in b))
    a, n, g = (R[name, 'six', 'rival: ' + k][0] for k in ('wide alpha', 'wide nitrogen', 'better by')); print('      with wide nitrogen, too: H-alpha %.2f, nitrogen %.2f, better by %.0f' % (a, n, g))

print('2. TEST ON KNOWN ANSWERS')
for o in O:
    if o['kind'] == 'known': w, e = R[o['object'], 'known', 'alpha: wide width']; p = controls[o['object']]; print('  %s: here %.0f +- %.0f, page %s +- %s, better by %.0f' % (o['object'], w, e, p['fwhm_broad_kms'], p['fwhm_broad_err_kms'], R[o['object'], 'known', 'alpha: better by'][0]))
L = [(R[o['object'], 'ordinary', 'alpha: better by'][0], R[o['object'], 'ordinary', 'alpha: wide light'][0], o['object']) for o in O if o['kind'] == 'ordinary']
print('  %d ordinary galaxies, wide (better by 25 or more): %d; the highest is %.0f (%s), and its wide light is negative: %.1f' % (len(L), sum(x[0] >= 25 for x in L), max(L)[0], max(L)[2], max(L)[1]))

print('3. THE EARLIER PAPERS')
p = page[BEST]; at = (float(p['ra_deg']), float(p['dec_deg']))
for who, x in (('Tang and others', TANG), ('Kokorev and others', KOKOREV)): print('  %s: %.2f arcseconds from the page\'s place, redshift %.4f against %.4f' % (who, 3600 * math.hypot((x['place'][0] - at[0]) * math.cos(math.radians(at[1])), x['place'][1] - at[1]), x['z'], float(p['z_spec'])))

print('4. THE BRIGHTEST ONE IN BOTH GRATINGS')
alpha = R[BEST, 'six', 'alpha: wide light'][0]; ratios = []
for s, name in (('six', 'G395M'), ('second', 'G235M')):
    get = lambda q: R[BEST, s, q]; w, l = get('beta alone: wide width'), get('beta alone: wide light'); ow, on, bn = get("oxygen: wide light at alpha's width"), get('oxygen: narrow light')[0], get('beta: narrow light')[0]; bw = get("beta: wide light at alpha's width")[0]
    print('  %s: H-beta %.0f +- %.0f km/s wide, light %.0f errors; oxygen over H-beta: narrow %.1f, wide %.2f (oxygen\'s wide part: %.1f errors)' % (name, *w, l[0] / l[1], on / bn, ow[0] / bw, ow[0] / ow[1]))
    ratios += [alpha / l[0], alpha / bw]
print('  Tang and others: H-beta %d +- %d km/s; wide oxygen over wide H-beta %.2f; %.0f percent of the oxygen light is wide' % (*TANG['beta'], TANG['oxygen_wide'] / TANG['beta_wide'], 100 * TANG['oxygen_wide'] / TANG['oxygen_all']))
ratios.append(R[BEST, 'six', 'wings: alpha over beta'][0]); print('  wide H-alpha over wide H-beta: %s (last one without a shape); Tang and others %d +- %d' % (', '.join('%.1f' % x for x in ratios), *TANG['ratio']))

print('5. EGS-4106-69562 IN THE COARSE SPECTRUM')
w, i = R[COARSE, 'coarse', 'alpha: width as observed'][0], R[COARSE, 'coarse', 'alpha: width of the instrument'][0]; c = R[COARSE, 'coarse', 'alpha: light'][0]
a, n, m = (R[COARSE, 'six', 'alpha: %s light' % k][0] for k in ('wide', 'narrow', 'nitrogen'))
print('  %.0f as observed, %.0f from the instrument: %.0f km/s (%.0f with the handbook\'s plain sharpness). Light %.1f against %.1f (%.1f with nitrogen) in the finer one: %+.0f and %+.0f percent' % (w, i, math.sqrt(w ** 2 - i ** 2), math.sqrt(w ** 2 - (1.6 * i) ** 2), c, a + n, a + n + m * 4 / 3, 100 * (c / (a + n) - 1), 100 * (c / (a + n + m * 4 / 3) - 1)))

print('6. THE MASS OF THE BRIGHTEST ONE')
light, width = float(p['log10_LHa_broad_erg_s']), float(p['fwhm_broad_kms'])
print('  the page\'s formula (Greene and Ho 2005) without dust: %.3f, its table: %s' % (6 + math.log10(2) + .55 * (light - 42) + 2.06 * math.log10(width / 1000), p['log10_MBH_GH05']))
KA, KB, PLAIN = 3.33, 4.60, 3.06       # dust curve of Calzetti and others 2000 at H-alpha and H-beta; ratio of the two lines in plain gas (2.9 to 3.1)
for x in (min(ratios), 7, 8, 10):
    dust = 2.5 * KA / (KB - KA) * math.log10(x / PLAIN); dex = .55 * dust / 2.5; print('  ratio %.1f: dust would hide %.1f magnitudes of H-alpha; mass higher by %.2f dex, a factor of %.1f (page\'s second formula, light to the power 0.47: %.1f)' % (x, dust, dex, 10 ** dex, 10 ** (.47 * dust / 2.5)))

print('7. CANUCS-M1149-5226816')
x, e = R[OXY, 'six', "oxygen: wide light at alpha's width"]; print('  wide part of oxygen: %.1f errors; by the page\'s table it has %s of what a wind alone would need: 1 in %.1f' % (x / e, page[OXY]['oiii_broad_to_pred'], 1 / float(page[OXY]['oiii_broad_to_pred'])))

print('8. CHART: mean light from 750 to 2,250 km/s on the red side, and on the blue side where it is free')
T = read('chart.csv')
for name in dict.fromkeys(r['line'] for r in T):
    for side, a, b in (('red', 750, 2250), ('blue', -1650, -750)):
        k = [r for r in T if r['line'] == name and a < float(r['speed_kms']) < b]; print('  %-22s %-4s %.4f +- %.4f' % (name, side, sum(float(r['light']) for r in k) / len(k), math.sqrt(sum(float(r['error']) ** 2 for r in k)) / len(k)))
