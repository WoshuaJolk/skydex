"""Counts the numbers of the follow-up again from the attached tables. Plain Python 3, no packages."""
import csv, math, os
D = os.path.dirname(os.path.abspath(__file__)); ok = []
def table(f): return list(csv.DictReader(open(os.path.join(D, f))))
def say(t, got, want, tol):
    ok.append(abs(got - want) <= tol); print('%-70s %8.3f  text %7.2f  %s' % (t, got, want, 'ok' if ok[-1] else 'DIFFERS'))
def strength(rows):
    u = [float(r['mJy_per_kg_s']) for r in rows]; c = [float(r['cloud_mJy']) for r in rows]; e = [float(r['cloud_error']) for r in rows]
    w = sum((a / b) ** 2 for a, b in zip(u, e)); return sum(a * x / b ** 2 for a, x, b in zip(u, c, e)) / w, w ** -.5
K = table('kondojiro.csv'); near = [r for r in K if r['group'] == 'near']; q, e = strength(near)
for r, a, b in zip(near, (5.0, 5.9, 9.6), (2.2, 2.4, 2.0)): x = strength([r]); say(r['day'] + ', kilograms a second', x[0], a, .06); say('   error', x[1], b, .06)
say('first measurement, three passages', q, 7.1, .06); say('   error', e, 1.3, .06); S = [q]
m = strength([r for r in K if r['group'] == 'middle']); say('3.9 to 4.5 au', m[0], 5.4, .06); say('   error', m[1], 2.0, .06)
m = strength([r for r in K if r['group'] == 'far']); say('beyond 4.5 au', m[0], .8, .06); say('   error', m[1], 3.1, .06)
N = table('nameless.csv')
for n, body, err, share in ((1, 6.0, 1.3, .63), (2, 6.1, 1.1, .76)):
    R = [r for r in N if r['round'] == str(n)]; sets = {}
    for r in R: sets.setdefault(r['set'], []).append(r)
    back = [strength(v)[0] / float(v[0]['planted_kg_s']) for v in sets.values() if v[0]['kind'] == 'planted']; x = strength([r for r in R if r['kind'] == 'Kondojiro'])
    say('measurement without names %d: Kondojiro' % n, x[0], body, .06); say('   error', x[1], err, .06); say('   planted clouds come back with', sum(back) / len(back), share, .006); S.append(x[0])
    say('   bare pieces beyond 3 errors', sum(abs(float(r['cloud_mJy']) / float(r['cloud_error'])) > 3 for r in R if r['kind'] == 'bare'), 0, 0)
say('mean of the three', sum(S) / 3, 6.4, .06)
def minus(rows, k, s=.0305):
    a = t = 0
    for r in rows: A, eA, G, eG, c = (float(r[x]) for x in ('point_mJy', 'point_error', 'cloud_mJy', 'cloud_error', 'correlation')); w = 1 / ((eG * k) ** 2 + (s * A) ** 2); a += w * (G * A - c * eA * eG); t += w * (A * A - eA * eA)
    return a / t
B = table('bare-asteroids.csv'); say('bare asteroids', len(B), 112, 0); say('   mean cloud in 100 parts of their light', 100 * minus(B, 1.16), -2.3, .06)
W = table('at-3.4-micrometers.csv'); body = [r for r in W if r['asteroid'] == '6144']; b = minus([r for r in W if r['asteroid'] != '6144'], 1.04)
h = [float(r['cloud_mJy']) - b * float(r['point_mJy']) for r in body]; e = [math.hypot(1.04 * float(r['cloud_error']), .0305 * float(r['point_mJy'])) for r in body]; w = sum(x ** -2 for x in e)
say('3.4 micrometers: cloud in mJy', sum(x / y ** 2 for x, y in zip(h, e)) / w, -.03, .006); say('   error', w ** -.5, .02, .006)
for kg, want in ((7.05, 4.5), (6.38, 4.2)):   # dust with the rock's own colors: 0.26, 0.18, 0.24 of the cloud at 4.6 would show at 3.4
    d = [kg * float(r['mJy_per_kg_s']) * c for r, c in zip(near, (.26, .18, .24))]; w = sum((a / b) ** 2 for a, b in zip(d, e)); s = sum(a * x / b ** 2 for a, x, b in zip(d, h, e)) / w
    es = math.hypot(w ** -.5, .0127 * sum(a * float(r['point_mJy']) / b ** 2 for a, r, b in zip(d, body, e)) / w); say('dust like the rock, for %.2f kg a second: errors missing' % kg, (1 - s) / es, want, .06)
# without August 2015
say('without August 2015, first measurement', strength(near[:2])[0], 5.4, .06); say('   in errors', strength(near[:2])[0] / strength(near[:2])[1], 3.3, .06)
for n, body_, x_ in ((1, 5.5, 3.9), (2, 5.2, 3.9)):
    R = [r for r in N if r['round'] == str(n) and r['kind'] == 'Kondojiro' and r['when'] != 'August 2015']; x = strength(R); say('   measurement without names %d' % n, x[0], body_, .06); say('   in errors', x[0] / x[1], x_, .06)
# how good are the errors of the two measurements without names: 24 pieces whose answer is known
for n, want in ((1, 4.1), (2, 4.8)):
    R = [r for r in N if r['round'] == str(n)]; z = [(float(r['cloud_mJy']) - float(r['planted_kg_s']) * float(r['mJy_per_kg_s'])) / float(r['cloud_error']) for r in R if r['kind'] != 'Kondojiro']
    x = strength([r for r in R if r['kind'] == 'Kondojiro']); say('without names %d: Kondojiro in errors as large as they really are' % n, x[0] / x[1] / math.sqrt(sum(a * a for a in z) / len(z)), want, .06)
# pictures taken inside the South Atlantic Anomaly
P = table('pictures.csv'); say('pictures', len(P), 37, 0); say('   inside the anomaly', sum(r['inside_anomaly'] == 'yes' for r in P), 5, 0); W = table('without-the-anomaly.csv')
for prog, a, b in (('fit', 6.4, 1.3), ('rings', 6.0, 1.1)): x = strength([r for r in W if r['program'] == prog and r['pictures'] != 'all']); say('without them, program "%s"' % prog, x[0], a, .06); say('   error', x[1], b, .06)
say('with the two passages close to the Milky Way, beyond 4.5 au', strength([r for r in K if r['group'] not in ('near', 'middle')])[0], 2.7, .06)
print('ALL %d NUMBERS AGREE' % len(ok) if all(ok) else '%d DIFFER' % ok.count(False)); raise SystemExit(not all(ok))
