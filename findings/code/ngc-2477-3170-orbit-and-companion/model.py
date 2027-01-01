"""Joint orbit model: velocities (two zero points) and Gaia along-scan positions. The companion is taken to give no light.
Nonlinear: q = mean longitude at epoch, e cos w, e sin w, K, node, cos(tilt), at a period P. Linear parts are solved inside."""
import csv, pathlib
import numpy as np
from scipy.optimize import least_squares
H = pathlib.Path(__file__).resolve().parent
AU, REF = 1.495978707e8, 2457936.875      # km; J2017.5
SCALE, SCALE_V = [.1, .05, .05, .3, .1, .1], [.1, .05, .05, .5]

def table(n): return np.array([[float(x) for x in r] for r in list(csv.reader(open(H/n)))[1:]])
def kepler(M, e):
    M = np.mod(M, 2*np.pi); E = np.where(e > .8, np.pi, M)*np.ones_like(M)
    for _ in range(60):
        d = (E - e*np.sin(E) - M)/(1 - e*np.cos(E)); E = E - d
        if np.max(np.abs(d)) < 1e-10: break
    return E
def thiele(a, i, w, O):
    cw, sw, cO, sO, ci = np.cos(w), np.sin(w), np.cos(O), np.sin(O), np.cos(i)
    return a*np.array([cw*cO - sw*sO*ci, cw*sO + sw*cO*ci, -sw*cO - cw*sO*ci, -sw*sO + cw*cO*ci])

class Joint:
    def __init__(s, floor=0.05, scale=1., old=None, new=None, G=None, plx_bias=0.):
        old = table('velocities_old.csv') if old is None else old; new = table('velocities_dr4.csv') if new is None else new
        G = table('transits.csv') if G is None else G
        s.t, s.v, s.e = np.r_[old, new].T; s.I = np.r_[np.zeros(len(old)), np.ones(len(new))]
        s.T, s.s, s.c, s.f, err, s.y = G.T[:6]; s.err = np.hypot(err, floor)*scale; s.n = len(G); s.t0 = 2457933.14; s.bias = plx_bias      # measured less true parallax, mas
    def elements(s, q, P):
        e = min(np.hypot(q[1], q[2]), .97); w = np.arctan2(q[2], q[1]); return s.t0 - (q[0] - w)*P/2/np.pi, e, w, q[3]
    def orbit(s, q, P):
        """offset of the giant along the scan, au"""
        T, e, w, K = s.elements(q, P); i = np.arccos(np.clip(q[5], -.9999, .9999)); a = K*P*86400*np.sqrt(1 - e*e)/2/np.pi/AU/np.sin(i)     # K < 0 stands for omega + 180 at the same node
        A, B, F, Gg = thiele(a, i, w, q[4]); E = kepler(2*np.pi*(s.T - T)/P, e); X = np.cos(E) - e; Y = np.sqrt(1 - e*e)*np.sin(E)
        return (B*X + Gg*Y)*s.s + (A*X + F*Y)*s.c, a, i
    def residuals(s, q, P, positions=True, full=False):
        T, e, w, K = s.elements(q, P); E = kepler(2*np.pi*(s.t - T)/P, e); nu = 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2))
        D = np.stack([np.ones(len(s.t)), s.I], 1)/s.e[:, None]; z = (s.v - K*(np.cos(nu + w) + e*np.cos(w)))/s.e
        g = np.linalg.lstsq(D, z, rcond=None)[0]; r = z - D@g
        if not positions: return r
        orb, a, i = s.orbit(q, P); tau = (s.T - REF)/365.25
        M = np.stack([s.s, s.c, tau*s.s, tau*s.c, s.f + orb], 1)/s.err[:, None]; z = (s.y + s.bias*orb)/s.err; u = np.linalg.lstsq(M, z, rcond=None)[0]; r2 = z - M@u
        if not full: return np.r_[r, r2]
        return dict(P=P, T=T, e=e, omega=np.degrees(w + (np.pi if K < 0 else 0)) % 360, K=abs(K), node=np.degrees(q[4]) % 360, tilt=np.degrees(i), a1=abs(a), plx=u[4], pmra=u[2], pmdec=u[3],
                    gamma=g[0], dr4_zero=g[1], chi_v=float(r@r), chi_p=float(r2@r2), chi=float(r@r + r2@r2))
    def velocity(s, q, P, t):
        """velocity at times t on the zero point of the old set; second value: DR4 zero point less old"""
        T, e, w, K = s.elements(q, P); E = kepler(2*np.pi*(t - T)/P, e); nu = 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2)); r = s.residuals(q, P, full=True)
        return r['gamma'] + K*(np.cos(nu + w) + e*np.cos(w)), r['dr4_zero']
    def positions_alone(s, P):
        """best chi2 of the positions without any velocity: the orbit's shape on the sky is free"""
        tau = (s.T - REF)/365.25
        def res(z):
            E = kepler(2*np.pi*(s.T - z[0]*P)/P, z[1]); X = np.cos(E) - z[1]; Y = np.sqrt(1 - z[1]**2)*np.sin(E)
            M = np.stack([s.s, s.c, tau*s.s, tau*s.c, s.f, X*s.s, X*s.c, Y*s.s, Y*s.c], 1)/s.err[:, None]; z = s.y/s.err; return z - M@np.linalg.lstsq(M, z, rcond=None)[0]
        p0 = s.t0/P; return min(2*least_squares(res, [p0 + a, e], bounds=([p0 - 2, 0], [p0 + 3, .95]), x_scale=[.1, .1], max_nfev=60).cost for a in np.arange(0, 1, .125) for e in (.3, .6))
    def velocities_only(s, P):
        b = None
        for l in np.arange(0, 6.3, .8):
            for w in np.arange(0, 6.3, 1.6):
                r = least_squares(s.residuals, [l, .5*np.cos(w), .5*np.sin(w), 4.], args=(P, False), x_scale=SCALE_V, max_nfev=40)
                if b is None or r.cost < b.cost: b = r
        return b.x, 2*b.cost
    def at(s, P, q0=None, starts=4):
        """joint fit with the period held"""
        if q0 is None: q0 = s.velocities_only(P)[0]
        g = sorted((np.sum(s.residuals(np.r_[q0, O, ci], P)**2), O, ci) for O in np.arange(0, 2*np.pi, np.pi/12) for ci in np.linspace(-.95, .95, 13)); st = []
        for _, O, ci in g:
            if all(abs(np.angle(np.exp(1j*(O - o)))) > .5 or abs(ci - d) > .3 for o, d in st): st.append((O, ci))
            if len(st) == starts: break
        b = None
        for O, ci in st:
            r = least_squares(s.residuals, np.r_[q0, O, ci], args=(P,), x_scale=SCALE, bounds=([-np.inf]*5 + [-.9995], [np.inf]*5 + [.9995]), max_nfev=40)
            if b is None or r.cost < b.cost: b = r
        return b.x, 2*b.cost
    def free(s, P0, q0):
        """joint fit with the period free; returns period, q, chi2, error of the period"""
        r = least_squares(lambda z: s.residuals(z[1:], z[0]*P0), np.r_[1, q0], x_scale=[.005] + SCALE, bounds=([.7] + [-np.inf]*5 + [-.9995], [1.4] + [np.inf]*5 + [.9995]), max_nfev=100)
        return r.x[0]*P0, r.x[1:], 2*r.cost, np.sqrt(np.linalg.pinv(r.jac.T@r.jac)[0, 0])*P0

def companion(r, m1):
    """companion mass from the velocity size, tilt and the giant's mass (Suns)"""
    f = 1.036149e-7*(1 - r['e']**2)**1.5*r['K']**3*r['P']; m = np.linspace(.01, 5, 499001)
    return m[np.argmin(np.abs(m**3*np.sin(np.radians(r['tilt']))**3/(m1 + m)**2 - f))], f
