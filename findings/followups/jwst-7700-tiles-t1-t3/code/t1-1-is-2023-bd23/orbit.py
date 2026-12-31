"""Orbits: barycentric states, Sun + four giant planets (JPL positions), light time, topocentric observers. All angles from one tangent plane per object.
Parameters p = (a, b, g, ad, bd, gd) at MJD 61400 TDB: direction offsets (rad), 1/distance (1/au), and their rates (/day), seen from the barycentre-fixed frame of Bernstein & Khushalani."""
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline
AS = 206264.80624709636; C = 173.144632674; T0 = 61400.0; K2 = 0.01720209895 ** 2
GM = {"sun": K2 * (1 + 1 / 6023600 + 1 / 408523.71 + 1 / 328900.56 + 1 / 3098708), "jupiter": K2 / 1047.3486, "saturn": K2 / 3497.898, "uranus": K2 / 22902.98, "neptune": K2 / 19412.24}
MTOT = sum(GM.values()); UTC2TDB = 69.184 / 86400
class Ref:
    def __init__(s, d):
        s.f = {}
        for n in ("roman", "earth", *GM):
            z = np.loadtxt(Path(d) / f"{n}.csv", delimiter=",", skiprows=1); s.f[n] = CubicHermiteSpline(z[:, 0] - 2400000.5, z[:, 1:4], z[:, 4:7])
    def roman(s, utc): return s.f["roman"](np.asarray(utc) + UTC2TDB)
    def ctio(s, utc):
        from astropy.coordinates import EarthLocation, GCRS; from astropy.time import Time; from astropy.utils import iers; import astropy.units as u
        iers.conf.auto_download = False; iers.conf.iers_degraded_accuracy = "warn"
        g = EarthLocation.from_geodetic(-70.80649 * u.deg, -30.16967 * u.deg, 2215 * u.m).get_gcrs_posvel(Time(np.asarray(utc), format="mjd", scale="utc"))[0].xyz.to_value(u.au).T
        return s.f["earth"](np.asarray(utc) + UTC2TDB) + g
def basis(ra, de):
    a, d = np.radians(ra), np.radians(de)
    return np.array([[-np.sin(a), np.cos(a), 0], [-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)], [np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)]])
def state(p, B):
    p = np.atleast_2d(p); g = p[:, 2:3]; one = np.ones(len(p)); x = np.c_[p[:, 0], p[:, 1], one] / g; v = np.c_[p[:, 3], p[:, 4], p[:, 5]] / g; return x @ B, v @ B
def params(x, v, B):
    q, w = np.atleast_2d(x) @ B.T, np.atleast_2d(v) @ B.T; g = 1 / q[:, 2]; return np.c_[q[:, 0] * g, q[:, 1] * g, g, w[:, 0] * g, w[:, 1] * g, w[:, 2] * g]
def body(R, n, t):
    k = (n, float(t)); c = R.__dict__.setdefault("cache", {})
    if k not in c:
        if len(c) > 200000: c.clear()
        c[k] = R.f[n](t)
    return c[k]
def acc(x, t, R):
    a = np.zeros_like(x)
    for n, m in GM.items():
        d = body(R, n, t) - x; a += m * d / (np.sum(d * d, -1, keepdims=True)) ** 1.5
    return a
def integrate(x, v, tend, R, h=10.0):
    """RK4 from T0 to tend (TDB); returns node times and states, ascending"""
    n = max(1, int(np.ceil(abs(tend - T0) / h))); h = (tend - T0) / n; ts, X, V = [T0], [x], [v]; t = T0
    for _ in range(n):
        k1v = acc(x, t, R); k1x = v; k2v = acc(x + h / 2 * k1x, t + h / 2, R); k2x = v + h / 2 * k1v
        k3v = acc(x + h / 2 * k2x, t + h / 2, R); k3x = v + h / 2 * k2v; k4v = acc(x + h * k3x, t + h, R); k4x = v + h * k3v
        x = x + h / 6 * (k1x + 2 * k2x + 2 * k3x + k4x); v = v + h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v); t += h; ts.append(t); X.append(x); V.append(v)
    o = np.argsort(ts); return np.array(ts)[o], np.array(X)[o], np.array(V)[o]
def path(p, B, utc, obs, R):
    """tangent-plane offsets (arcsec) of each orbit (rows) at each time; obs = observer positions"""
    utc = np.asarray(utc, float); x, v = state(p, B); td = utc + UTC2TDB; parts = []
    lo, hi = min(td.min() - 1, T0 - 1), max(td.max() + 1, T0 + 1)
    a = integrate(x, v, lo, R); b = integrate(x, v, hi, R); ts = np.r_[a[0], b[0][1:]]; X = np.concatenate([a[1], b[1][1:]]); V = np.concatenate([a[2], b[2][1:]])
    k = np.clip(np.searchsorted(ts, td) - 1, 0, len(ts) - 2); out = np.zeros((len(x), len(td), 2))
    for j in range(len(td)):
        i = k[j]; h = ts[i + 1] - ts[i]; lt = 0.0
        for _ in range(3):
            s = ((td[j] - lt - ts[i]) / h); s = np.asarray(s).reshape(-1, 1)
            q = (2 * s**3 - 3 * s**2 + 1) * X[i] + (s**3 - 2 * s**2 + s) * h * V[i] + (-2 * s**3 + 3 * s**2) * X[i + 1] + (s**3 - s**2) * h * V[i + 1]
            d = q - obs[j]; lt = np.linalg.norm(d, axis=1) / C
        e = d @ B.T; out[:, j, 0] = e[:, 0] / e[:, 2] * AS; out[:, j, 1] = e[:, 1] / e[:, 2] * AS
    return out
def tan(ra, de, B):
    a, d = np.radians(ra), np.radians(de); e = np.c_[np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)] @ B.T; return np.c_[e[:, 0] / e[:, 2], e[:, 1] / e[:, 2]] * AS
def sky(xy, B):
    xy = np.asarray(xy) / AS; e = np.concatenate([xy, np.ones(xy.shape[:-1] + (1,))], -1) @ B; return np.degrees(np.arctan2(e[..., 1], e[..., 0])) % 360, np.degrees(np.arcsin(e[..., 2] / np.linalg.norm(e, axis=-1)))
STEP = np.array([1e-6, 1e-6, 1e-5, 1e-8, 1e-8, 1e-7])
def jac(p, B, utc, obs, R):
    P = np.r_[p + np.diag(STEP), p - np.diag(STEP)]; q = path(P, B, utc, obs, R); return np.moveaxis((q[:6] - q[6:]) / (2 * STEP[:, None, None]), 0, -1)
def fit(utc, xy, sig, obs, B, R, r0=40., it=12):
    """least squares with a weak bound-orbit prior on the velocities; returns p, covariance, chi2 of the positions, chi2 per position"""
    utc, xy, sig = map(np.asarray, (utc, xy, sig)); p = np.array([xy[:, 0].mean() / AS, xy[:, 1].mean() / AS, 1 / r0, 0, 0, 0.0])
    for n in range(it):
        ve = np.sqrt(2 * MTOT * p[2] ** 3); W = np.diag([0, 0, 0, 1, 1, 4]) / ve**2; J = jac(p, B, utc, obs, R) / sig[:, None, None]; r = (xy - path(p, B, utc, obs, R)[0]) / sig[:, None]
        A = J.reshape(-1, 6); N = A.T @ A + W; d = np.linalg.solve(N, A.T @ r.ravel() - W @ p); 
        if p[2] + d[2] <= 0.002: d *= (p[2] - 0.002) * 0.5 / -d[2]
        p = p + d
    r = (xy - path(p, B, utc, obs, R)[0]) / sig[:, None]; return p, np.linalg.inv(N), float((r**2).sum()), (r**2).sum(1)
def energy(p, B, R):
    x, v = state(p, B); return (v**2).sum(1) / 2 - MTOT / np.linalg.norm(x, axis=1)
def elements(p, B):
    """barycentric a (au), e, i (deg, ecliptic J2000), q"""
    x, v = state(p, B); r = np.linalg.norm(x, axis=1); a = 1 / (2 / r - (v**2).sum(1) / MTOT); h = np.cross(x, v); e = np.linalg.norm(np.cross(v, h) / MTOT - x / r[:, None], axis=1)
    ob = np.radians(84381.448 / 3600); n = np.c_[h[:, 0], np.cos(ob) * h[:, 1] + np.sin(ob) * h[:, 2], -np.sin(ob) * h[:, 1] + np.cos(ob) * h[:, 2]]; return a, e, np.degrees(np.arccos(n[:, 2] / np.linalg.norm(n, axis=1))), a * (1 - e)
