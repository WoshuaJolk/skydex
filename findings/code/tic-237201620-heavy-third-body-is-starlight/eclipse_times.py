"""Clock of a short-period eclipsing pair from TESS full-frame light curves (QLP, MAST), one time per half sector,
then one wide orbit fitted to the times (light-travel delay), with or without a parabola.
usage: python -I qlp_times.py <dir of _llc.fits> <pair period d> <out.csv> <published P2,asini R_sun,e,omega,tau JD>"""
import sys, glob, csv
import numpy as np
from astropy.io import fits
from scipy.optimize import least_squares
d, P, out, pub = sys.argv[1], float(sys.argv[2]), sys.argv[3], [float(x) for x in sys.argv[4].split(',')]
seg = []
for f in sorted(glob.glob(d + '/*.fits')):
    with fits.open(f) as h:
        s = h[0].header['SECTOR']; D = h[1].data; t = D['TIME'].astype(float) + 2457000; y = D['SAP_FLUX'].astype(float); q = D['QUALITY']; ex = {True: 1800., False: 600.}[s < 27] if s < 56 else 200.
    k = np.isfinite(t) & np.isfinite(y) & (q == 0); t, y = t[k], y[k]
    if len(t) < 100: continue
    gap = np.argmax(np.diff(t)); parts = [(t[:gap + 1], y[:gap + 1]), (t[gap + 1:], y[gap + 1:])]
    for a, b in parts:
        if np.ptp(a) > 5 if len(a) else False: seg.append((s, ex, a, b))
N = 8                                                  # harmonics
def design(ph, ex):
    n = np.arange(1, N + 1); sm = np.sinc(n * ex / 86400 / P)  # light smeared over the exposure
    return np.c_[np.cos(2 * np.pi * np.outer(ph, n)) * sm, np.sin(2 * np.pi * np.outer(ph, n)) * sm]
def flat(t, y, model):
    r = y / model; x = (t - t.mean()) / np.ptp(t)
    return y / np.polyval(np.polyfit(x, r, 5), x)
T0 = 2459000.; dt = np.zeros(len(seg)); co = np.zeros(2 * N)
for it in range(14):
    A, B = [], []
    F = []
    for (s, ex, t, y), o in zip(seg, dt):
        X = design((t - T0 - o) / P, ex); z = flat(t, y, 1 + X @ co); F.append(z); 
        u = z - 1 - X @ co; g = np.abs(u) < 5 * 1.4826 * np.median(np.abs(u)) + (1e9 if it == 0 else 0); w = 1 / np.std(u[g]) if it else 1
        A.append(X[g] * w); B.append((z[g] - 1) * w)
    co = np.linalg.lstsq(np.vstack(A), np.concatenate(B), rcond=None)[0]
    er = np.zeros(len(seg)); new = dt.copy()
    for j, (s, ex, t, y) in enumerate(seg):
        z = F[j]
        def c2(o): 
            X = design((t - T0 - o) / P, ex); m = X @ co; K = np.c_[np.ones_like(t), m]; k = np.linalg.lstsq(K, z, rcond=None)[0]; u = z - K @ k
            g = np.abs(u) < 5 * 1.4826 * np.median(np.abs(u)); return np.sum(u[g]**2) / g.sum()
        span = (.12 if it == 0 else .02) * P; g = dt[j] + np.linspace(-span, span, 41); v = np.array([c2(o) for o in g]); i = np.clip(np.argmin(v), 2, 38)
        p = np.polyfit(g[i-2:i+3], v[i-2:i+3], 2); new[j] = -p[1] / 2 / p[0]; er[j] = np.sqrt(v.min() / p[0] / len(t))
    dt = new
tm = np.array([t.mean() for _, _, t, _ in seg]); er = er * 86400; y = dt * 86400
ph = np.linspace(0, 1, 400); lc = design(ph, 0) @ co; ph0 = ph[np.argmin(lc)] * P
with open(out, 'w', newline='') as fo:
    w = csv.writer(fo); w.writerow('sector cycle bjd_tdb err_s exposure_s'.split())
    for (s, ex, t, _), o, e in zip(seg, dt, er):
        c = round((t.mean() - T0 - o - ph0) / P); w.writerow([s, c, '%.6f' % (T0 + ph0 + o + c * P), '%.1f' % e, '%.0f' % ex])
print(len(seg), 'half sectors, typical error %.1f s; light curve depth %.3f' % (np.median(er), np.ptp(lc)))
def orb(t, P2, e, w, tp):
    M = 2 * np.pi * (t - tp) / P2; E = M + e * np.sin(M)
    for _ in range(40): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return np.sin(w) * (np.cos(E) - e) + np.cos(w) * np.sqrt(1 - e * e) * np.sin(E)
x = (tm - tm.mean()) / 1000
def run(deg, sel, st, jit):
    s = np.hypot(er, jit)[sel]
    def parts(p):
        sh = orb(tm[sel], p[0], p[1], p[2], p[3]); A = np.c_[sh, np.vander(x[sel], deg + 1)] / s[:, None]; k = np.linalg.lstsq(A, y[sel] / s, rcond=None)[0]; return k, y[sel] / s - A @ k
    r = least_squares(lambda p: parts(p)[1], st, x_scale=[50, .1, .3, 50], bounds=([600, 0, -20, 2450000], [5000, .9, 20, 2470000])); return r, parts(r.x)[0], s
print('published orbit: P %.0f a sin i %.0f R_sun = %.0f s, e %.3f, omega(third) %.1f, passage JD %.0f' % (pub[0], pub[1], pub[1] * 2.32061, *pub[2:]))
al = np.ones(len(tm), bool)
for deg in (1, 2):
    for nm, sel in (('all', al), ('odd', np.arange(len(tm)) % 2 == 0), ('even', np.arange(len(tm)) % 2 == 1)):
        best = min((run(deg, sel, [P2, .25, w, 2459444], 3.) for P2 in (1500, 1729, 2100) for w in (0, 2, 4)), key=lambda q: q[0].cost); r, k, s = best
        c = 2 * r.cost; nd = sel.sum() - deg - 6; jit = 3. * np.sqrt(max(c / nd, 1)); r, k, s = run(deg, sel, r.x, jit); cv = np.linalg.inv(r.jac.T @ r.jac)
        a = k[0]; w = np.degrees(r.x[2]) + (180 if a < 0 else 0)
        base = np.linalg.lstsq(np.vander(x[sel], deg + 1) / s[:, None], y[sel] / s, rcond=None)[1][0]
        print('trend deg %d %s: P2 %.0f+-%.0f d, a sin i/c %.0f s, e %.3f+-%.3f, omega(pair, away) %.1f, passage JD %.0f+-%.0f; rms %.0f s; chi2 %.0f -> %.0f' % (deg, nm, r.x[0], cv[0, 0]**.5, abs(a), r.x[1], cv[1, 1]**.5, w % 360, r.x[3], cv[3, 3]**.5, np.sqrt(np.mean((r.fun * s)**2)), base, 2 * r.cost))
