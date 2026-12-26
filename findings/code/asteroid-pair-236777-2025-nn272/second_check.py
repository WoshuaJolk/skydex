"""A second, separately written calculation of the orbit difference and the dates, a test with made-up partners, and the same fit with only the seven Rubin offsets measured in the same exposures as (236777). Prints second_check.txt.

usage: uv run --with numpy,scipy,astropy,rebound==4.6.0,assist==1.2.3,naif-de440,jpl-small-bodies-de441-n16,mpc-obscodes python second_check.py > second_check.txt   (about 5 minutes)
What differs from fit_and_dates.py: the unknown is the state of 2025 NN272 in July 2025, and a shared position is imposed on it as a constraint (fit_and_dates.py starts the small body at the large one
at the shared date); the weights of (236777) are taken from the scatter of each telescope. Shared with it: the packages ASSIST and REBOUND, the positions and the 2015 offsets.
"""
import csv, json, numpy as np, rebound, assist, naif_de440, jpl_small_bodies_de441_n16 as sb, mpc_obscodes
from astropy.time import Time
from astropy.utils import iers
from astropy.coordinates import EarthLocation
import astropy.units as u
iers.conf.auto_download = False; iers.conf.iers_degraded_accuracy = 'warn'
EPH = assist.Ephem(naif_de440.de440, sb.de441_n16); J0 = EPH.jd_ref; OBS = json.load(open(mpc_obscodes.mpc_obscodes))
c, AU = 299792.458*86400/149597870.7, 149597870.7; MS = AU*1e3/86400; EPS = np.radians(23.439291111); STEP = np.array([2e-6]*3 + [2e-8]*3)
def pv(n, t): p = EPH.get_particle(n, t); return np.array([p.x, p.y, p.z, p.vx, p.vy, p.vz])
def prop(S, t0, T):                                      # states (k, 6) at t0 to (times, k, 6)
    S = np.atleast_2d(S); T = np.atleast_1d(T).astype(float); out = np.empty((len(T), len(S), 6))
    for back in (0, 1):
        ix = np.flatnonzero(T < t0) if back else np.flatnonzero(T >= t0)
        if not len(ix): continue
        ix = ix[np.argsort(T[ix])]; ix = ix[::-1] if back else ix; sim = rebound.Simulation(); sim.t = t0
        for s in S: sim.add(x=s[0], y=s[1], z=s[2], vx=s[3], vy=s[4], vz=s[5])
        ex = assist.Extras(sim, EPH); sim.dt = -1. if back else 1.
        for i in ix: ex.integrate_or_interpolate(T[i]); out[i] = [[q.x, q.y, q.z, q.vx, q.vy, q.vz] for q in sim.particles]
        ex.detach(sim)
    return out
def parse(f):
    R = []
    for l in open(f).read().split('\n'):
        if len(l) < 80 or l[14] in 'SsRrVv' or OBS.get(l[77:80], {}).get('cos') is None: continue
        y, m, d = l[15:32].split(); D = float(d); h = l[32:44].split(); g = l[44:56].split(); s = -1 if g[0][0] == '-' else 1
        R.append((Time(f'{y}-{m}-{int(D):02d}T00:00:00', scale='utc').jd + D - int(D), 15*(float(h[0]) + float(h[1])/60 + float(h[2])/3600), s*(abs(float(g[0])) + float(g[1])/60 + float(g[2])/3600), l[77:80]))
    return R
class Data:
    def __init__(s, rows, err):
        s.jd, s.ra, s.de = np.array([r[:3] for r in rows]).T; s.code = np.array([r[3] for r in rows]); s.e = np.ones((len(rows), 2))*np.array(err, float); s.t = Time(s.jd, format='jd', scale='utc').tdb.jd - J0; s.o = []
        for jd, t, k in zip(s.jd, s.t, s.code):
            o = OBS[k]; lo = np.radians(o['Longitude']); a = 6378.137
            s.o.append(pv('Earth', t)[:3] + EarthLocation.from_geocentric(a*o['cos']*np.cos(lo)*u.km, a*o['cos']*np.sin(lo)*u.km, a*o['sin']*u.km).get_gcrs_posvel(Time(jd, format='jd', scale='utc'))[0].xyz.to(u.au).value)
        s.o = np.array(s.o)
def resid(S, t0, D):                                     # measured minus computed in units of the error, for k states
    X = prop(S, t0, D.t); o = D.o[:, None, :]; r = X[..., :3]; acc = -.00029591220828*r/np.linalg.norm(r, axis=2)[..., None]**3; tau = np.linalg.norm(r - o, axis=2)/c
    for _ in range(5): d = r - X[..., 3:]*tau[..., None] + .5*acc*tau[..., None]**2 - o; n = np.linalg.norm(d, axis=2); tau = n/c
    ra, de = np.degrees(np.arctan2(d[..., 1], d[..., 0])) % 360, np.degrees(np.arcsin(d[..., 2]/n))
    return np.concatenate([((D.ra[:, None] - ra + 180) % 360 - 180)*np.cos(np.radians(D.de))[:, None]*3600/D.e[:, :1], (D.de[:, None] - de)*3600/D.e[:, 1:]])
def around(s): return np.r_[[s], s + np.diag(STEP), s - np.diag(STEP)]
def lsq(s, t0, D, it=8):
    for _ in range(it):
        R = resid(around(s), t0, D); A = (R[:, 1:7] - R[:, 7:])/2; dx = np.linalg.lstsq(A, -R[:, 0], rcond=1e-15)[0]; s = s + dx*STEP
        if np.abs(A@dx).max() < 1e-3: break
    return s, np.linalg.inv(A.T@A)*np.outer(STEP, STEP), resid(s, t0, D)[:, 0]
def elements(s, t):
    h = s - pv('Sun', t); R = np.array([[1, 0, 0], [0, np.cos(EPS), np.sin(EPS)], [0, -np.sin(EPS), np.cos(EPS)]]); r, v = R@h[:3], R@h[3:]; mu = .0002959122082855911; L = np.cross(r, v); w = L/np.linalg.norm(L); q = np.cross(v, L)/mu - r/np.linalg.norm(r); e = np.linalg.norm(q); n = np.array([-L[1], L[0], 0])
    f = np.arctan2(np.cross(q, r)@w, q@r); E = 2*np.arctan(np.sqrt((1 - e)/(1 + e))*np.tan(f/2)); return 1/(2/np.linalg.norm(r) - v@v/mu), e, np.arccos(w[2]), np.arctan2(n[1], n[0]), np.arctan2(np.cross(n, q)@w, n@q), E - e*np.sin(E)
def six(s): a, e, i, O, w, M = elements(s, T0); return np.array([np.sqrt(1.25)*np.log(a), np.sqrt(2)*e*np.cos(O + w), np.sqrt(2)*e*np.sin(O + w), np.sqrt(2)*np.sin(i)*np.cos(O), np.sqrt(2)*np.sin(i)*np.sin(O), O + w + M])
wrap = lambda x: (x + np.pi) % (2*np.pi) - np.pi

S = json.load(open('start_orbits.json')); R = np.array([[1, 0, 0], [0, np.cos(EPS), -np.sin(EPS)], [0, np.sin(EPS), np.cos(EPS)]]); a, b = parse('mpc_236777.txt'), parse('mpc_2025_nn272.txt'); T0 = float(Data(b, .1).t.mean())
def start(k): h = np.array(S[k]['heliocentric_ecliptic_state_au_au_per_day']); t = 2400000.5 + S[k]['epoch_mjd_tdb'] - J0; return prop(np.r_[R@h[:3], R@h[3:]] + pv('Sun', t), t, [T0])[0, 0]
D = Data(a, .6); sA, ok, n = start('236777'), np.ones(len(a), bool), len(a)
for k in range(4):
    sA, CA, r = lsq(sA, T0, D); q = np.c_[r[:n], r[n:]]*D.e
    if k == 3: break
    for t in set(D.code): m = (D.code == t) & ok; D.e[m] = max(np.sqrt((q[m]**2).mean()) if m.sum() > 4 else .7, .08)
    ok = np.hypot(*(q/D.e).T) <= 4.5; D.e[~ok] = 1e3
rows, err = list(b), [(.1, .1)]*len(b)
for o in csv.DictReader(open('offsets_2015.csv')):       # tangent-plane offsets from the predicted place of the asteroid
    r0, d0, x, y = np.radians([float(o['asteroid_ra_deg']), float(o['asteroid_dec_deg']), float(o['east_arcsec'])/3600, float(o['north_arcsec'])/3600])
    d = np.array([np.cos(d0)*np.cos(r0), np.cos(d0)*np.sin(r0), np.sin(d0)]) + x*np.array([-np.sin(r0), np.cos(r0), 0]) + y*np.array([-np.sin(d0)*np.cos(r0), -np.sin(d0)*np.sin(r0), np.cos(d0)]); d /= np.linalg.norm(d)
    rows.append((float(o['mid_jd_utc']), np.degrees(np.arctan2(d[1], d[0])) % 360, np.degrees(np.arcsin(d[2])), 'W84')); err.append((np.hypot(float(o['err_east']), .03), np.hypot(float(o['err_north']), .03)))
s9, _, r9 = lsq(start('2025NN272'), T0, Data(b, .1)); D = Data(rows, err); sN, CN, rN = lsq(s9, T0, D); base = (rN**2).sum(); speed = 29784.7/np.sqrt(elements(sA, T0)[0])
def differ(s): q = six(s) - six(sA); return np.linalg.norm(q[:5])*speed, np.degrees(wrap(q[5]))
V, gap = differ(sN); g = np.random.default_rng(11); q = np.array([differ(s) for s in g.multivariate_normal(sN, CN, 4000)])
print('chi-squared of 2025 NN272: %.1f for 12 with the 2025 positions alone, %.1f for 18 with April 2015' % ((r9**2).sum(), base))
print('orbit difference %.2f m/s (5-95%% %.2f to %.2f), gap along the orbit %.4f deg (%.4f to %.4f)' % (V, *np.percentile(q[:, 0], [5, 95]), gap, *np.percentile(q[:, 1], [5, 95])), flush=True)

# shared positions, one passage at a time
def passages(sN, CN, D, base, years):
    L = np.linalg.cholesky(CN)
    for y in years:
        t = np.arange(y - 2000 - .12, y - 2000 + .12, .25/365.25)*365.25; X = prop(np.r_[[sA], [sN], sN + L.T, sN - L.T], T0, t)[..., :3]; d = X[:, 1] - X[:, 0]; G = ((X[:, 2:8] - X[:, 8:14])/2).transpose(0, 2, 1)
        z = np.linalg.solve(np.einsum('tik,tjk->tij', G, G), d[..., None])[..., 0]; k = (d*z).sum(1).argmin(); T = t[k]; s = sN - L@(G[k].T@z[k])
        for _ in range(4):                                   # Gauss-Newton steps that keep the two at one place; the date is free
            F = resid(around(s), T0, D); B = (F[:, 1:7] - F[:, 7:])/2; Ni = np.linalg.inv(B.T@B); u0 = -Ni@(B.T@F[:, 0]); tt = np.linspace(T - 1.5, T + 1.5, 61); X = prop(np.r_[[sA], around(s)], T0, tt)[..., :3]; d = X[:, 1] - X[:, 0]; G = ((X[:, 2:8] - X[:, 8:14])/2).transpose(0, 2, 1)
            q = [u0 - Ni@A.T@np.linalg.solve(A@Ni@A.T, e + A@u0) for e, A in zip(d, G)]; k = np.argmin([((F[:, 0] + B@p)**2).sum() for p in q]); T = tt[k]; s = s + q[k]*STEP
            if np.abs(B@q[k]).max() < 1e-3: break
        X = prop([sA, s], T0, [T])[0]; print('  %s  rise in chi-squared %5.2f  speed %.2f m/s' % (Time(T + J0, format='jd', scale='tdb').isot[:10], (resid(s, T0, D)[:, 0]**2).sum() - base, np.linalg.norm(X[1, 3:] - X[0, 3:])*MS), flush=True)
passages(sN, CN, D, base, [2015.89, 2013.12] + [2008.55 - 4.565*k for k in range(13)]); L = np.linalg.cholesky(CN)

# made-up partners: the same orbit difference and the same gap (ahead or behind), but a random direction of the difference. How many could also have shared a place with (236777) between 1895 and April 2015?
M = np.array([(six(sA + e) - six(sA - e))/2 for e in np.diag(STEP)]).T; M[5] = wrap(M[5]); Mi = np.linalg.inv(M)*STEP[:, None]; t = np.arange(-104.9, 15.29, .5/365.25)*365.25; P = []
for w in np.array_split(t, 24): X = prop(around(sA), T0, w)[..., :3]; P.append(((X[:, 1:7] - X[:, 7:13])/2).transpose(0, 2, 1)/STEP)
P = np.concatenate(P); G = P@L; K = np.linalg.inv(np.einsum('tik,tjk->tij', G, G)); least = lambda ds: (lambda d: np.einsum('ti,tij,tj->t', d, K, d).min())(P@ds); real = least(sN - sA); g = np.random.default_rng(5); m = []
for i in range(1000): v = g.normal(size=5); m.append(least(Mi@np.r_[v*V/speed/np.linalg.norm(v), np.radians(gap)*(1 if i % 2 else -1)]))
m = np.array(m); print('1000 made-up partners: %d share a position within the 95%% limit (rise below 6.0), %d fit as well as 2025 NN272 (rise below %.2f, linear estimate in steps of half a day)' % ((m < 6).sum(), (m <= real).sum(), real))

# only the seven Rubin positions with (236777) in the same exposure, as offsets from it (its own misses are taken off, so shared position errors cancel), with the three nights of 2015
near = [min((q for q in a if q[3] == 'X05'), key=lambda q: abs(q[0] - r[0])) for r in b]; same = [i for i in range(len(b)) if abs(near[i][0] - b[i][0]) < 3e-6]; k = len(same); off = resid(sA, T0, Data([near[i] for i in same], 1.))[:, 0]/3600
rows7 = [(b[i][0], b[i][1] - off[j]/np.cos(np.radians(b[i][2])), b[i][2] - off[k + j], 'X05') for j, i in enumerate(same)] + rows[len(b):]
for e in (.1, .05):
    D7 = Data(rows7, [(e, e)]*k + err[len(b):]); s7, C7, r7 = lsq(sN, T0, D7); base7 = (r7**2).sum(); g = np.random.default_rng(11); q = np.array([differ(s)[0] for s in g.multivariate_normal(s7, C7, 4000)])
    print('%d same-exposure offsets of 2025 with errors of %.2f arcsec: chi-squared %.1f for %d, orbit difference %.2f m/s (5-95%% %.2f to %.2f)' % (k, e, base7, len(r7) - 6, differ(s7)[0], *np.percentile(q, [5, 95])), flush=True); passages(s7, C7, D7, base7, [2013.12] + [2008.55 - 4.565*k for k in range(11)])
