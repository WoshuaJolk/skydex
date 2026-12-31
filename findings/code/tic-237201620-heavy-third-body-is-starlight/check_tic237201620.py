"""TIC 237201620: orbit of the eclipsing pair from its clock, how far the light moves (Gaia), and what the third body can be."""
import csv, math, os
import numpy as np
from scipy.optimize import least_squares
from orbit_tools import visits, straight, held, span, anomaly, companion, abs_g, Lines
here = os.path.dirname(os.path.abspath(__file__)); C = 499.00478; P1 = .44299702; g = np.random.default_rng(6)
R = np.array([[float(x) for x in r] for r in list(csv.reader(open(here + '/eclipse_times.csv')))[1:]]).T; n, T, er = R[1], R[2], np.hypot(R[3], 10.)
late = (T - T[0] - (n - n[0])*P1)*86400; t = T - 2457936; x = (t - t.mean())/1000
def clock(m, deg):
    def f(p, full=False): X, Y, _ = anomaly(t[m], p[0], p[1], p[3]); D = np.c_[X*math.sin(p[2]) + Y*math.cos(p[2]), np.vander(x[m], deg + 1)]/s[m, None]; k = np.linalg.lstsq(D, late[m]/s[m], rcond=None)[0]; return k if full else late[m]/s[m] - D@k
    s = er
    for _ in range(2):
        r = min((least_squares(f, [P0, .25, w, 1500], x_scale=[50, .1, .3, 50], bounds=([1200, 0, -4, 300], [2600, .8, 8, 2600])) for P0 in (1650, 1800) for w in (-1.2, 1.9, 5.)), key=lambda r: r.cost); s = s*math.sqrt(2*r.cost/(m.sum() - deg - 6))
    k = f(r.x, True); e = np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac))); p = r.x.copy(); p[2] = (math.degrees(p[2]) + (180 if k[0] < 0 else 0)) % 360
    base = np.linalg.lstsq(np.vander(x[m], deg + 1), late[m], rcond=None)[0]; return p, e, abs(k[0]), np.std(late[m] - np.vander(x[m], deg + 1)@base), np.std(r.fun*s[m]), k
a = np.ones(len(t), bool); i = np.arange(len(t))
for _ in range(2):       # set aside times more than 100 s from the orbit fitted to the others
    p, e, A, r0, r1, k = clock(a, 1); X, Y, _x = anomaly(t, p[0], p[1], p[3]); w0 = math.radians(p[2] + (180 if k[0] < 0 else 0)); off = late - k[0]*(X*math.sin(w0) + Y*math.cos(w0)) - np.vander(x, 2)@k[1:]; off = off - np.median(off); a = np.abs(off) < 100
print('set aside: ' + ', '.join('sector %d (%+.0f s)' % (R[0][q], off[q]) for q in i[~a]))
for nm, m, dg in (('all', a, 1), ('odd', a & (i % 2 == 0), 1), ('even', a & (i % 2 == 1), 1), ('before 2023', a & (R[0] < 60), 1), ('with the times set aside', a | True, 1), ('all, steady period change allowed', a, 2)):
    p, e, A, r0, r1, k = clock(m, dg); print('eclipse clock, %s: %d times, scatter %.0f s without orbit, %.0f s with; P %.0f+-%.0f d, e %.2f+-%.2f, passage JD %.0f+-%.0f, pair a sin i %.0f light seconds = %.3f au' % (nm, m.sum(), r0, r1, p[0], e[0], p[1], e[1], p[3] + 2457936, e[3], A, A/C))
    if nm == 'all': own = (p[0], p[1], (p[2] + 180) % 360, p[3])
p, e, A, r0, r1, k = clock(a, 1); lin = np.vander(x, 2)@k[1:]; tt = np.arange(t.min(), t.max() + 20, 20.); X, Y, _ = anomaly(tt, p[0], p[1], p[3]); w0 = math.radians(p[2] + (180 if k[0] < 0 else 0)); mod = k[0]*(X*math.sin(w0) + Y*math.cos(w0))
w = csv.writer(open(here + '/clock.csv', 'w', newline='\n'), lineterminator='\n'); w.writerow(['year', 'measured_min', 'orbit_min']); yr = lambda t: 2017.5 + t/365.25
for q, u in zip(t[a], (late - lin)[a]): w.writerow(['%.3f' % yr(q), '%.3f' % (u/60), ''])
for q, u in zip(tt, mod): w.writerow(['%.3f' % yr(q), '', '%.3f' % (u/60)])
V = visits(here + '/gaia_visits.csv'); I = np.arange(40, 140.1, 1.); j = np.arange(len(V[0])); print('Gaia visits: %d, chi2 without orbit %.0f' % (len(j), straight(V)))
pub = (1729., .246, 119.3, 2459444. - 2457936)
for lab, orb in (('published clock orbit', pub), ('our clock orbit', own)):
    for nm, m, kk in (('all', j > -1, 1), ('errors doubled', j > -1, 2), ('odd', j % 2 == 0, 1), ('even', j % 2 == 1, 1)):
        c, sz, es = held(V[:, m], *orb, I, kk); print('  %s, %s: chi2 %.1f, tilt %.0f (%.0f to %.0f at 3 sigma), size %.3f+-%.3f mas' % (lab, nm, c.min(), I[c.argmin()], *span(I, c, 9), sz, es))
        if lab[0] == 'p' and nm == 'all': size, tilt, sc = sz, I[c.argmin()], math.sqrt(c.min()/(len(j) - 8)); es0 = es*sc
aAB = 593/215.032
for lab, plx in (('listed', .7550), ('corrected', .8111)):
    ph = size/plx; print('parallax %s: light moves on %.3f+-%.3f au, the pair on %.3f au; system abs. G %.2f' % (lab, ph, es0/plx, aAB, 12.660 + 5*math.log10(plx/100)))
    for m in (1.5, 1.88, 2.2):
        mc = float(companion(aAB, 1729., m)); a2 = aAB*(m + mc)/mc; lo, hi = (aAB - ph)/a2, (aAB + ph)/a2; M = 12.660 + 5*math.log10(plx/100)
        print('   pair %.2f suns: third body %.2f suns (edge-on; %.2f at a tilt of 80), gives %.0f%% or %.0f%% of the light = abs. G %.2f or %.2f; two equal ordinary stars %.2f' % (m, mc, companion(aAB/math.sin(math.radians(80)), 1729., m), 100*lo, 100*hi, M - 2.5*math.log10(lo), M - 2.5*math.log10(hi), abs_g(mc/2) - .753))
print('one ordinary star of 2.18 suns: abs. G %.2f; a heavier one is brighter' % abs_g(2.18))
L = Lines(here + '/spectra.csv'); o = L.wave(*pub[:3], 2459444.); K = np.arange(-40, 41, 4.); s = L.swings(o, K); side = lambda q: L.score(12.2*q) - L.score(-17.9*q); z = np.array([side(o[g.permutation(len(o))]) for _ in range(500)])
print('spectra %d: gain by swing along the wide orbit (above 0 third body): ' % len(o) + ' '.join('%+.0f:%.0f' % q for q in zip(K, s)))
print('  third body (+12.2) better than pair (-17.9) by %.0f; shuffled dates reach that in %.0f%%' % (side(o), 100*np.mean(z >= side(o)))); b = K[s.argmax()]*o; top = L.score(b)
print('  extra swing with the eclipse period: ' + ' '.join('%d km/s:%.0f' % (k, max(L.score(b + k*np.sin(2*np.pi*L.t/P1 + q)) for q in np.arange(0, 6.28, .4)) - top) for k in (30, 60, 120, 160)))
