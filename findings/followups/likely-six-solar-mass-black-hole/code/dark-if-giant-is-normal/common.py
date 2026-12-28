"""Shared functions: orbit model, position fit, spectra and their noise model."""
import csv, json, os
for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[k] = "1"      # same rounding on every run
import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import least_squares, minimize
HERE = os.path.dirname(os.path.abspath(__file__)); YR = 365.25; C = 299792.458
BIAS = 0.04635            # mas, minus Gaia's tentative_parallax_bias for this star
KMS = 29.7847             # km/s of a 1 au, 1 yr circular orbit
path = lambda f: os.path.join(HERE, f)
def table(f): return np.genfromtxt(path(f), delimiter=",", names=True, dtype=None, encoding="utf-8")
def save(f, d): json.dump(d, open(path(f), "w"), indent=1); print("wrote", f)
def rnd(x, n=2): return [round(float(v), n) for v in np.atleast_1d(x)]

# ---------------------------------------------------------------- orbit
def kepler(M, e):
    M = (np.asarray(M) + np.pi) % (2 * np.pi) - np.pi; E = M + e * np.sin(M) + .5 * e * e * np.sin(2 * M)
    for _ in range(25): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return E
def speed_shape(t, P, e, w, tp):
    """cos(nu + w) + e cos(w); multiply by the swing K to get the star's speed."""
    P, e, w, tp = [np.asarray(v, float)[..., None] for v in (P, e, w, tp)]
    E = kepler(2 * np.pi * (t - tp) / P, e); nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    return np.cos(nu + w) + e * np.cos(w)
def mass_from_x(x, m1, f=0.):
    """Companion mass with (M2/(M1+M2) - f) (M1+M2)^(1/3) = x; f is the companion's share of the light."""
    g = np.geomspace(.05, 500, 4000); x = np.atleast_1d(x); m1 = np.broadcast_to(m1, x.shape); out = np.full(x.shape, np.nan)
    for k in range(0, len(x), 2000):
        y = (g / (m1[k:k + 2000, None] + g) - f) * (m1[k:k + 2000, None] + g) ** (1 / 3); ok = y >= x[k:k + 2000, None]
        i = ok.argmax(1); v = g[i]; v[~ok.any(1)] = np.nan; out[k:k + 2000] = v
    return out

class Positions:
    """Gaia along-scan positions, one value per pass; place and motion are always fitted freely."""
    def __init__(self, scale=1., drop=()):
        d = table("gaia_passes.csv"); keep = np.setdiff1d(np.arange(len(d)), drop); d = d[keep]
        self.t = d["days_from_20175"]; psi = np.radians(d["scan_angle_deg"]); self.s, self.c = np.sin(psi), np.cos(psi)
        self.pf = d["parallax_factor"]; self.y = d["position_mas"]; self.sig = d["error_mas"] * scale; self.n = len(d)
        T = self.t / YR; self.base = np.c_[self.s, self.c, self.s * T, self.c * T]; self.Q = np.linalg.qr(self.base / self.sig[:, None])[0]
    def project(self, r): return r - (r @ self.Q) @ self.Q.T
    def straight(self):
        A = np.c_[self.base, self.pf] / self.sig[:, None]; x = np.linalg.lstsq(A, self.y / self.sig, rcond=None)[0]; r = self.y / self.sig - A @ x
        return float(r @ r), float(x[4]), r
    def orbit_columns(self, P, e, tp):
        E = kepler(2 * np.pi * (self.t - tp) / P, e); X, Y = np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)
        return np.c_[self.c * X, self.s * X, self.c * Y, self.s * Y]
    def fit(self, P=148.7, starts=None):
        """Best orbit: least squares in P, e, time; the rest is linear."""
        def res(q, full=False):
            e = min(np.hypot(q[1], q[2]), .97); tp = (q[3] - np.arctan2(q[2], q[1])) / (2 * np.pi) * q[0]
            A = np.c_[self.base, self.pf, self.orbit_columns(q[0], e, tp)] / self.sig[:, None]; x = np.linalg.lstsq(A, self.y / self.sig, rcond=None)[0]
            r = self.y / self.sig - A @ x; return (r, x, e, tp) if full else r
        best = min((least_squares(res, [P, .4 * np.cos(a), .4 * np.sin(a), l], x_scale=[1, .1, .1, .3]) for a in (0, 1.6, 3.1, 4.7) for l in (0, 1.6, 3.1, 4.7)), key=lambda r: r.cost)
        r, x, e, tp = res(best.x, True); A, B, F, G = x[5:]; u = (A * A + B * B + F * F + G * G) / 2; v = A * G - B * F
        a0 = np.sqrt(u + np.sqrt(max(u * u - v * v, 0))); s1, s2 = np.arctan2(B - F, A + G), np.arctan2(-B - F, A - G); P = best.x[0]
        w, O = (s1 + s2) / 2, (s1 - s2) / 2
        d = dict(chi2=2 * best.cost, P=P, e=e, tp=tp % P, a0=a0, inc=float(np.degrees(np.arccos(v / a0 ** 2))), w=float(np.degrees(w)) % 360, node=float(np.degrees(O)) % 360, plx=x[4])
        if d["w"] > 180: d["w"] -= 180; d["node"] = (d["node"] + 180) % 360
        d["x"] = a0 / (x[4] + BIAS) / (P / YR) ** (2 / 3)            # (au, yr): equals M2 / (M1+M2)^(2/3) for a dark companion
        return {k: float(v) for k, v in d.items()}
    def lnlike(self, q):
        """q columns: P, e cos w, e sin w, mean longitude, cos i, node, raw parallax, ln x. Vectorised."""
        P, h, k, l, ci, O, plx, lx = q.T; e = np.clip(np.hypot(h, k), 1e-6, .95); w = np.arctan2(k, h); tp = (l - w) / (2 * np.pi) * P
        bad = (np.hypot(h, k) > .95) | (abs(ci) > 1) | (plx + BIAS < .1) | (P < 120) | (P > 180) | (abs(lx) > 3); ci = np.clip(ci, -1, 1)
        E = kepler(2 * np.pi * (self.t[None] - tp[:, None]) / P[:, None], e[:, None]); X = np.cos(E) - e[:, None]; Y = np.sqrt(1 - e * e)[:, None] * np.sin(E)
        a = np.maximum(plx + BIAS, .05) * np.exp(np.clip(lx, -4, 4)) * (P / YR) ** (2 / 3); cw, sw, cO, sO = np.cos(w), np.sin(w), np.cos(O), np.sin(O)
        A, B, F, G = a * (cw * cO - sw * sO * ci), a * (cw * sO + sw * cO * ci), a * (-sw * cO - cw * sO * ci), a * (-sw * sO + cw * cO * ci)
        o = self.c * (A[:, None] * X + F[:, None] * Y) + self.s * (B[:, None] * X + G[:, None] * Y)
        r = self.project((self.y - plx[:, None] * self.pf - o) / self.sig); L = -.5 * (r * r).sum(1) - np.log(e)
        return np.where(bad | ~np.isfinite(L), -np.inf, L)
    def sample(self, best, n=24000, walkers=160, seed=1):
        """Affine-invariant sampler; flat priors in P, e, angles, cos i, parallax and ln x."""
        rng = np.random.default_rng(seed); best = {k: round(v, 3) for k, v in best.items()}; w = np.radians(best["w"])
        c = np.array([best["P"], best["e"] * np.cos(w), best["e"] * np.sin(w), 2 * np.pi * best["tp"] / best["P"] + w, np.cos(np.radians(best["inc"])), np.radians(best["node"]), best["plx"], np.log(best["x"])])
        W = c + rng.normal(size=(walkers, 8)) * [.05, .02, .02, .02, .02, .02, .01, .03]; L = self.lnlike(W); out = []
        for it in range(n):
            for half in (0, 1):
                I, J = np.arange(half, walkers, 2), np.arange(1 - half, walkers, 2)
                if it % 4 == 0:
                    a, b = rng.choice(J, (2, len(I))); Y = W[I] + (1. if it % 40 == 0 else .6) * (W[a] - W[b]) + rng.normal(size=(len(I), 8)) * 1e-5; lz = 0
                else:
                    z = (rng.random(len(I)) + 1) ** 2 / 2; Y = W[J[rng.integers(0, len(J), len(I))]]; Y = Y + z[:, None] * (W[I] - Y); lz = 7 * np.log(z)
                LY = self.lnlike(Y); ok = np.log(rng.random(len(I))) < LY - L[I] + lz; W[I[ok]] = Y[ok]; L[I[ok]] = LY[ok]
            if it >= n // 4 and it % 20 == 0: out.append(W.copy())
        return np.concatenate(out)

def unpack(S):
    """Samples -> dict with P, e, w, tp, x and the swing K of a dark companion's partner."""
    P, h, k, l, ci, O, plx, lx = S.T; e = np.hypot(h, k); w = np.arctan2(k, h); x = np.exp(lx)
    return dict(P=P, e=e, w=w, tp=(l - w) / (2 * np.pi) * P, x=x, plx=plx + BIAS, ci=ci, K=KMS * x * (P / YR) ** (-1 / 3) * np.sqrt(1 - ci ** 2) / np.sqrt(1 - e ** 2))

# ---------------------------------------------------------------- spectra
WL = 846 + .025 * np.arange(961)
half = lambda a: .5 * (a[..., 5:959:2] + a[..., 6:960:2])          # average pixels in pairs, drop the first five
WB = half(WL); NB = len(WB); DAMAGED = [2, 26]                      # spectra s3 and s27: wrong background
VG = np.arange(-420., 421., 6.)

class Spectra:
    def __init__(self):
        load = lambda f: np.genfromtxt(path(f), delimiter=",", skip_header=1)[:, 1:].T
        F, E = load("spectra_flux.csv"), load("spectra_error.csv"); bad = ~np.isfinite(F) | ~np.isfinite(E)
        F, E = np.where(bad, 1., F), np.where(bad, 30., E); self.F = half(F); self.V = (E[:, 5:959:2] ** 2 + E[:, 6:960:2] ** 2) / 4
        d = table("spectra_times.csv"); self.t = d["days_from_20175"]; self.deblended = d["ccds_deblended"] > 0; self.n = len(F)
        x = (WB - 846) / 24; self.back = {3: np.c_[np.ones(NB), x, x * x], 24: np.cos(np.pi * np.arange(24) * x[:, None])}
        self.good = np.setdiff1d(np.arange(self.n), DAMAGED)
    def fit_noise(self, model):
        """Per spectrum: scaled quoted errors + smooth ripples (Gaussian process); found by maximum likelihood given a first line model."""
        d2 = (WB[:, None] - WB[None]) ** 2; self.L = np.empty((self.n, NB, NB)); self.LI = np.empty_like(self.L); B = self.back[3]; self.par = []
        for i in range(self.n):
            y0 = self.F[i] - model[i]
            def nl(p, ret=False):
                s, a, l = np.exp(p); K = a * a * np.exp(-.5 * d2 / l ** 2); K[np.diag_indices(NB)] += s * s * self.V[i]; Lc = cholesky(K, lower=True, check_finite=False)
                if ret: return Lc
                Aw = solve_triangular(Lc, B, lower=True); yw = solve_triangular(Lc, y0, lower=True); r = yw - Aw @ np.linalg.lstsq(Aw, yw, rcond=None)[0]
                return .5 * r @ r + np.log(np.diag(Lc)).sum() + (p[1] + 2.5) ** 2 / 8 + .5 * ((p[2] + 1.2) / .5) ** 2
            m = min((minimize(nl, [0, a, -1.2], method="Nelder-Mead", options=dict(xatol=.02, fatol=.02, maxiter=120)) for a in (-3., -1.2)), key=lambda r: r.fun)
            self.L[i] = nl(m.x, True); self.LI[i] = solve_triangular(self.L[i], np.eye(NB), lower=True); self.par.append(np.exp(m.x))
        self.FW = np.einsum("eij,ej->ei", self.LI, self.F); self.Q = {k: [np.linalg.qr(self.LI[i] @ B)[0] for i in range(self.n)] for k, B in self.back.items()}
    def white(self, T, nb):
        """Whiten model(s) T [spectrum, ..., pixel] and remove the smooth background terms."""
        out = np.empty(T.shape)
        for i in range(self.n): r = T[i] @ self.LI[i].T; out[i] = r - (r @ self.Q[nb][i]) @ self.Q[nb][i].T
        return out
    def curves(self, line, nb, flux=None):
        """chi2 of every spectrum for a line spectrum line(v) at each speed in VG."""
        T = np.array([line(v) for v in VG]); out = np.empty((self.n, len(VG))); F = self.F if flux is None else flux
        for i in range(self.n):
            r = (F[i] - T) @ self.LI[i].T; r -= (r @ self.Q[nb][i]) @ self.Q[nb][i].T; out[i] = (r * r).sum(1)
        return out

def star_line(y): return lambda v: np.interp(WB / (1 + v / C), WL, y)
def at_speed(curve, v):
    """Interpolate chi2 curves [spectrum, speed grid] at speeds v [..., spectrum]; returns the sum over spectra."""
    u = np.clip((v - VG[0]) / 6., 0, len(VG) - 1.001); i = u.astype(int); f = u - i; k = np.arange(curve.shape[0]); return (curve[k, i] * (1 - f) + curve[k, i + 1] * f).sum(-1)
GAM = np.arange(-60., 61., 5.); KG = np.arange(-160., 161., 4.)
def swing(curve, shape):
    """Best swing K, its curvature error, the gain over K = 0 and gamma."""
    c = np.array([at_speed(curve, g + KG[:, None] * shape) for g in GAM]); a = np.unravel_index(c.argmin(), c.shape); p = c.min(0); j = np.clip(a[1], 3, len(KG) - 4)
    q = np.polyfit(KG[j - 3:j + 4], p[j - 3:j + 4], 2); return float(-q[1] / 2 / q[0]), float(max(q[0], 1e-9) ** -.5), float(p[len(KG) // 2] - p.min()), float(GAM[a[0]])
def spectra_weight(curve, K, shape, noise=1.5):
    """ln likelihood of the spectra for each orbit sample, averaged over the common speed."""
    a = np.array([-.5 * at_speed(curve, g + K[:, None] * shape) / noise for g in GAM]); m = a.max(0); return m + np.log(np.exp(a - m).mean(0))
def quant(v, w=None, q=(.15, 2.5, 16, 50, 84, 97.5, 99.85)):
    v = np.asarray(v); w = np.ones(len(v)) if w is None else w; o = np.argsort(v); c = np.cumsum(w[o]); return v[o][np.minimum(np.searchsorted(c, np.array(q) / 100 * c[-1]), len(v) - 1)]
