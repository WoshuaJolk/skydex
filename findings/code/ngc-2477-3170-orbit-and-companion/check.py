"""Recomputes the numbers of the entry. Needs numpy and scipy; offline, under a minute. Exits 0 if all agree."""
import sys
from model import *
bad = []
def ck(n, got, want, tol):
    ok = abs(got - want) <= tol; print('ok  ' if ok else 'BAD ', n, '%.5g' % got, '(text: %g)' % want)
    if not ok: bad.append(n)
for lab, floor, want in (('0.05 mas floor', .05, dict(P=5748, e=.503, omega=251.9, K=3.61, node=271.4, tilt=59.3, a1=1.92, plx=.645, pmra=-2.437, pmdec=.887, chi=51.9, chi_v=28.3, chi_p=23.5, a=173.6, b=53.9, m2=.63, f=.0181)),
                         ('no floor', 0., dict(P=5747, e=.514, tilt=60.8, chi_p=87.9, a=312.7, b=62.8, m2=.62))):
    j = Joint(floor); V = {P: j.velocities_only(P) for P in (5110, 5728)}; A = {P: j.at(P, V[P][0]) for P in V}
    P, q, c, eP = j.free(5750, A[5728][0]); r = j.residuals(q, P, full=True); print('--', lab)
    r['a'] = (A[5110][1] - V[5110][1]) - (A[5728][1] - V[5728][1]); r['m2'], r['f'] = companion(r, 2.33); P2, q2, c2, _ = j.free(11550, j.at(11550)[0]); r['b'] = c2 - c
    tol = dict(P=1, omega=.5, node=.5, tilt=.2, chi=.3, chi_v=.3, chi_p=.3, a=.5, b=.5, f=.0001)
    for k, w in want.items(): ck(k, r[k], w, tol.get(k, .006))
    if floor:
        late = np.array([[float(x) for x in l.split(',')[:3]] for l in open(H/'velocities_check.csv').read().split('\n')[1:] if l]).T
        for n, p, x, w in (('new orbit', P, q, (1.1, 2.0)), ('5110 d', 5110, A[5110][0], (2.8, 5.0)), ('twice the period', P2, q2, (4.3, 7.3))):
            m, d = j.velocity(x, p, late[0]); z = sorted([np.abs((late[1] - m)/late[2]).max(), np.abs((late[1] - m - d)/late[2]).max()]); print('   two later velocities, %s: worst miss in errors %.2f to %.2f' % (n, *z))
            ck('later velocities, %s, low' % n, z[0], w[0], .1); ck('later velocities, %s, high' % n, z[1], w[1], .1)
        pa = [j.positions_alone(p) for p in (4000, 5110, 5728, 8000, 11500)]; ck('positions alone, lowest chi2', min(pa), 20.8, .1); ck('positions alone, highest chi2', max(pa), 21.0, .1)
        jb = Joint(floor, plx_bias=-.064); Pb, qb, _, _ = jb.free(P, q); rb = jb.residuals(qb, Pb, full=True); ck('parallax bias allowed: period', Pb, 5751, 1); ck('same, tilt', rb['tilt'], 61.7, .1); ck('same, companion', companion(rb, 2.33)[0], .61, .005)
        ck('velocity chi2 at 5110', V[5110][1], 192.9, .3); ck('velocity chi2 at 5728', V[5728][1], 25.1, .3); ck('other period (d)', P2, 11583, 5); keep = r
        ck('period error from curvature', eP, 21, 1); ck('transits', j.n, 94, 0); ck('velocities', len(j.t), 42, 0); ck('first transit', j.T.min(), 2456963, 1); ck('last transit', j.T.max(), 2458820, 1)
    else: ck('median transit error (mas)', np.median(j.err), .027, .0005); ck('position chi2 per transit', r['chi_p']/j.n, .94, .01)
for m, w in ((2.1, .59), (2.5, .66)): ck('companion for a %.1f-Sun giant' % m, companion(keep, m)[0], w, .005)
ck('change in published errors', (keep['P'] - 5110)/132, 4.8, .05)
B = table('bootstrap.csv')
for n, k, w, t in (('period', 0, (5674, 5718, 5746, 5758, 5773), 1), ('e', 1, (.465, .482, .503, .528, .551), .001), ('K', 2, (3.29, 3.44, 3.61, 3.76, 3.89), .01), ('tilt', 3, (56.2, 57.7, 59.4, 61.2, 62.3), .1), ('companion', 4, (.56, .59, .63, .66, .69), .005)):
    for p, g, x in zip((2.5, 16, 50, 84, 97.5), np.percentile(B[:, k], (2.5, 16, 50, 84, 97.5)), w): ck('resamples: %s, %g per cent' % (n, p), g, x, t)
ck('resamples better near twice the period', np.sum(B[:, 7] < B[:, 5]), 2, 0); ck('resamples', len(B), 400, 0)
C = table('control.csv')
for P, w in ((5728, 19), (5110, 0), (11500, 0)): ck('control: truth %d passes of 20' % P, C[C[:, 0] == P, 4].sum(), w, 0)
S = table('scan.csv'); ck('scan: lowest chi2 over 8000 d', S[S[:, 0] >= 8000, 2].min(), 105.9, .3); ck('scan: 5110', S[S[:, 0] == 5110, 2][0], 394.3, .3)
ck('grid margin over 8000 d at rule grid (11500)', S[S[:, 0] == 11500, 2][0] - S[S[:, 0] == 5750, 2][0], 57., .3)
# motion of the cluster (Hunt and Reffert 2023, means and spreads copied from VizieR)
ck('motion off the cluster mean, RA, spreads', abs(keep['pmra'] + 2.427)/.151, .07, .02); ck('same, Dec', abs(keep['pmdec'] - .908)/.158, .13, .03)
print('FAILED: ' + ', '.join(bad) if bad else 'ALL OK'); sys.exit(bool(bad))
