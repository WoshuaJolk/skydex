"""HD 131356 (EN TrA): tilt of the orbit from Gaia visits with the published speed orbit held within its errors, and the companion's mass."""
import csv, math, os
import numpy as np
from orbit_tools import visits, straight, free_errors, with_speeds, span, companion
here = os.path.dirname(os.path.abspath(__file__)); S = (1488.0, 8.7, .32, .04, 162.7, 6.9); A, dA = 2.11, .09     # Oomen et al. 2018
V = visits(here + '/gaia_visits.csv'); n = np.arange(len(V[0])); T = np.arange(110, 160.1, 1.); b, e = free_errors(V, 1488., .3, 40); out = {}
print('Gaia alone: %d visits, chi2 %.0f without orbit, %.1f with; P %.0f+-%.0f d, e %.2f+-%.2f, size %.3f+-%.3f mas, tilt %.1f+-%.1f, periastron JD %.0f+-%.0f (speeds, carried forward: 2458326+-61)' % (len(n), straight(V), b[0], b[1], e[1], b[2], e[2], b[4], e[4], b[5], e[5], b[3] + 2457936 - (b[1] if b[3] > 800 else 0), e[3]))
for nm, m, k in (('all', n > -1, 1), ('errors doubled', n > -1, 2), ('odd', n % 2 == 0, 1), ('even', n % 2 == 1, 1), ('first 60%', n < .6*len(n), 1), ('last 60%', n >= .4*len(n), 1)):
    c, p = with_speeds(V[:, m], S, T, k); out[nm] = c; print('with speeds, %-15s: tilt %.0f (%.0f to %.0f; 3 sigma %.0f to %.0f), chi2 %.1f, P %.0f, e %.2f, size %.3f mas' % (nm, T[c.argmin()], *span(T, c, 1), *span(T, c, 9), c.min(), p['P'], p['e'], p['size']))
    if nm == 'all': best = p; i0 = T[c.argmin()]; i1, i2 = span(T, c, 9)
g = np.random.default_rng(2); r = []
for _ in range(12):
    W = V.copy(); W[3] = best['model'] + g.normal(0, V[4]); tt = np.arange(123, 148, 2.); c, _ = with_speeds(W, S, tt); q = np.polyfit(tt[max(0, c.argmin()-1):c.argmin()+2], c[max(0, c.argmin()-1):c.argmin()+2], 2); r.append(-q[1]/2/q[0])
print('12 made-up data sets with a tilt of %.0f give %.1f, scatter %.1f' % (i0, np.mean(r), np.std(r)))
for lab, plx in (('listed', .3368), ('corrected', .3957)): print('size of the orbit: speeds %.2f+-%.2f au, positions with the %s parallax %.2f' % (A/math.sin(math.radians(i0)), dA/math.sin(math.radians(i0)), lab, best['size']/plx))
P = S[0]
for m in (.5, .6, .7, .8): print('star %.1f suns: companion %.2f (%.2f to %.2f over the 3 sigma tilts, %.2f to %.2f for the error of the speeds)' % (m, *(companion(a/math.sin(math.radians(i)), P, m) for a, i in ((A, i0), (A, max(i1, 180 - i2) if i1 < 90 else i1), (A, i2), (A - dA, i0), (A + dA, i0)))))
w = csv.writer(open(here + '/tilt_scan.csv', 'w', newline='\n'), lineterminator='\n'); w.writerow(['tilt_deg', 'all_visits', 'errors_doubled'])
for q in zip(T, out['all'] - out['all'].min(), out['errors doubled'] - out['errors doubled'].min()): w.writerow(['%.0f' % q[0], '%.2f' % q[1], '%.2f' % q[2]])
