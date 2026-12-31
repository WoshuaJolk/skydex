"""TIC 237202126 and TIC 441768471: do the lines in Gaia's spectra move with the third star or with the eclipsing pair?  Then masses for each share of light."""
import csv, math, os
import numpy as np
from orbit_tools import visits, straight, free, free_errors, abs_g, Lines
here = os.path.dirname(os.path.abspath(__file__)); R = 215.032; g = np.random.default_rng(5)
# wide orbit of the THIRD star from the eclipse times (arXiv:2604.04004): P, e, omega, periastron JD; pair's a sin i (suns' radii), err; eclipse period;
# parallax, error, bias; G; dust (mag); speeds (km/s) expected for third star and pair
S = {'TIC 237202126': ((534.6, .049, 198., 2458943.5), (173.1, .6), .305522858, (.7949, .0078, -.0589), 13.472, .5, (19., 16.3)),
     'TIC 441768471': ((915.4, .266, 267.5, 2458806.5), (212.5, 4.), 27.295894, (.6359, .0082, -.0594), 13.642, .09, (21.9, 12.2))}
K = np.arange(-40, 41, 4.); curves = []
for nm, ((P, e, w, Tp), (asi, dasi), P1, (plx, dplx, bias), Gm, AG, (KC, KP)) in S.items():
    f = here + '/' + nm.lower().replace(' ', '_'); L = Lines(f + '_spectra.csv'); o = L.wave(P, e, w, Tp); n = L.n; s = L.swings(o, K); curves.append(s); print('%s: %d spectra' % (nm, len(n)))
    print('  gain in chi2 by swing (km/s; above 0 third star, below 0 pair): ' + ' '.join('%+.0f:%.0f' % q for q in zip(K, s)))
    sh = np.array([max(L.score(k*o[p]) for k in K[::2]) for p in (g.permutation(len(n)) for _ in range(200))]) - L.score(0*o)
    side = lambda q, m=None: L.score(KC*q, m) - L.score(-KP*q, m); z = np.array([side(o[g.permutation(len(n))]) for _ in range(500)])
    print('  best %+.0f km/s, gain %.0f; 200 shuffled sets of dates reach at most %.0f' % (K[s.argmax()], s.max(), sh.max()))
    print('  third star (%+.1f) better than pair (%+.1f) by %.0f; shuffled dates reach that in %.1f%%; odd spectra %.0f, even %.0f, first half %.0f, second half %.0f' % (KC, -KP, side(o), 100*np.mean(z >= side(o)), *(side(o, m) for m in (n % 2 == 0, n % 2 == 1, n < len(n)/2, n >= len(n)/2))))
    b = K[s.argmax()]*o; top = L.score(b); print('  extra swing with the eclipse period, best phase: ' + ' '.join('%d km/s:%.0f' % (k, max(L.score(b + k*np.sin(2*np.pi*L.t/P1 + a)) for a in np.arange(0, 6.28, .5)) - top) for k in (30, 60, 120)))
    V = visits(f + '_visits.csv'); b, er = free_errors(V, P, max(e, .05), 40); k = np.arange(len(V[0]))
    print('  Gaia visits %d: chi2 %.0f without orbit, %.1f with; P %.1f+-%.1f, e %.2f+-%.2f, size %.3f+-%.3f mas, tilt %.1f+-%.1f' % (len(k), straight(V), b[0], b[1], er[1], b[2], er[2], b[4], er[4], b[5], er[5]))
    print('    odd / even visits: size %.3f / %.3f, tilt %.1f / %.1f' % tuple(q[j] for j in (4, 5) for q in (free(V[:, k % 2 == 0], P, .1), free(V[:, k % 2 == 1], P, .1))))
    N = 20000; si = np.sin(np.radians(g.normal(b[5], er[5], N))); ab = g.normal(asi, dasi, N)/R/si; Q = lambda v: '%.2f (%.2f to %.2f)' % tuple(np.percentile(v, [50, 16, 84]))
    for lab, d0 in (('listed', plx), ('corrected', plx - bias)):
        d = g.normal(d0, dplx, N); ph = g.normal(b[4], er[4], N)/d; seen = Gm + 5*math.log10(d0/100)
        for x in (0, .1, .2, .3, .4, .5):
            ac = (ph + x*ab)/(1 - x); M = (ab + ac)**3/(P/365.25)**2; mc = M*ab/(ab + ac); mp = M - mc; a, h = np.median(mc), np.median(mp)/2; tot = -2.5*math.log10(10**(-.4*abs_g(a)) + 2*10**(-.4*abs_g(h)))
            print('    parallax %s, pair gives %.0f%% of the light: third star %s, pair %s suns, third star swings %.1f km/s; ordinary stars of these masses: abs. G %.2f, pair share %.0f%%; seen %.2f, %.2f without dust' % (lab, 100*x, Q(mc), Q(mp), np.median(2*np.pi*ac*si*149597870.7/P/86400), tot, 100*2*10**(-.4*abs_g(h))/10**(-.4*tot), seen, seen - AG))
w = csv.writer(open(here + '/line_motion.csv', 'w', newline='\n'), lineterminator='\n'); w.writerow(['swing_km_s', 'tic_237202126', 'tic_441768471'])
for r in zip(K, *curves): w.writerow(['%.0f' % r[0], '%.1f' % r[1], '%.1f' % r[2]])
