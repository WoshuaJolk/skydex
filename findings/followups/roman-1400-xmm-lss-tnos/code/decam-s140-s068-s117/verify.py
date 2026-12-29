"""Recompute the numbers on the page from the tables in this folder. Python 3, no packages, no network."""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: list(csv.DictReader(open(os.path.join(H, f))))
I, S, O, L = rd('images.csv'), rd('shifted_scores.csv'), rd('orbits.csv'), rd('later_roman.csv')
MU = 0.00029591220828559 * (1 + 1/6023600 + 1/408523.71 + 1/328900.56 + 1/3098708 + 1/1047.3486 + 1/3497.898 + 1/22902.98 + 1/19412.24)
def score(r):
    s = [(float(x['snr_at_frozen_position']), float(x['weight'])) for x in r]
    return sum(a*b for a, b in s) / math.sqrt(sum(b*b for a, b in s))
def nights(r):
    n = {}
    for x in r: n[x['night']] = n.get(x['night'], 0) + float(x['snr_at_frozen_position']) * float(x['weight'])
    return sum(v > 0 for v in n.values()), len(n)
for o in O:
    i = o['object']; me = [x for x in I if x['object'] == i]; T = [x for x in me if x['set'] == 'test']; F = [x for x in me if x['set'] == 'fit']
    print(f"\n{i}: {len(me)} images ({len(F)} searched, {len(T)} unused), {len({x['night'] for x in me})} nights, {min(x['night'] for x in me)} to {max(x['night'] for x in me)}")
    early = lambda x: float(x['mjd_utc_mid']) < 60750
    for name, col, k in (('unused 2025-26 g', 'g_2025_26', lambda x: x['filter'] == 'g' and not early(x)), ('unused 2024 r+i', 'ri_2024', lambda x: x['filter'] in 'ri' and early(x)),
                         ('unused 2024 g', 'g_2024', lambda x: x['filter'] == 'g' and early(x)), ('all unused', 'all_unused', lambda x: True)):
        t = [x for x in T if k(x)]; c = [float(x[col]) for x in S if x['object'] == i]; a = score(t); p, n = nights(t)
        print(f"  {name:17s} {len(t):3d} images  score {a:5.2f}  nights positive {p}/{n}  shifted: max {max(c):.2f}, {sum(v >= a for v in c)} of {len(c)} as high")
    x = [float(o[k]) for k in ('x_au', 'y_au', 'z_au')]; v = [float(o[k]) for k in ('vx_au_d', 'vy_au_d', 'vz_au_d')]
    r = math.sqrt(sum(q*q for q in x)); a = 1 / (2/r - sum(q*q for q in v)/MU); h = (x[1]*v[2]-x[2]*v[1], x[2]*v[0]-x[0]*v[2], x[0]*v[1]-x[1]*v[0]); h2 = sum(q*q for q in h)
    e = math.sqrt(1 - h2/(MU*a)); ep = math.radians(23.4392911); inc = math.degrees(math.acos((h[2]*math.cos(ep) - h[1]*math.sin(ep)) / math.sqrt(h2)))
    print(f"  barycentric orbit: a {a:.2f} au, e {e:.3f}, i {inc:.2f} deg, perihelion {a*(1-e):.2f} au, distance now {r:.2f} au")
    l = [q for q in L if q['object'] == i]
    for w in ('frozen', 'final'):
        dx = [float(q[w+'_dx_mas']) for q in l]; dy = [float(q[w+'_dy_mas']) for q in l]
        print(f"  {len(l)} later Roman positions minus {w} orbit: mean {sum(dx)/len(l):+.0f}, {sum(dy)/len(l):+.0f} mas; chi2 {sum((p*p+q*q)/float(z['err_mas'])**2 for p, q, z in zip(dx, dy, l)):.0f} for {2*len(l)} values")
