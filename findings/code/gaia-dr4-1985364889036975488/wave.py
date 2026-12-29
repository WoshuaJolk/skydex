"""Shared by measure.py and steady_waves.py: reads the light curves and fits one wave of fixed rhythm (13.1617 per day). Sizes are half-sizes; the phase is the moment of
least light, in cycles after BJD(TDB) 2457389.0."""
import os, numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)) + '/'; F0, ZERO, TAU = 13.1617, 2457389.0, 2*np.pi
def year(t): return 2016 + (np.asarray(t) - 2457389)/365.25
def gaia():
    d = pd.read_csv(H + 'gaia.csv'); d = d[d.good == 1]; t, m = d.bjd_tdb.values, d.G.values
    return t, m, np.hypot(d.G_err.values, .0017)      # 0.0017 mag: visit-to-visit scatter of steady stars beyond the formal errors
def visits(d, clip=4.):
    """ASAS-SN: brightness of each camera against its own median, wild points out, the two or three exposures of one visit averaged"""
    o = []
    for c, k in d.groupby('camera'):
        k = k.sort_values('bjd_tdb'); f0 = k.flux_mJy.median(); y = (-2.5*np.log10(np.clip(k.flux_mJy/f0, .2, 5))).values; e = 1.0857*k.err_mJy.values/f0; t = k.bjd_tdb.values
        for _ in range(3): z = (y - np.median(y))/e; g = abs(z) < clip*1.4826*np.median(abs(z)); t, y, e = t[g], y[g], e[g]
        v = np.r_[0, np.cumsum(np.diff(t) > .01)]; w = 1/e**2; W = np.bincount(v, w); o.append(pd.DataFrame(dict(t=np.bincount(v, w*t)/W, y=np.bincount(v, w*y)/W, e=np.sqrt(1/W), camera=c)))
    return pd.concat(o).sort_values('t').reset_index(drop=True)
def columns(t, f=F0): a = TAU*f*(t - ZERO); return np.c_[np.cos(a), np.sin(a)]
def fit(t, y, e, other=None, f=F0, smear=1.):
    """weighted least squares: wave + other columns (default: one constant); errors grow if the points scatter more than e"""
    M = np.c_[columns(t, f)*smear, np.ones(len(t)) if other is None else other]; Q = np.linalg.inv((M/e[:, None]).T@(M/e[:, None])); p = Q@(M/e[:, None]).T@(y/e); r = (y - M@p)/e
    q = max(1, r@r/(len(t) - M.shape[1])); return p[:2], Q[:2, :2]*q, r*e, p[2:]
def size(p, C):
    A = np.hypot(*p); u = p/A; return A, np.sqrt(u@C@u), np.arctan2(p[1], p[0])/TAU % 1, np.sqrt(u[::-1]*[-1, 1]@C@(u[::-1]*[-1, 1]))/A/TAU
def limit(p, C):
    """half-size that is larger than the true one with 95% probability, if all sizes and phases were equally likely before"""
    A = np.linspace(0, np.hypot(*p) + 9*np.sqrt(np.trace(C)), 3000); th = np.linspace(0, TAU, 180, endpoint=False); I = np.linalg.inv(C); a, b = A[:, None]*np.cos(th) - p[0], A[:, None]*np.sin(th) - p[1]
    L = np.exp(-.5*(I[0, 0]*a**2 + 2*I[0, 1]*a*b + I[1, 1]*b**2)).sum(1); return A[np.searchsorted(np.cumsum(L)/L.sum(), .95)]
def blocks(t, days=.7):
    """TESS: one straight line in every 0.7 days takes out slow changes"""
    b = np.zeros(len(t), int)
    for i in range(1, len(t)): b[i] = b[i - 1] + (t[i] - t[i - 1] > .15 or t[i] - t[np.argmax(b == b[i - 1])] > days)
    n = np.bincount(b); k = n[b] >= 6; b = np.unique(b[k], return_inverse=True)[1]; o = np.eye(b.max() + 1)[b]; tc = (o.T@t[k])/o.sum(0); return k, np.c_[o, o*(t[k] - tc[b])[:, None]]
def tess(s, d):
    d = d[d.sector == s]; t, y, n, ex = d.bjd_tdb.values, -1.0857*d.flux_of_expected.values, d.frames.values, d.exposure_s.iloc[0]; k, B = blocks(t); t, y, e = t[k], y[k], 1/np.sqrt(n[k]/n.max())
    for _ in range(3):
        r = fit(t, y, e*1e-3, B)[2]/e; sd = 1.4826*np.median(abs(r)); g = abs(r) < 4*sd; t, y, e, B = t[g], y[g], e[g], B[g]; B = B[:, abs(B).sum(0) > 0]
    return t, y, e*sd, B, np.sinc(F0*ex/86400)
def tess_wave(s, d):
    """size, error from the same fit at 60 other rhythms 0.25 to 1.6 per day away"""
    t, y, e, B, sm = tess(s, d); p, C, r, _ = fit(t, y, e, B, smear=sm); o = [fit(t, y, e, B, F0 + x, sm)[0] for x in np.r_[np.linspace(-1.6, -.25, 30), np.linspace(.25, 1.6, 30)]]
    return p, max(C[0, 0]/2 + C[1, 1]/2, np.mean(np.square(o)))*np.eye(2), t
