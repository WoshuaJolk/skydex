"""Recomputes the numbers in this follow-up from the tables beside it. Python 3, no packages, offline."""
import csv, math, os
D = os.path.dirname(os.path.abspath(__file__))
def rows(f): return list(csv.DictReader(open(os.path.join(D, f))))
clip = lambda v, m: max(-m, min(m, v))
ctl = {}
for r in rows('controls.csv'): ctl.setdefault(r['stage'], []).append(float(r['best_score']))
img = rows('images.csv')
def score(sel, detail=False):
    n = {}
    for r in sel: n.setdefault(r['night'], []).append((float(r['snr']), float(r['expected_snr_at_r24.1'])))
    U = W = 0; each = []
    for v in n.values():
        w2 = sum(e*e for _, e in v)
        s = sum(clip(z, 6)*e for z, e in v)/math.sqrt(w2)
        each.append(s); U += clip(s, 5)*math.sqrt(w2); W += w2
    return U/math.sqrt(W), each
print('2024 (tentative): score 6.76 from the search; best of %d shifted searches %.2f' % (len(ctl['2024']), max(ctl['2024'])))
for st in ('2017-2020', '2014-2016'):
    sel = [r for r in img if r['stage'] == st]; s, each = score(sel)
    print('%s: score %.2f, %d exposures, %d nights, %d nights positive; best of %d shifted searches %.2f' % (st, s, len(sel), len(each), sum(e > 0 for e in each), len(ctl[st]), max(ctl[st])))
    print('   by band:', {b: round(score([r for r in sel if r['band'] == b])[0], 1) for b in ('VR', 'g', 'r', 'i', 'z') if any(r['band'] == b for r in sel)})
o = {r['quantity']: float(r['value']) for r in rows('orbit.csv')}
GM = 0.01720209895**2*1.00134
r = [o[k] for k in 'xyz']; v = [o[k] for k in ('vx', 'vy', 'vz')]
c, s = math.cos(math.radians(23.4392911)), math.sin(math.radians(23.4392911))
rot = lambda p: [p[0], c*p[1]+s*p[2], -s*p[1]+c*p[2]]
r, v = rot(r), rot(v); R = math.sqrt(sum(x*x for x in r)); V2 = sum(x*x for x in v); rv = sum(x*y for x, y in zip(r, v))
h = [r[1]*v[2]-r[2]*v[1], r[2]*v[0]-r[0]*v[2], r[0]*v[1]-r[1]*v[0]]; H = math.sqrt(sum(x*x for x in h))
a = 1/(2/R-V2/GM); ev = [((V2-GM/R)*x-rv*y)/GM for x, y in zip(r, v)]; e = math.sqrt(sum(x*x for x in ev))
node = math.degrees(math.atan2(h[0], -h[1])) % 360; inc = math.degrees(math.acos(h[2]/H)); nd = math.radians(node)
w = math.degrees(math.atan2(ev[2]/math.sin(math.radians(inc)), ev[0]*math.cos(nd)+ev[1]*math.sin(nd))) % 360
E = math.atan2(rv/math.sqrt(GM*a), 1-R/a); M = E-e*math.sin(E); P = 2*math.pi*math.sqrt(a**3/GM)
print('orbit (barycentric): a %.2f au, e %.4f, q %.2f, Q %.1f au, i %.3f, node %.3f, argperi %.3f deg, period %.0f yr, distance %.2f au, perihelion passage %.1f' % (a, e, a*(1-e), a*(1+e), inc, node, w, P/365.25, R, 2000+(o['epoch']-51544.5-M*P/(2*math.pi))/365.25))
A = rows('astrometry.csv')
chi = sum((float(q['residual_ra_arcsec'])/float(q['sigma_arcsec']))**2+(float(q['residual_dec_arcsec'])/float(q['sigma_arcsec']))**2 for q in A)
print('fit: %d positions, arc %.1f yr, chi2 %.1f for %d degrees of freedom' % (len(A), (max(float(q['mjd_utc']) for q in A)-min(float(q['mjd_utc']) for q in A))/365.25, chi, 2*len(A)-6))
