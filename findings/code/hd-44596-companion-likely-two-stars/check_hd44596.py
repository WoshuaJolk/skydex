"""HD 44596: mass of the unseen companion from the pulses (a clock) and Gaia's tilt; its light from how far the light moves."""
import csv, math, os
import numpy as np
from scipy.optimize import least_squares
from orbit_tools import visits, straight, free, free_errors, anomaly, companion, abs_g
here = os.path.dirname(os.path.abspath(__file__)); C = 499.00478          # light seconds per au
d = np.array([[float(x) for x in r] for r in list(csv.reader(open(here + '/pulse_delays.csv')))[1:]]).T; t = d[0] - 2457936; y, s = d[1], d[2]
def orbit(p, t): X, Y, _ = anomaly(t, p[0], p[1], p[3]); return p[4]*(X*math.sin(p[2]) + Y*math.cos(p[2]))
def pulses(m, s=s):
    # a trial frequency error of the pulses looks like a straight line, so a line is fitted along with the orbit
    def f(p): r = (y - orbit(p, t))[m]; A = np.c_[np.ones(m.sum()), t[m]/1000]/s[m, None]; return r/s[m] - A@np.linalg.lstsq(A, r/s[m], rcond=None)[0]
    r = min((least_squares(f, [200.5, .5, .5, T, 260], x_scale=[1, .1, .2, 5, 20], bounds=([190, 0, -4, 0, 50], [210, .9, 5, 900, 600])) for T in (500, 560, 620)), key=lambda r: r.cost); return r.x, np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac))), 2*r.cost, m.sum()
a = np.ones(len(t), bool); n = np.arange(len(t))
for nm, m in (('all', a), ('odd', n % 2 == 0), ('even', n % 2 == 1), ('first half', n < len(t)/2), ('second half', n >= len(t)/2)):
    p, e, c, k = pulses(m); print('pulses, %-11s: %d delays, chi2 %.0f, P %.1f+-%.1f d, e %.2f+-%.2f, direction %.0f+-%.0f deg, a1 sin i %.0f+-%.0f light seconds' % (nm, k, c, p[0], e[0], p[1], e[1], math.degrees(p[2]), math.degrees(e[2]), p[4], e[4]))
V = visits(here + '/gaia_visits.csv'); b, e = free_errors(V, 200.5, .55)
print('Gaia visits: %d, chi2 without orbit %.0f, with %.1f; P %.1f+-%.1f, e %.2f+-%.2f, size %.3f+-%.3f mas, tilt %.1f+-%.1f deg' % (len(V[0]), straight(V), b[0], b[1], e[1], b[2], e[2], b[4], e[4], b[5], e[5]))
k = np.arange(len(V[0]))
for nm, m in (('odd', k % 2 == 0), ('even', k % 2 == 1)): q = free(V[:, m], 200.5, .55); print('   %s visits: size %.3f mas, tilt %.1f' % (nm, q[4], q[5]))
q = free(V, 200.5, .55, 2.); print('   errors doubled: size %.3f, tilt %.1f' % (q[4], q[5]))
g = np.random.default_rng(4); N = 40000; G = lambda m, s: g.normal(m, s, N); Q = lambda v: '%.3g (%.3g to %.3g)' % tuple(np.percentile(v, [50, 16, 84])); rows = []
for nm, asi, P in (('published pulse orbit', (267.5, 1.4), 200.29), ('our pulse orbit', (262.2, 4.6), 200.9)):
    for lab, plx in (('parallax as listed', 3.2398), ('corrected', 3.2978)):
        si = np.sin(np.radians(G(b[5], e[5]))); a1 = G(*asi)/C/si; m1 = G(1.59, .10); m2 = companion(a1, P, m1); D = G(plx, .0066); r = G(b[4], e[4])/D/a1; share = m2/(m1 + m2)*(1 - r); M = 9.227 - .04 + 5*np.log10(D/100); MG = M - 2.5*np.log10(np.clip(share, 1e-3, 1)); mm = np.median(m2)
        print('%s, %s: a1 %s au, companion %s suns, light orbit / star orbit %s, companion gives %s of the light, abs. G %s; one ordinary star of that mass %.2f, two equal ones %.2f' % (nm, lab, Q(a1), Q(m2), Q(r), Q(share), Q(MG), abs_g(mm), abs_g(mm/2) - .753)); rows.append((mm, np.median(MG)))
print('a star of 1.2 suns with a dark 0.8: abs. G %.2f' % abs_g(1.2))
if __name__ == '__main__':
    w = csv.writer(open(here + '/mass_and_brightness.csv', 'w', newline='\n'), lineterminator='\n'); w.writerow(['mass_suns', 'measured', 'one_star', 'two_equal_stars'])
    for m in np.arange(1.2, 2.16, .05): w.writerow(['%.2f' % m, '', '%.2f' % abs_g(m), '%.2f' % (abs_g(m/2) - .753)])
    w.writerow(['%.2f' % rows[0][0], '%.2f' % rows[0][1], '', ''])
