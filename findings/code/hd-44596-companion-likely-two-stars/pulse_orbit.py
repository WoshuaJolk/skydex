"""Orbit of a pulsating star fitted straight to its TESS light curve.
All modes (frequency, amplitude, phase) and the orbit (P, e, w, Tp, a sin i in light seconds) are solved together (Gauss-Newton).
usage: python -I pulse_orbit.py <dir of _lc.fits> <n modes> <P> <e> <w deg> <Tp JD> <a s> [fmin] [fmax]
w is the star's own argument of periastron; delay > 0 = star further away.  Errors are scaled by the red noise around the modes
and checked by fitting halves of the data."""
import sys, glob
import numpy as np
from astropy.io import fits
d, NM = sys.argv[1], int(sys.argv[2]); p0 = np.array([float(v) for v in sys.argv[3:8]])
F1, F2 = (float(v) for v in (sys.argv[8:10] if len(sys.argv) > 9 else (4, 60)))
T, Y = [], []
for f in sorted(glob.glob(d + '/*_lc.fits')):
    with fits.open(f) as h:
        t = h[1].data['TIME'].astype(float); y = h[1].data['PDCSAP_FLUX'].astype(float); q = h[1].data['QUALITY']
    m = np.isfinite(t) & np.isfinite(y) & (q == 0); t, y = t[m], y[m]
    k = 361; pad = np.r_[y[k//2:0:-1], y, y[-2:-k//2-1:-1]]; c = np.cumsum(np.r_[0, pad]); y = y / ((c[k:] - c[:-k]) / k)[:len(y)] - 1
    g = np.abs(y) < 5 * 1.4826 * np.median(np.abs(y)); t, y = t[g], y[g]
    n = len(t)//2*2; T.append(t[:n].reshape(-1, 2).mean(1)); Y.append(y[:n].reshape(-1, 2).mean(1))     # 4-minute bins
t = np.concatenate(T); y = np.concatenate(Y); x0 = 2457000 + t.mean(); x = t - t.mean(); N = len(x)
p = p0.copy(); p[2] = np.radians(p[2]); p[3] -= x0
def orb(p, tt):
    P, e, w, Tp, a = p; M = 2*np.pi*(((tt - Tp)/P + .5) % 1 - .5); E = M + e*np.sin(M)
    for _ in range(12): E -= (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    return a*((np.cos(E) - e)*np.sin(w) + np.sqrt(1 - e*e)*np.sin(E)*np.cos(w))/86400
H = np.array([.02, .002, .01, .05, 1.])
def peak(r, xx):
    dt = 4/1440; i = np.round((xx - xx[0])/dt).astype(int); n = 2**int(np.ceil(np.log2(i.max()*4))); z = np.bincount(i, r, n); A = np.abs(np.fft.rfft(z)); fr = np.fft.rfftfreq(n, dt)
    ok = (fr > F1) & (fr < F2)
    for m in M: ok &= np.abs(fr - m[0]) > .004
    j = np.argmax(A*ok); return fr[j], fr, A*2/len(r)
def model(p, M, tt):
    xx = tt - orb(p, tt); s = np.zeros(len(tt))
    for f, a, b in M: s += a*np.cos(2*np.pi*f*xx) + b*np.sin(2*np.pi*f*xx)
    return s
def step(p, M, use, free):
    """one Gauss-Newton step; returns new p, M, covariance (unit weight), residual"""
    n = 3*len(M) + 5; AA = np.zeros((n, n)); Ay = np.zeros(n); rr = 0.
    idx = np.flatnonzero(use)
    for q in np.array_split(idx, max(1, len(idx)//12000)):
        tt = x[q]; xx = tt - orb(p, tt); J = np.empty((len(q), n)); s = 0; ds = 0
        for j, (f, a, b) in enumerate(M):
            c, u = np.cos(2*np.pi*f*xx), np.sin(2*np.pi*f*xx); J[:, 3*j] = c; J[:, 3*j+1] = u; g = b*c - a*u; J[:, 3*j+2] = 2*np.pi*xx*g; s = s + a*c + b*u; ds = ds + 2*np.pi*f*g
        for k in range(5):
            h = np.zeros(5); h[k] = H[k]; J[:, 3*len(M)+k] = -ds*(orb(p+h, tt) - orb(p-h, tt))/(2*H[k]) if free else 0
        r = y[q] - s; AA += J.T @ J; Ay += J.T @ r; rr += r @ r
    if not free: AA[-5:, -5:] += np.eye(5)
    sc = 1/np.sqrt(np.diag(AA)); C = np.linalg.inv(AA*sc[:, None]*sc)*sc[:, None]*sc; k = C @ Ay
    M = [(f + min(max(k[3*j+2], -2e-4), 2e-4), a + k[3*j], b + k[3*j+1]) for j, (f, a, b) in enumerate(M)]; dp = np.clip(k[-5:], [-1, -.05, -.2, -5, -40], [1, .05, .2, 5, 40]); pn = p + dp; pn[1] = min(max(pn[1], .001), .95)
    return pn, M, C[-5:, -5:], rr/len(idx)
al = np.ones(N, bool); M = []; res = y.copy()
while len(M) < NM:
    for _ in range(5):
        xx = x - orb(p, x); f, *_ = peak(res, xx); c, s = np.cos(2*np.pi*f*xx), np.sin(2*np.pi*f*xx); a, b = 2*np.mean(res*c), 2*np.mean(res*s); M.append((f, a, b)); res = res - a*c - b*s
    p, M, C, v = step(p, M, al, len(M) >= 10); res = y - model(p, M, x)
for _ in range(8): p, M, C, v = step(p, M, al, True)
res = y - model(p, M, x); _, fr, A = peak(res, x - orb(p, x)); a_ = np.array([np.hypot(a, b) for f, a, b in M]); f_ = np.array([m[0] for m in M]); b = (fr > f_.min()) & (fr < f_.max())
red = np.sqrt(np.mean(A[b]**2)/(4*np.var(res)/N)); er = np.sqrt(np.diag(C)*v)*max(red, 1)
def show(n, p, er=None):
    P, e, w, Tp, a = p; e_ = er if er is not None else [np.nan]*5
    print('%s: P %.3f+-%.3f  e %.4f+-%.4f  w %.1f+-%.1f  Tp %.2f+-%.2f  a sin i %.1f+-%.1f s = %.4f au  f(m) %.4f' % (n, P, e_[0], e, e_[1], np.degrees(w) % 360, np.degrees(e_[2]), x0+Tp, e_[3], a, e_[4], a/499.00478, (a/499.00478)**3/(P/365.25)**2), flush=True)
print('points %d, %d modes %.1f-%.1f per day, strongest %.0f ppm, weakest %.0f; residual rms %.0f ppm; red-noise factor %.2f' % (N, len(M), f_.min(), f_.max(), a_.max()*1e6, a_.min()*1e6, 1e6*np.sqrt(v), red)); show('all data', p, er)
if len(sys.argv) > 10:       # how late the pulses arrive, one value per stretch of at most 5 days: fitted delay plus what the residuals still ask for
    import csv
    xx = x - orb(p, x); ds = np.zeros(N)
    for f, a, b in M: ds += 2*np.pi*f*(b*np.cos(2*np.pi*f*xx) - a*np.sin(2*np.pi*f*xx))
    cut = np.flatnonzero(np.diff(x) > .5) + 1; w = csv.writer(open(sys.argv[10], 'w', newline='')); w.writerow(['bjd_tdb', 'delay_s', 'error_s'])
    for q in np.split(np.arange(N), cut):
        for g in np.array_split(q, max(1, round(np.ptp(x[q])/5))):
            if len(g) < 500: continue
            D = ds[g]*(-1); k = (D @ res[g])/(D @ D); w.writerow(['%.4f' % (x0 + x[g].mean()), '%.2f' % ((orb(p, x[g]).mean() + k)*86400), '%.2f' % (86400*np.std(res[g])*max(red, 1)/np.sqrt(D @ D))])
mid = np.median(x)
for nm, use in (('first half', x < mid), ('second half', x >= mid)):
    q, L = p.copy(), list(M)
    for _ in range(8): q, L, C2, v2 = step(q, L, use, True)
    show(nm, q, np.sqrt(np.diag(C2)*v2)*max(red, 1))
