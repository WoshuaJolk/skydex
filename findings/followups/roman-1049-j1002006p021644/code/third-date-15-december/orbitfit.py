"""Small orbit fitter: Sun + Earth-Moon + Jupiter to Neptune (positions from sun_planets.csv, JPL DE440s), light time, observer places from the tables. Needs numpy and scipy."""
import csv, os, numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); AU = 149597870.7; C = 299792.458*86400/AU; AS = 206264.80624709636
rd = lambda f: list(csv.DictReader(open(os.path.join(HERE, f))))
_t = np.array([[float(v) for v in r.values()] for r in rd('sun_planets.csv')]); SP = CubicSpline(_t[:, 0], _t[:, 1:].reshape(len(_t), 6, 3)); SV = SP.derivative()
GM = np.array([132712440041.279+22031.869+324858.592+42828.376, 403503.236, 126712764.1, 37940584.84, 5794556.4, 6836527.1])*86400**2/AU**3; MU = 132712440041.279*86400**2/AU**3   # Mercury, Venus and Mars are added to the Sun
tdb = lambda mjd_utc: np.asarray(mjd_utc, float)+69.184/86400
def acc(t, r): d = SP(t)-r[:, None, :]; return np.einsum('b,nbk,nb->nk', GM, d, np.sum(d*d, -1)**-1.5)
def fly(r0, v0, t0, times, rtol=1e-9):
    """positions and velocities of n bodies at the given times: (n, nt, 3) each"""
    n = len(r0); y0 = np.concatenate([r0, v0], 1).ravel(); out = np.empty((n, len(times), 6))
    def f(t, y): y = y.reshape(n, 6); return np.concatenate([y[:, 3:], acc(t, y[:, :3])], 1).ravel()
    for s in (1, -1):
        m = times >= t0 if s > 0 else times < t0
        if m.any():
            tt, ix = np.unique(times[m], return_inverse=True); q = tt[::s]; z = solve_ivp(f, (t0, q[-1]+s*1e-6), y0, method='DOP853', t_eval=q, rtol=rtol, atol=1e-12).y.reshape(n, 6, -1)[:, :, ::s]; out[:, m] = z[:, :, ix].transpose(0, 2, 1)
    return out[..., :3], out[..., 3:]
def unit(ra, de): ra, de = np.radians(ra), np.radians(de); return np.stack([np.cos(de)*np.cos(ra), np.cos(de)*np.sin(ra), np.sin(de)], -1)
class Orbit:
    """p = (x, y [arcsec], 1/distance [1/au], rates of x, y [arcsec/h], radial speed/distance [1e-4 / day]) at time t0, seen from the observer's place at t0"""
    ST = np.array([1e-2, 1e-2, 1e-5, 1e-4, 1e-4, 1e-3])
    def __init__(s, *T, t0=None):
        s.t, s.ra, s.de, s.se, s.sn, s.O = (np.concatenate([x[k] for x in T]) for k in ('t', 'ra', 'de', 'se', 'sn', 'O')); s.t0 = s.t.mean() if t0 is None else t0; s.O0 = s.O[np.argmin(abs(s.t-s.t0))]
        u = unit(s.ra, s.de); n = u.mean(0); n /= np.linalg.norm(n); a = np.arctan2(n[1], n[0]); d = np.arcsin(n[2]); s.n, s.e, s.k = n, np.array([-np.sin(a), np.cos(a), 0]), np.array([-np.sin(d)*np.cos(a), -np.sin(d)*np.sin(a), np.cos(d)]); s.X, s.Y = s.plane(u)
    def plane(s, u): z = u@s.n; return u@s.e/z*AS, u@s.k/z*AS
    def state(s, P): P = np.atleast_2d(P); g = 1/P[:, 2:3]; return s.O0+g*(s.n+P[:, 0:1]/AS*s.e+P[:, 1:2]/AS*s.k), g*(P[:, 3:4]*24/AS*s.e+P[:, 4:5]*24/AS*s.k+P[:, 5:6]*1e-4*s.n)
    def sky(s, P, t=None, O=None):
        """places in the tangent plane (arcsec east, north), one row per parameter set"""
        t, O = (s.t, s.O) if t is None else (np.asarray(t, float), O); R, V = fly(*s.state(P), s.t0, t); L = np.linalg.norm(R-O, axis=-1)/C
        for _ in range(3): L = np.linalg.norm(R-V*L[..., None]-O, axis=-1)/C
        return np.stack(s.plane(R-V*L[..., None]-O), -1)
    def res(s, P): q = s.sky(P); return np.concatenate([(q[..., 0]-s.X)/s.se, (q[..., 1]-s.Y)/s.sn], -1)
    def energy(s, P): r, v = s.state(P); r, v = r-SP(s.t0)[0], v-SV(s.t0)[0]; return (np.sum(v*v, -1)/2-MU/np.linalg.norm(r, axis=-1))/(MU/np.linalg.norm(r, axis=-1))   # below 0: bound to the Sun
    def cost(s, P): return np.concatenate([s.res(P), 300*np.clip(s.energy(P)+1e-4, 0, None)[:, None]], 1)   # keeps the search on bound orbits
    def start(s, rho, w=0.):
        P = (s.O-s.O0)/rho; dt = (s.t-s.t0)*24; W = 1/s.se; a = np.polyfit(dt, s.X*(1-P@s.n)+P@s.e*AS, 1, w=W); b = np.polyfit(dt, s.Y*(1-P@s.n)+P@s.k*AS, 1, w=W); return np.array([a[1], b[1], 1/rho, a[0], b[0], w])
    def solve(s, p, free=(0, 1, 2, 3, 4, 5), it=30):
        free = list(free); p = np.array(p, float)
        def full(z): q = np.tile(p, (len(z), 1)); q[:, free] = z; return q
        def jac(z): D = np.diag(s.ST[free]); A = s.cost(full(np.concatenate([z+D, z-D]))); m = len(free); return ((A[:m]-A[m:])/(2*s.ST[free])[:, None]).T
        r = least_squares(lambda z: s.cost(full(z[None]))[0], p[free], jac=jac, x_scale=s.ST[free]*100, bounds=([-np.inf if j != 2 else 1e-3 for j in free], [np.inf if j != 2 else 2. for j in free]), max_nfev=it); q = full(r.x[None])[0]; return q, float(np.sum(s.res(q)**2))
    def fit(s, rhos=(4, 9, 17, 28, 40, 60)):
        """best bound orbit from several starting distances"""
        best = None
        for rho in rhos:
            try: p, c = s.solve(s.start(rho), (0, 1, 2, 3, 4), 12); p, c = s.solve(p)
            except Exception: continue
            if best is None or c < best[1]: best = (p, c)
        s.p, s.chi2 = best; s.dof = 2*len(s.t)-6; q = s.sky(s.p)[0]; s.rms = np.sqrt(np.mean(np.r_[q[:, 0]-s.X, q[:, 1]-s.Y]**2)); return s
    def cloud(s, dchi=4., n=41, inside=0, seed=1):
        """bound orbits with chi-square within dchi of the best: walk through the radial speed, refit the other five numbers, then go to the edge of the allowed range in each of their five directions (inside > 0: that many random orbits inside it instead)"""
        E = np.sqrt(2*MU*s.p[2])*s.p[2]*1e4; D = np.eye(6)*s.ST; rng = np.random.default_rng(seed)
        def slope(q): A = s.res(np.concatenate([q+D, q-D])); return ((A[:6]-A[6:])/(2*s.ST)[:, None]).T
        J = slope(s.p); c = np.sqrt(np.sum(J*J, 0)); w0 = 1.25*np.sqrt(dchi*np.linalg.inv(J.T@J/np.outer(c, c))[5, 5])/c[5]; W = np.linspace(max(-1.05*E, s.p[5]-w0), min(1.05*E, s.p[5]+w0), n); mid = []; out = []
        for w in sorted(W, key=lambda w: abs(w-s.p[5])):
            q = min([m[0] for m in mid] or [s.p], key=lambda q: abs(q[5]-w)).copy(); q[5] = w; q, c = s.solve(q, (0, 1, 2, 3, 4), 12)
            if s.energy(q)[0] >= 0 or c > s.chi2+dchi+3: continue
            if c < s.chi2-.01: s.p, s.chi2 = q, c
            J = slope(q)[:, :5]; sc = np.sqrt(np.sum(J*J, 0)); U, S, Vt = np.linalg.svd(J/sc, full_matrices=False); mid.append((q, c, Vt.T/S/sc[:, None]))
        for q, c, B in mid:
            room = np.sqrt(max(dchi-(c-s.chi2), 0)); u = np.concatenate([np.zeros((1, 5)), np.eye(5), -np.eye(5)]) if not inside else rng.standard_normal((inside//len(mid), 5))
            if inside: u *= (rng.uniform(size=(len(u), 1))**.2)/np.linalg.norm(u, axis=1, keepdims=True)
            z = np.tile(q, (len(u), 1)); z[:, :5] += room*u@B.T; out.append(z)
        Q = np.concatenate(out); ch = np.concatenate([np.sum(s.res(z)**2, 1) for z in np.array_split(Q, max(1, len(Q)//2000))]); return Q[(ch < s.chi2+dchi+.05) & (s.energy(Q) < 0)]
    def grid(s, rhos, dchi=4., nf=15):
        """the same set by brute force, for short arcs whose allowed range is long and curved: distance and radial speed fixed on a grid, the other four numbers fitted"""
        out = []
        for rho in rhos:
            for f in np.linspace(-.985, .985, nf):
                try: p, c = s.solve(s.start(rho, f*np.sqrt(2*MU/rho)/rho*1e4), (0, 1, 3, 4), 8)
                except Exception: continue
                if c < s.chi2+dchi and s.energy(p)[0] < 0: out.append(p)
        return np.array(out)
    def el(s, P):
        """heliocentric ecliptic elements at t0: a, e, i, node, q, distance from the Sun, distance from the observer"""
        r, v = s.state(P); r, v = r-SP(s.t0)[0], v-SV(s.t0)[0]; o = np.radians(84381.448/3600); M = np.array([[1, 0, 0], [0, np.cos(o), np.sin(o)], [0, -np.sin(o), np.cos(o)]]); r, v = r@M.T, v@M.T
        R = np.linalg.norm(r, axis=1); h = np.cross(r, v); H = np.linalg.norm(h, axis=1); e = np.linalg.norm(np.cross(v, h)/MU-r/R[:, None], axis=1); a = 1/(2/R-np.sum(v*v, 1)/MU); return dict(a=a, e=e, i=np.degrees(np.arccos(h[:, 2]/H)), node=np.degrees(np.arctan2(h[:, 0], -h[:, 1]))%360, q=a*(1-e), sun=R, roman=1/np.atleast_2d(P)[:, 2])
def tracks(err=.015):
    D = {}
    for r in rd('roman_positions.csv'): D.setdefault(r['track'], []).append(r)
    return {k: table(v, err) for k, v in D.items()}
def table(v, err=None, floor=.05):
    g = lambda k: np.array([float(r[k]) for r in v]); n = len(v); se = np.full(n, err) if err else np.hypot(floor, g('ra_err_arcsec')); sn = np.full(n, err) if err else np.hypot(floor, g('dec_err_arcsec')); return dict(t=tdb(g('mjd_utc')), ra=g('ra_deg'), de=g('dec_deg'), se=se, sn=sn, O=np.stack([g('x_au'), g('y_au'), g('z_au')], 1))
def alerts(): 
    D = {}
    for r in rd('rubin_alerts.csv'): D.setdefault(r['alert_object'], []).append(r)
    return {k: table(v) for k, v in D.items()}
def own_lines(o, *T):
    """scatter of each date about its own straight line, after taking off the observer's motion at the fitted distance: rms per coordinate, corrected for the fitted numbers"""
    q = o.sky(o.p)[0]; i = 0; s = 0.; k = 0
    for x in T:
        n = len(x['t']); h = (x['t']-x['t'].mean())*24; A = np.stack([np.ones(n), h], 1)
        for z in (o.X[i:i+n]-q[i:i+n, 0], o.Y[i:i+n]-q[i:i+n, 1]): s += np.sum((z-A@np.linalg.lstsq(A, z, rcond=None)[0])**2); k += n-2
        i += n
    return s, k
