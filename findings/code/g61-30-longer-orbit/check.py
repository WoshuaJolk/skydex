"""Recomputes the numbers of the entry. Needs numpy and scipy; runs offline in about a minute. Exits 0 if all agree."""
import sys, numpy as np
from scipy.optimize import least_squares
import free_period as F, test, acceleration
from orbit import *

bad = []
def ck(n, got, want, tol):
    ok = abs(got - want) <= tol; print('ok  ' if ok else 'BAD ', n, '%.5g' % got, '(text: %g)' % want)
    if not ok: bad.append(n)

N, res, v = test.run()
ck('transit points', N, 62, 0); ck('test: listed orbit chi2', res['listed'][0], 41023, 5); ck('test: longer orbit chi2', res['long'][0], 131.3, 1); ck('test: verdict is longer orbit', v == 'LONG', 1, 0)
s = F.fit(F.START); p = s.x
ck('free period: velocities and positions', len(F.t) + len(F.G), 136, 0); ck('  period (d)', p[0], 5602, 5); ck('  e', p[2], 0.929, 0.001); ck('  K (km/s)', p[4], 8.00, 0.02); ck('  inclination (deg)', np.degrees(p[8]), 102, 1); ck('  chi2', 2*s.cost, 140.2, 0.5)
for P, want in ((4600, 418), (5000, 277), (6000, 737)):
    ck('chi2 with period fixed at %d d' % P, 2*min(F.fit(np.r_[P, x[1:]], P=P).cost for x in (F.START, np.r_[F.START[:7], F.START[7]+np.pi, np.pi-F.START[8]])), want, 3)
scan = [l.strip().split(',') for l in open(H/'scan.csv')][1:]
far = [float(r[2]) for r in scan if r[2] and abs(float(r[0]) - 5600) > 1000]
ck('scan.csv: lowest chi2 more than 1000 d from 5600', min(far), 445, 2)
F_, M = 1.036149e-7*(1 - p[2]**2)**1.5*p[4]**3*p[0], {}
ck('mass function (Suns)', F_, 0.0150, 0.0002)
for m1, want in ((0.96, 0.293), (1.02, 0.304)):
    m = np.linspace(0.05, 1, 95001); f = F_/np.sin(p[8])**3
    ck('companion mass for primary %.2f' % m1, m[np.argmin(np.abs(m**3/(m1+m)**2 - f))], want, 0.002)
a = acceleration.all_models()
dev = lambda k: float(np.max(np.abs(a[k][1] - acceleration.DR4)/acceleration.ERR))
ck('my 9-term fit of the positions against DR4, largest difference (DR4 errors)', dev('real positions'), 0.4, 0.3)
ck('free-period orbit against DR4, largest difference', dev('free-period orbit'), 2.1, 0.2)
ck('listed orbit against DR4, largest difference above 50', dev('listed orbit of the test') > 50, 1, 0)
def velocities_alone(P0, span):
    o = F.old; res = []
    for T0 in np.arange(0, 1, 1/24):
        for w in np.arange(0, 6.28, 1.05):
            r = lambda p: (o[:, 1] - rvmodel(o[:, 0], *p))/o[:, 2]
            res.append(least_squares(r, [P0, o[:, 0].min()+T0*P0, 0.85, w, 8, -20], bounds=([P0-span, -np.inf, 0, -np.inf, 0, -np.inf], [P0+span, np.inf, 0.985, np.inf, 40, np.inf]), x_scale=[20, 20, 0.02, 0.1, 1, 1], max_nfev=80))
    b = min(res, key=lambda s: s.cost)
    return b.x[0], 2*b.cost, np.sqrt(np.mean((b.fun*o[:, 2])**2))
for P0, span, want in ((2310, 500, (2311, 119.4, 0.81)), (5600, 900, (5421, 41.9, 0.51))):
    got = velocities_alone(P0, span)
    for n, g, w, t in zip(('period', 'chi2', 'rms'), got, want, (3, 0.5, 0.01)):
        ck('published velocities alone near %d d, %s' % (P0, n), g, w, t)
print('FAILED: ' + ', '.join(bad) if bad else 'ALL OK'); sys.exit(bool(bad))
