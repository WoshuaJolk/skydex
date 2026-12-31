"""ASAS J084951-4627.2: tilt from Gaia visits with the published speed orbit held within its errors, companion mass, parallax test."""
import csv, math, os
import numpy as np
from orbit_tools import visits, straight, free_errors, with_speeds, span, companion
here = os.path.dirname(os.path.abspath(__file__)); S = (1578.27, 3.41, .4317, .0054, 145.44, 1.37); A, dA = 1.931, .022      # VELOCE, arXiv:2405.19840
V = visits(here + '/gaia_visits.csv'); n = np.arange(len(V[0])); T = np.arange(84, 119.1, 1.); b, e = free_errors(V, 1500., .4, 40); out = {}
print('Gaia alone: %d visits, chi2 %.1f without orbit, %.1f with; P %.0f+-%.0f d, e %.2f+-%.2f, size %.3f+-%.3f mas, tilt %.1f+-%.1f' % (len(n), straight(V), b[0], b[1], e[1], b[2], e[2], b[4], e[4], b[5], e[5]))
for nm, m, k in (('all', n > -1, 1), ('errors doubled', n > -1, 2), ('odd', n % 2 == 0, 1), ('even', n % 2 == 1, 1), ('first 60%', n < .6*len(n), 1), ('last 60%', n >= .4*len(n), 1)):
    c, p = with_speeds(V[:, m], S, T, k); out[nm] = c; Tp = p['Tp'] + 2457936; Tp -= S[0]*round((Tp - 2457854.64)/S[0]); print('with speeds, %-15s: tilt %.0f (%.0f to %.0f; 3 sigma %.0f to %.0f), chi2 %.1f, size %.3f mas, periastron JD %.0f (speeds 2457855+-7)' % (nm, T[c.argmin()], *span(T, c, 1), *span(T, c, 9), c.min(), p['size'], Tp))
    if nm == 'all': best = p; i0 = T[c.argmin()]; i1, i2 = span(T, c, 9)
g = np.random.default_rng(2); r = []
for _ in range(12):
    W = V.copy(); W[3] = best['model'] + g.normal(0, V[4]); tt = np.arange(89, 114, 2.); c, _ = with_speeds(W, S, tt); k = min(max(c.argmin(), 1), len(tt) - 2); q = np.polyfit(tt[k-1:k+2], c[k-1:k+2], 2); r.append(-q[1]/2/q[0])
print('12 made-up data sets with a tilt of %.0f give %.1f, scatter %.1f' % (i0, np.mean(r), np.std(r)))
for lab, plx in (('listed', .1650), ('corrected', .2256)): print('size of the orbit: speeds %.3f+-%.3f au, positions with the %s parallax %.2f' % (A/math.sin(math.radians(i0)), dA/math.sin(math.radians(i0)), lab, best['size']/plx))
print('smallest parallax for which the light moves no more than the Cepheid: %.3f mas' % (best['size']*math.sin(math.radians(i0))/A))
for m in (4., 4.9, 5.9): print('Cepheid %.1f suns: companion %.2f (up to %.2f over the 3 sigma tilts; edge-on %.2f)' % (m, companion(A/math.sin(math.radians(i0)), S[0], m), max(companion(A/math.sin(math.radians(i)), S[0], m) for i in (i1, i2)), companion(A, S[0], m)))
w = csv.writer(open(here + '/tilt_scan.csv', 'w', newline='\n'), lineterminator='\n'); w.writerow(['tilt_deg', 'all_visits', 'errors_doubled'])
for q in zip(T, out['all'] - out['all'].min(), out['errors doubled'] - out['errors doubled'].min()): w.writerow(['%.0f' % q[0], '%.2f' % q[1], '%.2f' % q[2]])
