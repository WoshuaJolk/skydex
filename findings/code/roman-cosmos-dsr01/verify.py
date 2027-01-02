"""Rechecks the numbers in this entry from the tables beside it. Python 3, no packages, offline."""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))

def solve(A, b):   # small linear system, Gaussian elimination
    n = len(b); M = [list(A[i])+[b[i]] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(n):
            if k != i:
                f = M[k][i]/M[i][i]; M[k] = [x-f*y for x, y in zip(M[k], M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]

print('signal in each image, at the place set by the other images')
im, ct = rd('images.csv'), rd('controls.csv')
for d in sorted({r['date'] for r in im}):
    s = [float(r['signal_to_noise_at_place_set_by_other_images']) for r in im if r['date'] == d and r['signal_to_noise_at_place_set_by_other_images']]
    c = [r for r in ct if r['date'] == d]; on = float(next(r for r in c if r['what'] == 'on the object')['stack_score'])
    di = [float(r['stack_score']) for r in c if r['what'] == 'displaced path']; pl = [int(r['images_above_3']) for r in c if r['what'] == 'displaced place']
    print('%s: %d of %d usable images above 3 sigma (most at %d places beside it: %d); stack %.1f, best of %d displaced paths %.1f, %d as high' % (d, sum(x > 3 for x in s), len(s), len(pl), max(pl), on, len(di), max(di), sum(x >= on for x in di)))

P = [{k: (float(v) if k not in ('filter', 'exposure') else v) for k, v in r.items()} for r in rd('positions.csv')]
n = [p for p in P if p['mjd_utc'] > 61385]; c0 = math.cos(math.radians(n[0]['dec_deg']))
fx = ln = 0; rate = []
for k, f in (('ra_deg', c0*3600), ('dec_deg', 3600)):
    t = [(p['mjd_utc']-n[0]['mjd_utc'])*24 for p in n]; y = [(p[k]-n[0][k])*f for p in n]; w = [p['sigma_arcsec']**-2 for p in n]; W = sum(w)
    mt = sum(a*b for a, b in zip(w, t))/W; my = sum(a*b for a, b in zip(w, y))/W; b = sum(a*(q-mt)*(z-my) for a, q, z in zip(w, t, y))/sum(a*(q-mt)**2 for a, q in zip(w, t))
    fx += sum(a*(z-my)**2 for a, z in zip(w, y)); ln += sum(a*(z-my-b*(q-mt))**2 for a, q, z in zip(w, t, y)); rate.append(b)
print('\n15 December, %d positions: chi-square %.0f for a fixed place, %.1f for a straight line (%d degrees of freedom); motion %.2f arcsec/h west, %.2f south' % (len(n), fx, ln, 2*len(n)-4, -rate[0], -rate[1]))

# distance: for each distance from Roman and each line-of-sight speed below escape, fit place and motion to both dates
GM = 0.01720209895**2*1.00134; AS = 206264.806
t0 = sum(p['mjd_utc'] for p in P)/len(P); a0 = math.radians(sum(p['ra_deg'] for p in P)/len(P)); d0 = math.radians(sum(p['dec_deg'] for p in P)/len(P))
L = (math.cos(d0)*math.cos(a0), math.cos(d0)*math.sin(a0), math.sin(d0)); E = (-math.sin(a0), math.cos(a0), 0.); N = (-math.sin(d0)*math.cos(a0), -math.sin(d0)*math.sin(a0), math.cos(d0))
dot = lambda a, b: sum(x*y for x, y in zip(a, b)); o0 = min(P, key=lambda p: abs(p['mjd_utc']-t0)); O0 = [o0['roman_%s_au' % k] for k in 'xyz']
Q = []
for p in P:
    a, d = math.radians(p['ra_deg']), math.radians(p['dec_deg']); u = (math.cos(d)*math.cos(a), math.cos(d)*math.sin(a), math.sin(d))
    Q.append((p['mjd_utc']-t0, dot(u, E)/dot(u, L), dot(u, N)/dot(u, L), [p['roman_%s_au' % k] for k in 'xyz'], math.hypot(p['sigma_arcsec'], .010)/AS))
best = []
for rho in [30+i*.25 for i in range(121)]+[1.5*1.02**i for i in range(151)]:
    X = [o+rho*l for o, l in zip(O0, L)]; R = math.sqrt(dot(X, X)); g = [-GM*x/R**3 for x in X]; esc = math.sqrt(2*GM/R)
    for j in range(-9, 10):
        vr = j/10*esc; chi = 0; v2 = vr*vr
        for ax, m in ((E, 1), (N, 2)):
            S = [[0, 0], [0, 0]]; B = [0, 0]; z = []
            for q in Q:
                t = q[0]; k = rho+vr*t-dot([a-b for a, b in zip(q[3], O0)], L)+dot(g, L)*t*t/2
                y = q[m]*k+dot([a-b for a, b in zip(q[3], O0)], ax)-dot(g, ax)*t*t/2; w = (q[4]*k)**-2; z.append((t, y, w))
                S[0][0] += w; S[0][1] += w*t; S[1][0] += w*t; S[1][1] += w*t*t; B[0] += w*y; B[1] += w*t*y
            x, v = solve(S, B); v2 += v*v; chi += sum(w*(y-x-v*t)**2 for t, y, w in z)
        if v2 < esc*esc: best.append((chi, R))
m = min(best); ok = [r for c, r in best if c < m[0]+4]
print('both dates, %d positions: best chi-square %.1f for %d degrees of freedom at %.1f au from the Sun; bound orbits within 4 of it: %.1f to %.1f au' % (len(P), m[0], 2*len(P)-6, m[1], min(ok), max(ok)))
print('best chi-square of any bound orbit nearer than 30 au: %.0f; nearer than 6 au: %.0f' % (min(c for c, r in best if r < 30), min(c for c, r in best if r < 6)))

if os.path.exists(os.path.join(H, 'search_scores.csv')):
    s = rd('search_scores.csv'); mi = [float(r['score']) for r in s if r['search'] == 'mirrored']; print('\nsearch: DSR01 %s, strongest of %d mirrored detections %.1f' % (next(r['score'] for r in s if r['what'] == 'DSR01'), len(mi), max(mi)))
    print('\nthe same tests on 15 December'); T = rd('same_tests_15_december.csv')
    for r in T: print('%-20s %-38s above 3 sigma %2s of %2s (beside %s)   stack %4s (displaced %4s)   line %s/%s' % (r['object'], r['kind'], r['images_above_3'], r['images_usable'], r['most_above_3_at_40_places_beside'], r['stack_score'], r['best_of_120_displaced'], r['chi2_straight_line'] or '-', r['degrees_of_freedom'] or '-'))
    for k in ('published', 'false detection of the mirrored search'):
        g = [r for r in T if r['kind'] == k]; A = [int(r['images_above_3']) > int(r['most_above_3_at_40_places_beside']) for r in g]; D = [float(r['stack_score']) > float(r['best_of_120_displaced']) for r in g]; X = [r['chi2_straight_line'] != '' and float(r['chi2_straight_line']) < 2*int(r['degrees_of_freedom']) for r in g]
        print('%s: %d; pass images %d, stack %d, straight line %d, all three %d' % (k, len(g), sum(A), sum(D), sum(X), sum(a and b and c for a, b, c in zip(A, D, X))))
