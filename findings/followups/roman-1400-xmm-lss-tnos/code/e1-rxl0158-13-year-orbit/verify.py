"""Recomputes the numbers in this follow-up from the tables beside it. Python 3, no packages, offline."""
import csv, math, os
D = os.path.dirname(os.path.abspath(__file__))
def rows(f): return list(csv.DictReader(open(os.path.join(D, f))))
ctl = {}
for r in rows('controls.csv'): ctl.setdefault(r['stage'], []).append(float(r['best_score']))
img = rows('images.csv')
def score(sel, col):
    nights = {}
    for r in sel:
        if r[col]: nights.setdefault(r['night'], []).append((float(r[col]), float(r['expected_snr'])))
    U = W = 0; each = []
    for v in nights.values():
        w = math.sqrt(sum(e*e for _, e in v)); s = sum(z*e for z, e in v)/w
        each.append(s); U += w*max(-3.5, min(3.5, s)); W += w*w
    return U/math.sqrt(W), each, sum(1 for r in sel if r[col])
stage = lambda s: [r for r in img if r['stage'] == s]
# the test: best orbit out of the 20,000 drawn from the frozen fit
s, each, n = score(stage('2013-2023'), 'snr_test_orbit'); c = ctl['2013-2023']
print('TEST 2013-2023: score %.2f, %d exposures, %d positive, %d nights; best of %d shifted searches %.2f, %d as high' % (s, n, sum(float(r['snr_test_orbit']) > 0 for r in stage('2013-2023') if r['snr_test_orbit']), len(each), len(c), max(c), sum(x >= s for x in c)))
print('   lowest score with any one exposure left out: %.2f' % min(score([q for q in stage('2013-2023') if q is not r], 'snr_test_orbit')[0] for r in stage('2013-2023') if r['snr_test_orbit']))
# the search; its score comes from the search itself
k = ctl['2024+2025']; print('2024 and 2025 together: search score 8.25; best of %d shifted searches %.2f, %d as high' % (len(k), max(k), sum(x >= 8.25 for x in k)))
for st in ('2013-2023', '2024', '2025'):
    s, each, n = score(stage(st), 'snr_final_orbit'); print('final orbit, %s: score %.2f, %d exposures' % (st, s, n))
s, each, n = score(img, 'snr_final_orbit'); print('final orbit, all: score %.2f, %d exposures' % (s, n))
for b, col in (('g', .65), ('r', 0), ('i', -.2), ('z', -.3)):
    k = [(float(r['snr_final_orbit']), float(r['expected_snr'])) for r in img if r['band'] == b and r['snr_final_orbit']]; w = sum(e*e for _, e in k); a = sum(z*e for z, e in k)/w
    print('   %s: magnitude %.2f +- %.2f' % (b, 25.46+col-2.5*math.log10(a), 1.086/a/math.sqrt(w)))
o = {r['quantity']: float(r['value']) for r in rows('orbit.csv')}
GM = 0.00029591220828*(1+1/1047.35+1/3498.8+1/22903+1/19412)
r = [o[k] for k in 'xyz']; v = [o[k] for k in ('vx', 'vy', 'vz')]; c, s = math.cos(math.radians(23.4392911)), math.sin(math.radians(23.4392911))
rot = lambda p: [p[0], c*p[1]+s*p[2], -s*p[1]+c*p[2]]
r, v = rot(r), rot(v); R = math.sqrt(sum(x*x for x in r)); V2 = sum(x*x for x in v); rv = sum(x*y for x, y in zip(r, v))
h = [r[1]*v[2]-r[2]*v[1], r[2]*v[0]-r[0]*v[2], r[0]*v[1]-r[1]*v[0]]; H = math.sqrt(sum(x*x for x in h))
a = 1/(2/R-V2/GM); ev = [((V2-GM/R)*x-rv*y)/GM for x, y in zip(r, v)]; e = math.sqrt(sum(x*x for x in ev))
node = math.degrees(math.atan2(h[0], -h[1])) % 360; inc = math.degrees(math.acos(h[2]/H)); nd = math.radians(node)
w = math.degrees(math.atan2(ev[2]/math.sin(math.radians(inc)), ev[0]*math.cos(nd)+ev[1]*math.sin(nd))) % 360
E = math.atan2(rv/math.sqrt(GM*a), 1-R/a); M = E-e*math.sin(E); P = 2*math.pi*math.sqrt(a**3/GM)
print('orbit (barycentric): a %.2f au, e %.4f, q %.2f, Q %.1f au, i %.3f, node %.3f, argperi %.3f deg, period %.0f yr, distance %.2f au, last or next perihelion %.0f' % (a, e, a*(1-e), a*(1+e), inc, node, w, P/365.25, R, 2000+(o['epoch']-51544.5-M*P/(2*math.pi))/365.25))
A = rows('roman_positions.csv'); t = [float(q['mjd_utc']) for q in A]+[float(q['mjd_utc_mid']) for q in img]
chi = sum((float(q[k])/float(q['sigma_arcsec']))**2 for q in A for k in ('residual_east_arcsec', 'residual_north_arcsec'))
print('Roman: %d positions, chi2 %.1f; arc %.1f years' % (len(A), chi, (max(t)-min(t))/365.25))
seen = [r for r in rows('january.csv')]
print('January 2027: %d predicted places from MJD %s to %s' % (len(seen), seen[0]['mjd_utc'], seen[-1]['mjd_utc']))
