"""Recomputes the numbers of the entry. Needs numpy and scipy; offline, about a minute. Exits 0 if all agree."""
import sys
from model import *
bad = []
def ck(n, got, want, tol):
    ok = abs(got - want) <= tol; print('ok  ' if ok else 'BAD ', n, '%.6g' % got, '(text: %g)' % want, flush=True)
    if not ok: bad.append(n)
L = {int(r[0]): r[1:] for r in table('orbits_2018.csv')}
print('-- control: figure points of four other stars, DR4 orbits')
for r, w in zip(table('controls_dr4.csv'), (.42, .44, .75, .80)):
    h = int(r[0]); p = table('figure_points.csv', h); ck('HIP %d rms' % h, score(places(p[:, 0], *L[h][:2]), p[:, 1], p[:, 2], r[1:6], r[6])[0], w, .006)
print('-- (a) positions alone')
for h, listed, new, w in ((40479, 58.206, 43.68, (7889.7, 3183.2, 19.1, 43.681)), (43004, 70.69, 117.68, (46451.5, 34999.7, 36.1, 117.656)), (1063, 11.2153, 15.977, (1075.4, 956.0, 61.5, 15.975)), (113770, 5.2146, 3.2297, (78.9, 65.5, 46.9, 3.230))):
    G = table('transits.csv', h); a, b, n = positions_only(G, listed)[0], positions_only(G, new), positions_only(G)[0]
    for lab, g, x in zip(('no orbit', 'listed period', 'DR4 period'), (n, a, b[0]), w): ck('HIP %d chi2, %s' % (h, lab), g, x, .5)
    ck('   period (d)', b[1], w[3], .002)
fits = {}
print('-- DR4 velocities and positions together')
for h, listed, new, w in ((40479, 58.206, 43.68, (18628, 43.671, .101, 13.17, 141.7, 9.5, 22.5)), (43004, 70.69, 117.68, (11919, 117.680, .204, 8.42, 29.9, 22.6, 41.5)), (1063, 11.2153, 15.977, (444855, 15.9773, .110, 36.23, 96.3, 157.7, 64.1))):
    V = table('velocities_dr4.csv', h); j = Joint([V], table('transits.csv', h)); ck('HIP %d DR4 velocities at the listed period, chi2' % h, j.velocities_only(listed)[1], w[0], 2)
    r = fits[h] = j.fit(new)
    for k, x, t in zip(('P', 'e', 'K', 'tilt', 'chi_v', 'chi_p'), w[1:], (.0006, .0006, .006, .06, .3, .3)): ck('   ' + k, r[k], x, t)
el = {h: [fits[h][k] for k in ('P', 'T', 'e', 'omega', 'K')] for h in fits}
print('-- (b) to (d) older velocities read from the figure'); rng = np.random.default_rng(5)
for h, parts, w in ((40479, 3, (.75, 0, .0)), (43004, 5, (.66, 106, -2.0))):
    p = table('figure_points.csv', h); k = p[:, 2] > 0; t = places(p[:, 0], *L[h][:2]); g0 = fits[h]['gamma'][0]; b = score(t, p[:, 1], p[:, 2], el[h], g0); ck('HIP %d (b) rms' % h, b[0], w[0], .006)
    n = 0
    for _ in range(2000):
        v = p[:, 1].copy(); v[k] = rng.permutation(v[k]); n += score(t, v, p[:, 2], el[h], g0)[0] <= b[0]
    ck('   (c) shuffles as good, of 2000', n, w[1], 0 if h == 40479 else 20)
    q = el[h][0]/parts; sh = np.arange(-q/2, q/2, .25); x = np.array([score(t, p[:, 1], p[:, 2], el[h], g0, s)[0] for s in sh]); ck('   (d) best shift in time (d)', sh[x.argmin()], w[2], .05 if h == 40479 else .3)
    if h == 40479:
        old = np.c_[b[2], p[:, 1], np.full(len(p), .8)][k]; ck('   zero point against DR4 (km/s)', b[1] - g0, -.85, .02); ck('   low-weight point off by', b[3][~k][0], -2.5, .06)
print('-- (e) HARPS, 20 November 2015'); v = table('harps_lines.csv')[:, 1]; m = np.median(v); t = np.array([2457346.8624])
ck('lines', len(v), 21, 0); ck('velocity', m, -55.20, .006); ck('error', 1.25*1.4826*np.median(abs(v - m))/np.sqrt(len(v)), .02, .005)
ck('orbit of 43.67 d says', rv(t, *el[40479])[0] + fits[40479]['gamma'][0], -55.16, .01); ck('orbit of 2018 says', rv(t, *L[40479][:5])[0] + L[40479][5], -59.68, .01)
print('-- added by the second test'); p = table('figure_points.csv', 40479); ph = L[40479][1] + 58.206*p[:, 0]; k = p[:, 2] > 0; A = np.c_[ph, p[:, 1], np.full(len(p), .8)][k]
hp = [[L[40479][1] + 58.206*((t[0] - L[40479][1])/58.206 % 1), m - .86, .3]]
ck('58.2 d refitted to the older velocities, chi2', Joint([A], table('transits.csv', 40479)).velocities_only(58.206)[1], 18.3, .3); ck('   with HARPS added', Joint([np.r_[A, hp]], table('transits.csv', 40479)).velocities_only(58.206)[1], 35.3, .3)
T = places(p[:, 0], *L[40479][:2]); n = 0
for _ in range(200): q = el[40479].copy(); q[0] = rng.uniform(20, 150); q[1] += rng.uniform(0, 1)*q[0]; n += score(T, p[:, 1], p[:, 2], q, fits[40479]['gamma'][0])[0] <= .75
ck('orbits of random period that fit as well, of 200 (many)', n, 165, 35)
print('-- one fit of all three sets, HIP 40479'); j = Joint([old, table('velocities_dr4.csv', 40479)], table('transits.csv', 40479)); r = j.fit(43.68)
for k, x, tl in (('P', 43.6736, .0006), ('P_err', .003, .0006), ('e', .104, .001), ('omega', 232, .6), ('K', 13.19, .01), ('tilt', 141.6, .1), ('chi_v', 19.8, .1), ('chi_p', 21.7, .1)): ck('   ' + k, r[k], x, tl)
ck('cycles a year between the two periods', 365.25*(1/r['P'] - 1/58.206), 2.09, .01); ck('58.206 in units of the period', 58.206/r['P'], 1.333, .001)
print('-- free period scan of the positions (scan.csv, written by scan.py)'); s = table('scan.csv')
for h, P, x in ((40479, 43.658, 1695.), (43004, 117.90, 8914.9), (1063, 15.978, 572.2), (113770, 12.226, None)):
    a = s[s[:, 0] == h][:, 1:]; o = a[np.argsort(a[:, 1])]; ck('HIP %d best period' % h, o[0, 0], P, .01)
    if x: ck('   next separate period, chi2', o[abs(o[:, 0]/P - 1) > .1][0, 1], x, .2)
print('FAILED: ' + ', '.join(bad) if bad else 'ALL OK'); sys.exit(bool(bad))
