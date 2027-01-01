"""Orbit models and the tests. Needs numpy and scipy."""
import csv, pathlib
import numpy as np
from scipy.optimize import least_squares
H = pathlib.Path(__file__).resolve().parent
AU, REF = 1.495978707e8, 2457936.875       # km; J2017.5
T1, T2 = 2455927.5, 2458057.5              # 2012.0 to the end of October 2017, the span of the 2018 paper

def table(n, hip=None):
    a = np.array([[float(x) for x in r] for r in list(csv.reader(open(H/n)))[1:]])
    return a if hip is None else a[a[:, 0] == hip][:, 1:]
def kepler(M, e):
    M = np.mod(M, 2*np.pi); E = np.where(e > .8, np.pi, M)*np.ones_like(M)
    for _ in range(60):
        d = (E - e*np.sin(E) - M)/(1 - e*np.cos(E)); E = E - d
        if np.max(np.abs(d)) < 1e-10: break
    return E
def rv(t, P, T, e, w, K):
    E = kepler(2*np.pi*((t - T)/P), e); nu = 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2)); w = np.radians(w)
    return K*(np.cos(nu + w) + e*np.cos(w))

# positions alone ---------------------------------------------------------------------------------------------------------
def positions_only(G, P0=None):
    """chi2 of place, motion, parallax and (if P0) a free orbit near period P0. 0.05 mas added to each error, as in the rule."""
    t, s, c, f, err, y = G.T; err = np.hypot(err, .05); tau = (t - REF)/365.25; base = [s, c, tau*s, tau*c, f]
    def res(z=None):
        C = list(base)
        if z is not None:
            e = min(abs(z[2]), .95); E = kepler(2*np.pi*(t - t.mean() - z[1]*P0)/(P0 + z[0]*span), e); X = np.cos(E) - e; Y = np.sqrt(1 - e*e)*np.sin(E); C += [X*c, X*s, Y*c, Y*s]
        D = np.stack(C, 1)/err[:, None]; return y/err - D@np.linalg.lstsq(D, y/err, rcond=None)[0]
    if P0 is None: return float(np.sum(res()**2)), None, None
    span = P0*P0/7200; b = None
    for ph in np.arange(0, 1, .125):
        for e in (.05, .3):
            r = least_squares(res, [0, ph, e], bounds=([-1, -2, 0], [1, 2, .95]), x_scale=[.3, .1, .1], max_nfev=60)
            if b is None or r.cost < b.cost: b = r
    return 2*b.cost, P0 + b.x[0]*span, b.x[2]

# velocities and positions together ---------------------------------------------------------------------------------------
class Joint:
    """q = mean longitude at t0, e cos w, e sin w, K, node, cos(tilt). V: list of velocity sets, each with its own zero point."""
    def __init__(s, V, G):
        s.t, s.v, s.e = np.concatenate(V).T; s.I = np.repeat(np.arange(len(V)), [len(x) for x in V]); s.nset = len(V)
        s.T, s.s, s.c, s.f, err, s.y = G.T; s.err = np.hypot(err, .05); s.t0 = float(np.mean(V[-1][:, 0]))
    def parts(s, q, P):
        e = min(np.hypot(q[1], q[2]), .97); w = np.arctan2(q[2], q[1]); return s.t0 - (q[0] - w)*P/2/np.pi, e, w, q[3]
    def res(s, q, P, positions=True, full=False):
        T, e, w, K = s.parts(q, P); D = (s.I[:, None] == np.arange(s.nset))/s.e[:, None]; z = (s.v - rv(s.t, P, T, e, np.degrees(w), K))/s.e
        g = np.linalg.lstsq(D, z, rcond=None)[0]; r = z - D@g
        if not positions: return r
        i = np.arccos(np.clip(q[5], -.9999, .9999)); a = K*P*86400*np.sqrt(1 - e*e)/2/np.pi/AU/np.sin(i)
        cw, sw, cO, sO, ci = np.cos(w), np.sin(w), np.cos(q[4]), np.sin(q[4]), np.cos(i)
        E = kepler(2*np.pi*(s.T - T)/P, e); X = np.cos(E) - e; Y = np.sqrt(1 - e*e)*np.sin(E)
        o = a*(((cw*sO + sw*cO*ci)*X + (-sw*sO + cw*cO*ci)*Y)*s.s + ((cw*cO - sw*sO*ci)*X + (-sw*cO - cw*sO*ci)*Y)*s.c)
        tau = (s.T - REF)/365.25; M = np.stack([s.s, s.c, tau*s.s, tau*s.c, s.f + o], 1)/s.err[:, None]; z = s.y/s.err; u = np.linalg.lstsq(M, z, rcond=None)[0]; r2 = z - M@u
        if not full: return np.r_[r, r2]
        return dict(P=P, T=T, e=e, omega=np.degrees(w) % 360, K=K, node=np.degrees(q[4]) % 360, tilt=np.degrees(i), plx=u[4], gamma=g, chi_v=float(r@r), chi_p=float(r2@r2))
    def velocities_only(s, P):
        b = None
        for l in np.arange(0, 6.3, .8):
            for w in np.arange(0, 6.3, 1.6):
                r = least_squares(s.res, [l, .2*np.cos(w), .2*np.sin(w), 10.], args=(P, False), x_scale=[.1, .05, .05, .5], max_nfev=40)
                if r.x[3] > 0 and (b is None or r.cost < b.cost): b = r
        return b.x, 2*b.cost
    def fit(s, P0):
        q0 = s.velocities_only(P0)[0]; g = sorted((np.sum(s.res(np.r_[q0, O, c], P0)**2), O, c) for O in np.arange(0, 6.28, .26) for c in np.linspace(-.95, .95, 13)); b = None
        for _, O, c in g[:1] + g[5:6] + g[20:21]:
            r = least_squares(lambda z: s.res(z[1:], z[0]*P0), np.r_[1, q0, O, c], x_scale=[1e-4, .1, .05, .05, .3, .1, .1], bounds=([.98] + [-np.inf]*5 + [-.9995], [1.02] + [np.inf]*5 + [.9995]), max_nfev=100)
            if b is None or r.cost < b.cost: b = r
        o = s.res(b.x[1:], b.x[0]*P0, full=True); o['P_err'] = float(np.sqrt(np.linalg.pinv(b.jac.T@b.jac)[0, 0])*P0); return o

# velocities read from the 2018 figure, whose cycle is unknown ------------------------------------------------------------
def places(phase, P, T0):
    """every date inside the survey that a plotted point could have"""
    t = T0 + P*(phase[:, None] + np.arange(-60, 400)); return np.where((t >= T1) & (t <= T2), t, np.nan)
def score(t, v, normal, el, g0, shift=0.):
    """rms about orbit el (one zero point free) when each point takes its best date"""
    m = rv(np.where(np.isnan(t), T1, t) - shift, *el); m = np.where(np.isnan(t), 1e6, m); k = normal > 0; b = (1e9,)
    for g in g0 + np.arange(-4, 4.01, .25):
        for _ in range(4): r = v[:, None] - m - g; j = np.argmin(np.abs(r), 1); d = r[np.arange(len(v)), j]; g = g + d[k].mean()
        d = d - d[k].mean(); s = np.sqrt(np.sum(d[k]**2)/(k.sum() - 1))
        if s < b[0]: b = (s, g, t[np.arange(len(v)), j], d)
    return b

if __name__ == '__main__':                 # writes curve.csv, the data of the chart
    L = {int(r[0]): r[1:] for r in table('orbits_2018.csv')}; V = table('velocities_dr4.csv', 40479); r = Joint([V], table('transits.csv', 40479)).fit(43.68); el = [r[k] for k in ('P', 'T', 'e', 'omega', 'K')]
    p = table('figure_points.csv', 40479); b = score(places(p[:, 0], *L[40479][:2]), p[:, 1], p[:, 2], el, r['gamma'][0]); g = r['gamma'][0]; c = csv.writer(open(H/'curve.csv', 'w', newline=''), lineterminator='\n'); c.writerow('orbit_phase,bjd,older_2018_paper,gaia_dr4,harps,orbit_43.67_d,orbit_58.21_d'.split(','))
    f = lambda t: round(float((t - el[1])/el[0] % 1), 4); m = lambda t: round(float(rv(np.array([t]), *el)[0] + g), 2); o = L[40479]; n = lambda t: round(float(rv(np.array([t]), *o[:5])[0] + o[5]), 2); R = []
    for t, v, z in zip(b[2], p[:, 1], p[:, 2]): R.append([f(t), round(t, 2), round(v - b[1] + g, 2), '', '', '', ''])
    for t, v, _ in V: R.append([f(t), round(t, 2), '', round(v, 2), '', '', n(t)])
    R.append([f(2457346.8624), 2457346.86, '', '', -55.2, '', n(2457346.8624)])
    for x in np.linspace(0, 1, 41): R.append([round(x, 4), '', '', '', '', m(el[1] + x*el[0]), ''])
    c.writerows(sorted(R, key=lambda q: q[0]))
