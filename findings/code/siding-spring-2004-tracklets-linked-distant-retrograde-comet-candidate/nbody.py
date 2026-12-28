"""Orbit of the 2004 object with the pull of the planets; prediction with its error ellipse."""
import json
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from link import *
from astropy.time import Time
MU = dict(jupiter=1 / 1047.3486, saturn=1 / 3497.898, uranus=1 / 22902.98, neptune=1 / 19412.24, earth=1 / 332946.05, venus=1 / 408523.71)
_g = np.arange(50800, 56200, 4.); _a = Time(_g, format='mjd', scale='tdb'); _s = get_body_barycentric_posvel('sun', _a, ephemeris='builtin')[0].xyz.to_value('au').T
PL = [(m, CubicSpline(_g, get_body_barycentric_posvel(n, _a, ephemeris='builtin')[0].xyz.to_value('au').T - _s)) for n, m in MU.items()]
def f(t, y):
    x = y[:3]; a = -GM * x / (x @ x) ** 1.5
    for m, s in PL: p = s(t); d = p - x; a = a + GM * m * (d / (d @ d) ** 1.5 - p / (p @ p) ** 1.5)
    return np.r_[y[3:], a]
def direction(X, t0, T, P):
    """unit vectors from P at times T (light time included)"""
    lo, hi = min(T.min(), t0) - 1, max(T.max(), t0) + 1; S = []
    for e in (lo, hi): S.append(solve_ivp(f, (t0, e), X, method='DOP853', rtol=1e-11, atol=1e-13, dense_output=True).sol)
    pos = lambda t: np.array([(S[0] if q < t0 else S[1])(q)[:3] for q in t]); rho = np.zeros(len(T))
    for _ in range(3): d = pos(T - rho / C) - P; rho = np.linalg.norm(d, axis=1)
    return d / rho[:, None], rho
def refit(X0, t0, t, P, U, E, N, s):
    sc = np.array([1.] * 3 + [.01] * 3); res = lambda z: (lambda a: np.r_[((a - U) * E).sum(1) / s, ((a - U) * N).sum(1) / s])(direction(X0 + z * sc, t0, t, P)[0])
    m = least_squares(res, np.zeros(6), x_scale=1e-3, diff_step=1e-5, xtol=1e-14, ftol=1e-13, gtol=1e-14); h = 1e-5
    J = np.array([(res(m.x + h * e) - res(m.x - h * e)) / (2 * h) for e in np.eye(6)]).T; cov = np.linalg.inv(J.T @ J); return X0 + m.x * sc, cov * np.outer(sc, sc), 2 * m.cost
def where(X, cov, t0, mjd, code):
    T, P, V = observer(np.array([mjd]), np.array([int.from_bytes(code, 'big')])); T2, P2, _ = observer(np.array([mjd + .02]), np.array([int.from_bytes(code, 'big')])); go = lambda Y: direction(Y, t0, T, P)[0][0]; u, rho = direction(X, t0, T, P); u = u[0]
    ra, de = np.arctan2(u[1], u[0]), np.arcsin(u[2]); E = np.array([-np.sin(ra), np.cos(ra), 0]); N = np.cross(u, E); h = np.array([1e-4] * 3 + [1e-6] * 3); J = np.array([[(go(X + d) - go(X - d)) @ q / (2 * d.max()) for d in np.diag(h)] for q in (E, N)]); S = J @ cov @ J.T * AS ** 2
    w = direction(X, t0, T2, P2)[0][0] - u; return np.degrees(ra) % 360, np.degrees(de), S, (w @ E * AS / .48, w @ N * AS / .48), rho[0]
def ours():
    F = load('data/tracklets_705fixed.npz'); pf = {int(l): k for k, l in enumerate(F['line'])}; c = json.load(open('results/captured.json'))[1]; k = np.array([pf[l] for l in c['line']]); k = k[np.argsort(F['mjd'][k])]; g = prepare({q: v[k] for q, v in F.items()}); return np.array(c['X']), c['t0'], points(g, np.arange(4))
if __name__ == '__main__':
    X0, t0, (t, P, U, E, N, s) = ours(); X, cov, chi = refit(X0, t0, t, P, U, E, N, s); print('chi2/dof %.2f' % (chi / 10), {q: round(float(v), 4) for q, v in elements(X).items()}); np.savez('results/orbit2004.npz', X=X, cov=cov, t0=t0)
    for m, code in ((53741.4812, b'705'), (53741.4845, b'705'), (55236.373, b'F51')):
        ra, de, S, r, rho = where(X, cov, t0, m, code); w, v = np.linalg.eigh(S); print('MJD %.4f RA %.4f Dec %.4f | 1-sigma %.0f x %.0f", long axis %.0f deg E of N | rate "/h E %.2f N %.2f | %.2f au away' % (m, ra, de, w[1] ** .5, w[0] ** .5, np.degrees(np.arctan2(v[0, 1], v[1, 1])) % 180, *r, rho))
