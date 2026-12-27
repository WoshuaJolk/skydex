"""Uses a pulsating star as a clock: finds a repeating delay of its pulsation in an OGLE light curve.
usage: python timing.py STAR            star of stars.csv or stars_long.csv; light curves are read from lightcurves/ or fetched from OGLE
       python timing.py STAR RA DEC PULSATION_PERIOD      any other OGLE bulge delta Scuti star (degrees, days)
Every brightness point is a (poor) measurement of the delay: if the wave is m(phase), a delay tau changes the brightness by -dm/dt * tau.
So brightness = level of each season + wave + other pulsations + steady and quadratic drift of the clock + delay (a cos + b sin), all linear."""
import sys, os, csv, urllib.request, numpy as np
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
from astropy.timeseries import LombScargle
HERE = os.path.dirname(os.path.abspath(__file__)); AU = 499.004784; T0 = 2457000.0; YEAR = 365.25
URL = 'https://www.astrouw.edu.pl/ogle/ogle4/OCVS/blg/dsct/'
rob = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))
def solve(A, y):
    """least squares; columns brought to one scale first"""
    z = np.sqrt((A * A).sum(0)) + 1e-30; B = A / z; G = B.T @ B; G[np.diag_indices_from(G)] += 1e-9; return np.linalg.solve(G, B.T @ y) / z

def load(star, ra, dec, part='phot_ogle4', band='I', folder=None):
    """time (BJD, TDB, minus 2457000), magnitude, error"""
    p = os.path.join(folder or os.path.join(HERE, 'lightcurves'), part, band, star + '.dat')
    if not os.path.exists(p):
        if folder: return None
        os.makedirs(os.path.dirname(p), exist_ok=True); r = urllib.request.Request(URL + f'{part}/{band}/{star}.dat', headers={'User-Agent': 'generic-astro-client/1.0'})
        try: open(p, 'wb').write(urllib.request.urlopen(r, timeout=60).read())
        except Exception as x: print('no', part, band, x); os.path.exists(p) and os.remove(p); return None
    d = np.loadtxt(p, ndmin=2); d = d[(d[:, 1] > 5) & (d[:, 1] < 30) & (d[:, 2] > 0) & (d[:, 2] < 1)]; d = d[np.argsort(d[:, 0])]; t = d[:, 0] + (0 if d[0, 0] > 2e6 else 2450000)
    T = Time(t, format='jd', scale='utc'); a, b = np.radians([ra, dec]); n = np.array([np.cos(b)*np.cos(a), np.cos(b)*np.sin(a), np.sin(b)])
    sun = n @ get_body_barycentric('sun', T).xyz.to_value('AU')                    # OGLE times are centred on the Sun (UTC); move them to the barycentre
    return T.tdb.jd - T0 + sun * AU / 86400, d[:, 1], np.hypot(d[:, 2], 0.003)

class Clock:
    def __init__(s, t, m, e, f, harmonics=8, others=None, drift=True, seasons=True, clip=4.5):
        k = np.abs(m - np.median(m)) < 8 * rob(m); s.t, s.m, s.e0 = t[k], m[k], e[k]; s.e = s.e0.copy(); s.f, s.fd = f, 0.0; s.nh = harmonics; s.others = []; s.clip = clip
        s.good = np.ones(len(s.t), bool); s.season = np.floor((s.t + 1814.0) / YEAR).astype(int) if seasons else np.zeros(len(s.t), int); s.mid = s.t.mean(); s.shift = np.zeros(len(s.t))
        for _ in range(6): s.fit(drift)
        amp = np.hypot(s.c[s.ns:s.ns+2*s.nh:2], s.c[s.ns+1:s.ns+2*s.nh:2]); ea = np.sqrt(2 / np.sum(s.good / s.e**2)); strong = np.where(amp > 4 * ea)[0]; s.nh = int(strong.max()) + 1 if len(strong) else 1
        for _ in range(3): s.fit(drift)
        if others is None: s.prewhiten()
        else: s.others = list(others)
        for _ in range(4): s.fit(drift)
    def design(s):
        t = s.t - s.shift / 86400; x = 2 * np.pi * ((s.f * t + 0.5 * s.fd * t**2) % 1); u, i = np.unique(s.season, return_inverse=True); C = [np.eye(len(u))[i]]; s.ns = len(u); s.x = x
        for h in range(1, s.nh + 1): C += [np.cos(h*x)[:, None], np.sin(h*x)[:, None]]
        for g in s.others: y = 2 * np.pi * ((g * s.t) % 1); C += [np.cos(y)[:, None], np.sin(y)[:, None]]
        return np.hstack(C)
    def wave(s, X):
        """slope: change of brightness for one second of delay"""
        a, b = s.c[s.ns:s.ns+2*s.nh:2], s.c[s.ns+1:s.ns+2*s.nh:2]; h = np.arange(1, s.nh + 1); w = 2 * np.pi * s.f / 86400
        s.slope = (h * w * (a * np.sin(np.outer(s.x, h)) - b * np.cos(np.outer(s.x, h)))).sum(1); s.shape = X[:, s.ns:s.ns+2*s.nh] @ s.c[s.ns:s.ns+2*s.nh]
    def fit(s, drift=True):
        X = s.design(); n = X.shape[1]
        w = s.good / s.e; s.c = solve(X * w[:, None], s.m * w); s.wave(X); u = (s.t - s.mid) / 1000
        D = np.column_stack([s.slope * u] + ([s.slope * u * u] if drift else [])); A = np.hstack([X, D]); c = solve(A * w[:, None], s.m * w); d = c[n:]
        r = s.m - A @ c; z = rob(r[s.good] / s.e0[s.good])
        if z > 1:                                                              # add scatter until the leftovers fit their errors
            lo, hi = 0.0, 5 * rob(r)
            for _ in range(30): q = (lo + hi) / 2; lo, hi = (q, hi) if rob(r / np.hypot(s.e0, q)) > 1 else (lo, q)
            s.e = np.hypot(s.e0, hi)
        else: s.e = s.e0 * max(z, 0.3)
        s.good = np.abs(r) < s.clip * s.e; s.r = r
        w1 = s.f / 86400 / 1000                                                # a delay d0*u + d1*u^2 seconds is a small change of frequency and of its drift
        d1 = d[1] if drift else 0.0; s.fd -= 2 * d1 * w1 / 1000; s.f -= d[0] * w1 - 2 * d1 * w1 * s.mid / 1000
    def prewhiten(s, most=8, least=35.0):
        """other pulsations, except close to the main one, its harmonics and their daily aliases, where an orbit leaves its own marks"""
        span = np.ptp(s.t); g = np.arange(1/(3*span), 80, 1/(3*span)); free = g > 0.01
        for h in range(1, 12):
            for d in range(-3, 4): free &= np.abs(g - abs(h * s.f + d * 1.0027379)) > 0.06
        for _ in range(most):
            k = s.good; p = LombScargle(s.t[k], s.r[k], s.e[k], fit_mean=False, center_data=False).power(g, method='fast', assume_regular_frequency=True, normalization='psd') * 2; p[~free] = 0; i = int(p.argmax())
            if p[i] < least: break
            q = g[i] + np.linspace(-0.6, 0.6, 49) / span; z = np.abs(np.exp(2j*np.pi*(np.outer(q, s.t[k]) % 1)) @ (s.r[k] / s.e[k]**2)); b = q[z.argmax()]; s.others.append(b); free &= np.abs(g - b) > 1.5 / span; s.fit()
    def ready(s, pick=None, extra=None, channel='delay'):
        """takes everything but the orbit out of the brightness and out of the slope"""
        k = s.good if pick is None else s.good & pick; X = s.design()[k]; X = X[:, np.abs(X).sum(0) > 1e-9]; w = 1 / s.e[k]; u = (s.t[k] - s.mid) / 1000; size = s.shape * 2 * np.pi * s.f / 86400
        q = (s.slope if channel == 'delay' else size)[k]; N = [X] + [(v[k] * p)[:, None] for v in (s.slope, size) for p in (u, u*u)] + ([] if extra is None else [extra[k]])
        Q = np.linalg.qr(np.hstack(N) * w[:, None])[0]; y = s.m[k] * w; return dict(t=s.t[k], q=q * w, Q=Q, y=y - Q @ (Q.T @ y), k=k)
    def strength(s, R, F):
        """drop in chi-square for a delay with each orbital frequency in F"""
        Z = np.empty(len(F))
        for i in range(0, len(F), 200):
            x = 2 * np.pi * np.outer(R['t'], F[i:i+200]); C, S = np.cos(x) * R['q'][:, None], np.sin(x) * R['q'][:, None]; gc, gs = R['Q'].T @ C, R['Q'].T @ S
            cc, ss, cs = (C*C).sum(0) - (gc*gc).sum(0), (S*S).sum(0) - (gs*gs).sum(0), (C*S).sum(0) - (gc*gs).sum(0); yc, ys = R['y'] @ C, R['y'] @ S; det = np.maximum(cc*ss - cs*cs, 1e-12 * cc.max()**2); Z[i:i+200] = (ss*yc**2 + cc*ys**2 - 2*cs*yc*ys) / det
        return Z
    def delay(s, R, F, q=None):
        """a cos + b sin in seconds at one orbital frequency, covariance, chi-square drop"""
        x = 2 * np.pi * F * R['t']; q = R['q'] if q is None else q; A = np.column_stack([q * np.cos(x), q * np.sin(x)]); A = A - R['Q'] @ (R['Q'].T @ A); C = np.linalg.inv(A.T @ A); b = A.T @ R['y']; v = C @ b; return v, C, float(b @ v)

GRID = np.arange(1/4400, 1/20, 1/18000)
def search(K, R=None):
    """best repeating delay between 20 and 2,000 days, and the strongest unrelated one"""
    R = R or K.ready(); Z = K.strength(R, GRID); ok = GRID > 1/2000; i = int(np.where(ok, Z, 0).argmax()); far = np.abs(GRID - GRID[i]) > 1/1500
    for y in (1/YEAR, -1/YEAR): far &= np.abs(np.abs(GRID + y) - GRID[i]) > 1/1500; far &= np.abs(GRID - abs(GRID[i] + y)) > 1/1500
    return refine(K, R, GRID[i]) + (Z, float(np.where(far, Z, 0).max()))
def refine(K, R, F):
    g = np.linspace(F - 1/9000, F + 1/9000, 81); z = K.strength(R, g); F = g[z.argmax()]; p = np.polyfit(g - F, z, 2, w=(np.abs(g - F) < 1/15000) + 1e-9); return F, (1 / np.sqrt(-p[0]) if p[0] < 0 else np.nan)
def settle(K, F, n=4):
    """puts the round orbit into the times themselves and fits frequency, drift and wave again; returns a, b, covariance"""
    v = np.zeros(2); x = 2 * np.pi * F * K.t
    for _ in range(n): d, C, _z = K.delay(K.ready(), F); v = v + d; K.shift = v[0] * np.cos(x) + v[1] * np.sin(x); K.fit(); K.fit()
    return v, C
def orbit_delay(t, P, A, h, k, M0):
    """delay in seconds on a stretched orbit; h = e cos w, k = e sin w, M0 = mean anomaly at BJD 2457000"""
    e = min(np.hypot(h, k), 0.97); w = np.arctan2(k, h); M = 2 * np.pi * t / P + M0; E = M + e * np.sin(M)
    for _ in range(20): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return A * ((np.cos(E) - e) * np.sin(w) + np.sqrt(1 - e*e) * np.sin(E) * np.cos(w))
def stretched(K, F, v):
    """stretched orbit fitted to the brightness itself: period, size (s), e cos w, e sin w, mean anomaly; and their covariance"""
    from scipy.optimize import least_squares
    f0, d0 = K.f, K.fd; best = None; w = K.good / K.e; b = np.arctan2(v[0], v[1]); A = np.hypot(*v)
    def left(p):
        K.f = f0 + p[5] * 1e-6; K.fd = d0 + p[6] * 1e-9; K.shift = orbit_delay(K.t, *p[:5]); X = K.design() * w[:, None]; return K.m * w - X @ solve(X, K.m * w)
    for h, k in ((0.1, 0.1), (-0.1, 0.1), (0.1, -0.1), (-0.1, -0.1)):
        r = least_squares(left, [1/F, A, h, k, b - np.arctan2(k, h), 0, 0], x_scale=[1/F/100, 20, 0.1, 0.1, 0.3, 1, 1], max_nfev=40); best = r if best is None or r.cost < best.cost else best
    left(best.x); C = np.linalg.inv(best.jac.T @ best.jac) * 2 * best.cost / K.good.sum(); return best.x[:5], C[:5, :5], 2 * best.cost
def compare(K4, R4, F, eF, K3, R3):
    """does another data set show the same delay? the orbital frequency may move inside its error. returns delay along and across the first one, error, chi-square"""
    best = None
    for d in np.linspace(-3, 3, 25):
        G = F + d * eF; v4, C4, _ = K4.delay(R4, G); v3, C3, _ = K3.delay(R3, G); D = v3 - v4; x = float(D @ np.linalg.inv(C3 + C4) @ D) + d*d
        if best is None or x < best[0]: best = (x, v3, C3, v4)
    x, v3, C3, v4 = best; n = v4 / np.hypot(*v4); return float(v3 @ n), float(v3[1]*n[0] - v3[0]*n[1]), float(np.sqrt(np.trace(C3) / 2)), x
def second(K, R, F, v):
    """delay of the other pulsations at the same orbit, each with its own drift; list of (frequency, along, across, error)"""
    out = []; n = v / np.hypot(*v); k = R['k']; u = (R['t'] - K.mid) / 1000; x = 2 * np.pi * F * R['t']; w = 1 / K.e[k]; X = K.design(); base = K.ns + 2 * K.nh; c = solve(X * (K.good / K.e)[:, None], K.m * K.good / K.e)
    for j, g in enumerate(K.others):
        if g < 4 or abs(g / 1.0027379 - round(g / 1.0027379)) < 0.004: continue
        y = 2 * np.pi * ((g * R['t']) % 1); q = 2*np.pi*g/86400 * (c[base+2*j] * np.sin(y) - c[base+2*j+1] * np.cos(y)) * w
        A = np.column_stack([R['q']*np.cos(x), R['q']*np.sin(x), q*u, q*u*u, q*np.cos(x), q*np.sin(x)]); A = A - R['Q'] @ (R['Q'].T @ A); C = np.linalg.pinv(A.T @ A); r = C @ (A.T @ R['y']); m = r[:2] / np.hypot(*r[:2]); d = r[4:]; out.append((g, float(d @ m), float(d[1]*m[0] - d[0]*m[1]), float(np.sqrt(np.trace(C[4:, 4:]) / 2))))
    return out
def find(star):
    for f in ('stars.csv', 'stars_long.csv'):
        for r in csv.DictReader(open(os.path.join(HERE, f))):
            if r['star'] in (star, 'OGLE-BLG-DSCT-' + star): return r['star'], float(r['ra']), float(r['dec']), float(r['pulsation_d'])
    sys.exit('not in the tables: give RA, DEC and pulsation period')
def report(star, ra, dec, P):
    d = load(star, ra, dec); K = Clock(*d, 1/P); R = K.ready(); F, eF, Z, nxt = search(K, R); v, C, z = K.delay(R, F); s = np.hypot(*v); es = np.sqrt(np.trace(C) / 2)
    print(f'{star}: {K.good.sum()} points of OGLE-IV, pulsation {1/K.f:.8f} d, {len(K.others)} other pulsations taken out'); print(f'  strongest repeating delay: every {1/F:.1f} +- {eF/F**2:.1f} d, {s:.0f} +- {es:.0f} s to each side; strength {z:.0f}, next best unrelated {nxt:.0f}')
    Rs = K.ready(channel='size'); print(f'  strength of a change of size at the same period: {K.delay(Rs, F)[2]:.0f}')
    for g, a, b, e in second(K, R, F, v): print(f'  other pulsation {g:.4f} per day (ratio {min(g, K.f)/max(g, K.f):.3f}): {a:.0f} +- {e:.0f} s in step, {b:.0f} across')
    d3 = load(star, ra, dec, 'phot_ogle3')
    if d3 is not None and len(d3[0]) >= 80: K3 = other(K, d3); a, b, e, x = compare(K, R, F, eF, K3, K3.ready()); print(f'  OGLE-III ({K3.good.sum()} points, 2001-2009): {a:.0f} +- {e:.0f} s in step, {b:.0f} across, chi-square {x:.1f} for 2')
    dv = load(star, ra, dec, 'phot_ogle4', 'V')
    if dv is not None and len(dv[0]) >= 40: KV = same_clock(K, dv); a, b, e, x = compare(K, R, F, eF, KV, KV.ready()); print(f'  V band ({KV.good.sum()} points): {a:.0f} +- {e:.0f} s in step, {b:.0f} across')
    v, C = settle(K, F); c0 = float(np.sum((K.r / K.e)[K.good]**2)); p, C, c1 = stretched(K, F, v); P, A, h, k, M0 = p; e = np.hypot(h, k); ee = np.sqrt((h*h*C[2, 2] + k*k*C[3, 3] + 2*h*k*C[2, 3])) / e; f = (A/AU)**3 / (P/YEAR)**2
    print(f'  stretched orbit: every {P:.1f} +- {np.sqrt(C[0, 0]):.1f} d, {A:.0f} +- {np.sqrt(C[1, 1]):.0f} s to each side, eccentricity {e:.2f} +- {ee:.2f}, mass function {f:.3f} +- {3*f*np.sqrt(C[1, 1])/A:.3f} Suns')
    for M in (1.0, 1.5, 2.0): m = np.linspace(0.01, 5, 50000); print(f'    pulsating star of {M} Suns: companion of at least {m[np.argmax(m**3/(M+m)**2 > f)]:.2f} Suns')
    return K, R, F
def other(K, d):
    """OGLE-III: own frequency, near the one expected from the drift"""
    t, m, e = d; k = np.abs(m - np.median(m)) < 6 * rob(m); t, m, e = t[k], m[k], e[k]; f = K.f + K.fd * np.median(t); g = np.arange(-0.003, 0.003, 1/(8*np.ptp(t))); w = 1 / (e**2 + (0.3*rob(m))**2); y = m - np.average(m, weights=w); p = np.abs(np.exp(2j*np.pi*(np.outer(f + g, t) % 1)) @ (w * y)); return Clock(t, m, e, f + g[p.argmax()], min(K.nh, 5), K.others[:4] if len(t) > 600 else [])
def same_clock(K, d):
    """V band: frequency and drift of the I band"""
    t, m, e = d; Y = Clock.__new__(Clock); k = np.abs(m - np.median(m)) < 8 * rob(m); Y.t, Y.m, Y.e0 = t[k], m[k], e[k]; Y.e = Y.e0.copy(); Y.good = np.ones(k.sum(), bool); Y.season = np.zeros(k.sum(), int); Y.mid = K.mid; Y.shift = np.zeros(k.sum()); Y.others = []; Y.nh = min(K.nh, 3 if k.sum() < 100 else 4); Y.clip = 4.5
    for _ in range(4): Y.f, Y.fd = K.f, K.fd; Y.fit()
    Y.f, Y.fd = K.f, K.fd; X = Y.design(); w = Y.good / Y.e; Y.c = solve(X * w[:, None], Y.m * w); Y.wave(X); return Y
if __name__ == '__main__': report(*(find(sys.argv[1]) if len(sys.argv) == 2 else (sys.argv[1], *map(float, sys.argv[2:5]))))
