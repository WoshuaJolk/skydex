"""Counts the entry's numbers again. Plain Python, no packages: python3 check.py"""
import csv, os, math, sys
H = os.path.dirname(os.path.abspath(__file__)) + '/'
R = list(csv.DictReader(open(H + 'scans.csv')))
ok = True
def say(what, good):
    global ok
    ok &= bool(good); print('ok   ' if good else 'WRONG', what)
def half(place, spring, um='12'):
    r = [q for q in R if q['place'].startswith(place) and q['micrometers'] == um and (q['utc_1983'][5:7] in ('03', '04')) == spring]
    a = [float(q['jy']) for q in r]; s = [float(q['error']) for q in r]
    m, noise = sum(a) / len(a), math.sqrt(sum(x * x for x in s)) / len(s)
    scatter = math.sqrt(sum((x - m) ** 2 for x in a) / (len(a) - 1) / len(a)) if len(a) > 2 else 0
    return m, max(noise, scatter), r  # the larger of the two errors of the mean; two scans don't show a scatter
C = 'IRAS 18407-1400'
s, es, S = half(C, True); a, ea, A = half(C, False)
print('spring %.2f +- %.2f (%d scans), October %.2f +- %.2f (%d scans)' % (s, es, len(S), a, ea, len(A)))
say('3.13 +- 0.22 in seven scans', len(S) == 7 and '%.2f %.2f' % (s, es) == '3.13 0.22')
say('0.70 +- 0.18 in two scans', len(A) == 2 and '%.2f %.2f' % (a, ea) == '0.70 0.18')
say('ratio 0.22, 8.4 errors apart', '%.2f %.1f' % (a / s, (s - a) / math.hypot(es, ea)) == '0.22 8.4')
n, en, _ = half('V4077', True); o, eo, _ = half('V4077', False)
say('the nova: 22.8 +- 0.9, then 2.46 +- 0.12', '%.1f %.1f %.2f %.2f' % (n, en, o, eo) == '22.8 0.9 2.46 0.12')
P = [q for q in csv.DictReader(open(H + 'team-passes.csv')) if q['iras'] == '18407-1400']
say("the IRAS team's values: 3.59, 2.84, 0.76; without the last one their mean is the catalog's 3.18", ['%.2f' % float(q['jy_12']) for q in P] == ['3.59', '2.84', '0.76'] and abs(math.sqrt(float(P[0]['jy_12']) * float(P[1]['jy_12'])) - float(P[0]['catalog_jy_12'])) < .02)
say('October by spring in them 0.24', '%.2f' % (2 * float(P[2]['jy_12']) / (float(P[0]['jy_12']) + float(P[1]['jy_12']))) == '0.24')
say('every spring scan at least four errors', all(float(q['jy']) >= 4 * float(q['error']) and q['fitted'] == 'yes' for q in S))
m = [float(q['along_the_scan_arcsec']) for q in S]
say('stands still within 7 arcseconds', max(m) - min(m) <= 7)
half_length = 4.55 / 2 * 60  # arcseconds, a 12-micrometer detector across the scan
off = [60 * float(q['detector_middle_beside_place_arcmin']) for q in S]
lo = max(o - half_length for o in off); hi = min(o + half_length for o in off)  # plus means that the detector's middle passed east of the place
say('seen by all seven detectors only between %.0f and %.0f arcseconds east' % (lo, hi), max(-lo, hi) < 55)
say('the red giant 92 arcseconds west is out of reach for at least two', sum(abs(o + 92) > half_length for o in off) >= 2)
X = list(csv.DictReader(open(H + 'crossings.csv')))
sp = [q for q in X if q['utc_1983'][5:7] < '06']; oc = [q for q in X if q['utc_1983'][5:7] == '10' and q['detector'] != '54']  # number 54 is shorter and passes beside the place
def mean(rows, k): return sum(float(q[k]) for q in rows) / len(rows)
def noise(rows): return math.sqrt(sum(float(q['scanpi_error']) ** 2 for q in rows)) / len(rows)
m8 = mean(sp, 'scanpi_jy'); e8 = math.sqrt(sum((float(q['scanpi_jy']) - m8) ** 2 for q in sp) / (len(sp) - 1) / len(sp)); m4, e4 = mean(oc, 'scanpi_jy'), noise(oc)
say('all crossings: 3.17 +- 0.20 (8), then 0.72 +- 0.15 (4), ratio 0.23', (len(sp), len(oc)) == (8, 4) and '%.2f %.2f %.2f %.2f %.2f' % (m8, e8, m4, e4, m4 / m8) == '3.17 0.20 0.72 0.15 0.23')
say('the counted ones are those of scans.csv', sorted(float(q['jy']) for q in S + A) == sorted(float(q['scanpi_jy']) for q in X if q['counted_in_the_test'] == 'yes'))
two = {d: ['%.1f' % float(q['scanpi_jy']) for q in X if q['detector'] == d] for d in ('50', '52')}
say('detectors 50 and 52: 3.4 and 3.5 in March, 0.8 and 0.7 in October', two == {'50': ['3.4', '0.8'], '52': ['3.5', '0.7']})
star = {q['utc_1983']: float(q['jy']) for q in R if q['place'] == 'IRAS 18405-1349' and q['micrometers'] == '12'}
say('three seconds earlier detector 50 saw IRAS 18405-1349 at 5.5 janskys (spring: 4.9 to 5.9)', star['1983-10-10T08:48:37'] == 5.5 and '%.1f %.1f' % (min(v for t, v in star.items() if t < '1983-06'), max(v for t, v in star.items() if t < '1983-06')) == '4.9 5.9')
say("today's stars explain 0.05 to 0.18 janskys of October", [min(float(q['stars_of_2010_jy']) for q in oc), max(float(q['stars_of_2010_jy']) for q in oc)] == [.05, .18])
say('of 350 other spots three have as much left over', (sum(int(q['other_spots']) for q in oc), sum(int(q['other_spots_as_bright']) for q in oc)) == (350, 3))
print("left over without today's stars: spring %.2f, October %.2f" % (mean(sp, 'left_over_jy'), mean(oc, 'left_over_jy')))
def ratio(p): return half(p, False)[0] / half(p, True)[0]
T = {'IRAS 18405-1349': 1.13, 'IRAS 18422-1344': .93, 'IRAS 18369-1357': .84, 'IRAS 18372-1426': .78, 'IRAS 18422-1312': 2.0, 'V4077': .11, 'IRAS 17117-2735': .25}
for p, v in T.items(): say('%s: October by spring %.2f' % (p, ratio(p)), abs(ratio(p) - v) < .006)
N = {q['role'] + '|' + q['what_it_was']: q for q in csv.DictReader(open(H + 'nameless.csv'))}
c = next(q for k, q in N.items() if k.startswith('the candidate'))
say('without names: faded, 2.42 to 0.61', c['word'] == 'faded' and c['early'][:5] == '2.424' and c['late'] == '0.605')
want = {'nova': 'faded', '3.0 then 0.6': 'faded', '2.5 then 0': 'faded', 'Mira': 'risen'}
ch = [q for q in N.values() if q['role'] == 'surely changes']
say('four of four sure changes recognized', len(ch) == 4 and all(any(w in q['what_it_was'] and q['word'] == x for w, x in want.items()) for q in ch))
st = [q for q in N.values() if q['role'] == 'steady']
say('none of five steady places called faded', len(st) == 5 and all(q['word'] in ('steady', 'nothing') for q in st))
O = {q['iras']: q for q in csv.DictReader(open(H + 'open.csv'))}
say('the map of 1983 holds 43 in 100 of the listed light', O['18407-1400']['map_1983_share'] == '0.43')
say('eleven gone, 33 undecided', sum(1 for _ in open(H + 'gone.csv')) == 12 and sum(1 for _ in open(H + 'open.csv')) == 34)
print('all right' if ok else 'something differs'); sys.exit(not ok)
