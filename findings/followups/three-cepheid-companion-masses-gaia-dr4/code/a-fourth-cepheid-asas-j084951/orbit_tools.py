"""Orbits from Gaia DR4 visits and from the lines in Gaia DR4 spectra.  numpy and scipy only.
Visits: one row per passage over the star; time in days from JD 2457936.0 (2017.5), scan angle from north through east."""
import csv, math
import numpy as np
from scipy.optimize import least_squares
def visits(f): return np.array([[float(x) for x in r] for r in list(csv.reader(open(f)))[1:]]).T
def anomaly(t, P, e, Tp):
    M = 2*np.pi*(((t - Tp)/P + .5) % 1 - .5); E = M + e*np.sin(M)
    for _ in range(40): E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    return np.cos(E) - e, math.sqrt(1 - e*e)*np.sin(E), E
def base(V): t, q, pf, y, s = V; T = t/365.25; return np.c_[np.sin(q), np.cos(q), T*np.sin(q), T*np.cos(q), pf]
def lsq(D, y): k = np.linalg.lstsq(D, y, rcond=None)[0]; r = y - D@k; return k, r
def straight(V): return float((lsq(base(V)/V[4][:, None], V[3]/V[4])[1]**2).sum())
def free(V, P0, e0, k=1.):
    """period, shape, date, size and tilt all free; returns chi2, P, e, Tp, size mas, tilt deg, parallax"""
    t, q, pf, y, s = V; s = s*k; B = base(V); sn, cs = np.sin(q), np.cos(q)
    def D(p): X, Y, _ = anomaly(t, p[0], p[1], p[2]*p[0]); return np.c_[B, X*cs, X*sn, Y*cs, Y*sn]/s[:, None]
    f = lambda p: lsq(D(p), y/s)[1]; st = sorted(((f([P0, e0, u])**2).sum(), u) for u in np.arange(0, 1, .02))[:2]
    r = min((least_squares(f, [P0, e0, u], x_scale=[P0*.01, .02, .01], bounds=([P0*.7, 0, -1], [P0*1.4, .95, 2])) for _, u in st), key=lambda r: r.cost)
    c = lsq(D(r.x), y/s)[0]; A, H, F, G = c[5:]; u = (A*A + H*H + F*F + G*G)/2; v = A*G - H*F; a = math.sqrt(u + math.sqrt(max(u*u - v*v, 0)))
    return 2*r.cost, r.x[0], r.x[1], r.x[2]*r.x[0], a, math.degrees(math.acos(max(-1, min(1, v/a/a)))), c[4]
def free_errors(V, P0, e0, n=60):
    """best free orbit, and the spread of n made-up data sets with the same scatter"""
    b = free(V, P0, e0); t, q, pf, y, s = V; X, Y, _ = anomaly(t, b[1], b[2], b[3]); D = np.c_[base(V), X*np.cos(q), X*np.sin(q), Y*np.cos(q), Y*np.sin(q)]; m = D@lsq(D/s[:, None], y/s)[0]
    sc = max(1., math.sqrt(b[0]/(len(t) - 12))); g = np.random.default_rng(1); O = np.array([free(np.array([t, q, pf, m + g.normal(0, s*sc), s]), b[1], b[2]) for _ in range(n)]); O[:, 3] = (O[:, 3] - b[3] + b[1]/2) % b[1]; return b, O.std(0)
def held(V, P, e, w, Tp, tilts, k=1., nodes=np.arange(0, 180, 2.)):
    """period, shape, direction and date held; tilt, node and size free.  Returns chi2 for each tilt, and the best size"""
    t, q, pf, y, s = V; s = s*k; w = math.radians(w); X, Y, _ = anomaly(t, P, e, Tp); sn, cs = np.sin(q), np.cos(q); Q = np.linalg.qr(base(V)/s[:, None])[0]; r = y/s - Q@(Q.T@(y/s))
    ci, O = np.meshgrid(np.cos(np.radians(tilts)), np.radians(nodes), indexing='ij'); cO, sO, cw, sw = np.cos(O), np.sin(O), math.cos(w), math.sin(w)
    H = (cw*cO - sw*sO*ci)[..., None]*(X*cs) + (cw*sO + sw*cO*ci)[..., None]*(X*sn) + (-sw*cO - cw*sO*ci)[..., None]*(Y*cs) + (-sw*sO + cw*cO*ci)[..., None]*(Y*sn)
    C = (H/s).reshape(-1, len(t)).T; C = C - Q@(Q.T@C); n = (C*C).sum(0); a = C.T@r/n; c = (r@r - a*a*n).reshape(ci.shape); j = np.unravel_index(c.argmin(), c.shape); return c.min(1), abs(a.reshape(ci.shape)[j]), n.reshape(ci.shape)[j]**-.5
def span(tilts, c, rise): d = np.asarray(tilts)[c - c.min() < rise]; return d[0], d[-1]
def with_speeds(V, S, tilts, k=1.):
    """period, shape, direction (S: P, err, e, err, w, err) held within their published errors; date free.  chi2 for each tilt, best parameters"""
    t, q, pf, y, s = V; s = s*k; P, eP, e, ee, w, ew = S; B = base(V); sn, cs = np.sin(q), np.cos(q); w = math.radians(w); ew = math.radians(ew)
    def D(z, ci):
        X, Y, _ = anomaly(t, P + z[0]*eP, z[1], z[2]*P); cO, sO, cw, sw = math.cos(z[3]), math.sin(z[3]), math.cos(z[4]), math.sin(z[4])
        return np.c_[B, (cw*cO - sw*sO*ci)*X*cs + (cw*sO + sw*cO*ci)*X*sn + (-sw*cO - cw*sO*ci)*Y*cs + (-sw*sO + cw*cO*ci)*Y*sn]/s[:, None]
    fun = lambda z, ci: np.r_[lsq(D(z, ci), y/s)[1], z[0], (z[1] - e)/ee, (z[4] - w)/ew]
    go = lambda i, st: min((least_squares(fun, z, args=(math.cos(math.radians(i)),), x_scale=[1, ee, .02, .2, ew], bounds=([-9, 0, -2, -20, w - 3], [9, .95, 3, 20, w + 3]), max_nfev=40) for z in st), key=lambda r: r.cost)
    tilts = np.asarray(tilts, float); mid = len(tilts)//2; ci = math.cos(math.radians(tilts[mid])); st = sorted(([0, e, f, O, w] for f in np.arange(0, 1, .1) for O in np.arange(0, 6.3, .5)), key=lambda z: (fun(z, ci)**2).sum())[:4]
    R = {mid: go(tilts[mid], st)}
    for j in list(range(mid + 1, len(tilts))) + list(range(mid - 1, -1, -1)): R[j] = go(tilts[j], [R[j - 1 if j > mid else j + 1].x])
    c = np.array([2*R[j].cost for j in range(len(tilts))]); z = R[int(c.argmin())].x; k_ = lsq(D(z, math.cos(math.radians(tilts[c.argmin()]))), y/s)[0]
    return c, dict(P=P + z[0]*eP, e=z[1], Tp=z[2]*P, node=z[3], w=math.degrees(z[4]), size=abs(k_[5]), parallax=k_[4], model=(D(z, math.cos(math.radians(tilts[c.argmin()])))@k_)*s)
def companion(a1, P, m1):
    """mass whose pull gives the star (m1 suns) an orbit of a1 au in P days"""
    f = np.asarray(a1, float)**3/(P/365.25)**2; x = 1. + 0*f
    for _ in range(300): x = (f*(m1 + x)**2)**(1/3)
    return x
# absolute G magnitude of an ordinary (main-sequence) star by mass in suns: E. Mamajek's table, version 2022.04.16
TAB = np.array([(2.18, 1.00), (1.98, 1.345), (1.93, 1.92), (1.83, 2.09), (1.81, 2.27), (1.61, 2.51), (1.46, 2.89), (1.38, 3.10), (1.25, 3.56), (1.18, 3.90), (1.08, 4.195), (1.03, 4.462), (0.99, 4.703), (0.98, 4.801), (0.95, 5.006), (0.90, 5.34), (0.86, 5.65), (0.78, 6.20), (0.70, 6.83), (0.64, 7.57), (0.59, 8.03), (0.54, 8.44), (0.47, 8.98), (0.40, 9.67)])[::-1]
def abs_g(m): return np.interp(m, TAB[:, 0], TAB[:, 1])
class Lines:
    """Shift-and-add test: how much better do all spectra agree if the lines move by a given pattern of speeds?"""
    C = 299792.458
    def __init__(self, f):
        R = list(csv.reader(open(f))); self.t = np.array([float(x) for x in R[0][1:]]); n = len(self.t)//2; self.t = self.t[:n]; A = np.array([[float(x or 'nan') for x in r] for r in R[1:]]); lam = np.log(A[:, 0]); G = np.arange(math.log(846.8), math.log(869.4), 4/self.C); self.V = np.arange(-240, 241, 4.); Y, I = [], []
        for j in range(n):
            z, s = A[:, 1 + j], A[:, 1 + n + j]; m = np.isfinite(z) & np.isfinite(s) & (s > 0); yb, ib = np.interp(G, lam[m], z[m]), np.interp(G, lam[m], s[m]**-2.); st = 4/(np.median(np.diff(lam))*self.C)
            Y.append([np.interp(G + v/self.C, G, yb*ib)*st for v in self.V]); I.append([np.interp(G + v/self.C, G, ib)*st for v in self.V])
        self.Y, self.I, self.n = np.array(Y), np.array(I), np.arange(n); K = np.exp(-.5*(np.arange(-8, 9)*.4)**2); self.K = K/K.sum(); self.all = np.ones(n, bool)
    def score(self, v, m=None):
        m = self.all if m is None else m; j = np.clip(np.rint((v + 240)/4).astype(int), 0, len(self.V) - 1); a, b = self.Y[self.n[m], j[m]].sum(0), self.I[self.n[m], j[m]].sum(0); s = np.convolve(a/b, self.K, 'same'); return float((2*s*a - s*s*b).sum())
    def wave(self, P, e, w, Tp):
        _, _, E = anomaly(self.t, P, e, Tp); nu = 2*np.arctan2(math.sqrt(1 + e)*np.sin(E/2), math.sqrt(1 - e)*np.cos(E/2)); return np.cos(nu + math.radians(w)) + e*math.cos(math.radians(w))
    def swings(self, o, K): z = self.score(0*o); return np.array([self.score(k*o) - z for k in K])
