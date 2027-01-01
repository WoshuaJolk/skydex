"""Exploratory, made after the test: period left free, all velocities and positions fitted together.
usage: free_period.py [number of bootstrap resamples]
Prints the best fit, the 1-sigma interval from the chi2 curve (errors scaled to reduced chi2 = 1) and a bootstrap interval."""
import sys
from orbit import *

old, new, G = load('velocities_old.csv'), load('velocities_dr4.csv'), load('transits.csv')
t = np.r_[old[:, 0], new[:, 0]]; y = np.r_[old[:, 1], new[:, 1]]
err = np.r_[old[:, 2], np.hypot(new[:, 2], 0.212)]
isnew = np.r_[np.zeros(len(old)), np.ones(len(new))]
LO = np.array([900, -np.inf, 0, -np.inf, 0, -np.inf, -np.inf, -20, 0.01])
HI = np.array([9000, np.inf, 0.985, np.inf, 40, np.inf, np.inf, 20, np.pi-0.01])
SC = np.array([50, 5, 0.01, 0.05, 0.2, 0.2, 0.2, 0.1, 0.1])
# P, periastron time, e, omega, K, system velocity, DR4 offset, node, inclination
START = np.array([5600, 2450904.6, 0.929, np.radians(50), 8.0, -20.2, -0.3, np.radians(231), np.radians(102)])

def fit(x0, wrv=None, wg=None, P=None):
    wrv = np.ones(len(t)) if wrv is None else wrv; wg = np.ones(len(G)) if wg is None else wg
    def res(q):
        p = q if P is None else np.r_[P, q]
        v = (y - rvmodel(t, p[0], p[1], p[2], p[3], p[4], p[5]) - p[6]*isnew)/err
        a = Fit(G*1, p[:5])
        D = a.design(np.array(p[7]), np.array(p[8])); z = G[:, 6]/G[:, 4]; s = np.sqrt(wg)
        x = np.linalg.lstsq(D*s[:, None], z*s, rcond=None)[0]
        return np.r_[v*np.sqrt(wrv), (z - D@x)*s]
    k = 0 if P is None else 1
    return least_squares(res, x0[k:], bounds=(LO[k:], HI[k:]), x_scale=SC[k:], max_nfev=300)

if __name__ == '__main__':
    best = fit(START); chi = 2*best.cost; p = best.x
    dof = len(t) + len(G) - 14
    print('best P %.0f d, e %.4f, K %.2f km/s, omega %.1f, T %.1f, incl %.1f, node %.1f, chi2 %.1f for %d points (%d degrees of freedom)'
          % (p[0], p[2], p[4], np.degrees(p[3]) % 360, p[1], np.degrees(p[8]), np.degrees(p[7]) % 360, chi, len(t)+len(G), dof))
    Fa = Fit(G, p[:5]); x = Fa.solve(p[7], p[8], G[:, 6])[1]
    print('parallax %.3f mas, a1 sin i %.4f AU' % (x[4], Fa.a))
    lim = chi + max(1.0, chi/dof)
    for sign in (-1, 1):
        q, P0, c0 = p, p[0], chi
        while True:
            P1 = P0 + sign*10; s = fit(np.r_[P1, q[1:]], P=P1); c1 = 2*s.cost
            if c1 >= lim: break
            q, P0, c0 = np.r_[P1, s.x], P1, c1
        print('curve 1 sigma %s edge: %.0f d' % ('low' if sign < 0 else 'high', P0 + sign*10*(lim-c0)/(c1-c0)), flush=True)
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    rng = np.random.default_rng(1); out = []
    for _ in range(n):
        wrv = np.r_[rng.multinomial(len(old), np.ones(len(old))/len(old)), rng.multinomial(len(new), np.ones(len(new))/len(new))].astype(float)
        wg = rng.multinomial(len(G), np.ones(len(G))/len(G)).astype(float)
        out.append(fit(p, wrv, wg).x)
    if n:
        a = np.array(out)
        for k, name, f in ((0, 'P', 1), (2, 'e', 1), (4, 'K', 1), (8, 'incl', 180/np.pi)):
            lo, md, hi = np.percentile(a[:, k]*f, [16, 50, 84])
            print('bootstrap %d: %s 16/50/84 %%: %.4g %.4g %.4g' % (n, name, lo, md, hi))
        print('bootstrap P range %.0f to %.0f' % (a[:, 0].min(), a[:, 0].max()))
