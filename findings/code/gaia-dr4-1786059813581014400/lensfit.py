"""Point-lens models for one Gaia light curve plus three DECam differences. Needs numpy, scipy, astropy.
Time is in days since 2010-01-01 (barycentric), light in units of the quiet G light."""
import csv, os, numpy as np
from astropy.coordinates import get_body_barycentric_posvel
from astropy.time import Time
import astropy.units as U
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__))
RA, DEC, TREF, QUIET = np.radians(322.4691816), np.radians(18.4270558), 2641.0, 19.207
rows = lambda f: list(csv.DictReader(open(os.path.join(HERE, f))))
num = lambda R, k: np.array([float(r[k] or "nan") for r in R])
G = rows("gaia.csv"); T = num(G, "day"); F = 10 ** (-.4 * (num(G, "g") - QUIET))
E = F * np.hypot(1.11 * num(G, "eg") / 1.0857, .003)          # Gaia's error x 1.11 and 0.3 per cent, see README.md
D = rows("decam.csv"); DV, DE = num(D, "change_mag"), num(D, "error_mag")
TD = np.concatenate([[float(r["mjd"]), float(r["quiet_mjd_1"]), float(r["quiet_mjd_2"])] for r in D]) - 55197.
TA = np.r_[T, TD]; N = len(T)
RATIO = {"g": (1.35, .05), "r": (1.13, .04), "z": (.60, .03)}   # share of the lensed star in a band / its share in G, from its colour (BP-RP 0.76)
R0, RS = np.array([RATIO[r["band"]] for r in D]).T

def sun(t):
    """Sun seen from Gaia (1.01 x Earth), in au towards north and east, minus its straight-line motion at TREF"""
    def pos(d):
        d = Time(55197. + np.atleast_1d(d), format="mjd", scale="tcb")
        p = [get_body_barycentric_posvel(b, d)[0].xyz.to_value(U.au) for b in ("sun", "earth")]
        return 1.01 * (p[0] - p[1])
    a = pos([TREF - 1, TREF, TREF + 1]); v = (a[:, 2] - a[:, 0]) / 2
    s = pos(t) - a[:, 1:2] - v[:, None] * (np.atleast_1d(t) - TREF)
    n = np.array([-np.sin(DEC) * np.cos(RA), -np.sin(DEC) * np.sin(RA), np.cos(DEC)]); e = np.array([-np.sin(RA), np.cos(RA), 0])
    return n @ s, e @ s
SN, SE = sun(TA)
gain = lambda u2: (u2 + 2) / np.sqrt(u2 * (u2 + 4)) - 1        # extra light of a lensed star

def lens(p, sn=None, se=None, t=None):
    """p = t0, u0, ln tE [, piN, piE]"""
    sn, se, t = (SN, SE, TA) if t is None else (sn, se, t)
    x = (t - p[0]) / np.exp(p[2]); y = p[1] * np.ones_like(t)
    if len(p) > 3: x = x + p[3] * sn + p[4] * se; y = y + p[4] * sn - p[3] * se
    return gain(x * x + y * y)
def two(p, t=None):
    """two lensed stars, no Earth: t1, u1, ln tE, t2, u2, ln(light ratio) [, ln tE of the second]"""
    t = TA if t is None else t; q = np.exp(p[5]); a = lambda t0, u0, l: gain(((t - t0) / np.exp(l)) ** 2 + u0 ** 2)
    return (a(*p[:3]) + q * a(p[3], p[4], p[6] if len(p) > 6 else p[2])) / (1 + q)
def pair(p, t=None):
    """a lens of two bodies, no Earth: t0, u0, ln tE, ln s, ln q, angle"""
    t = TA if t is None else t; s, q = np.exp(p[3]), np.exp(p[4]); m1, m2 = 1 / (1 + q), q / (1 + q); ca, sa = np.cos(p[5]), np.sin(p[5])
    x = (t - p[0]) / np.exp(p[2]); w = (x * ca - p[1] * sa) + 1j * (x * sa + p[1] * ca); wc = w.conj(); z1, z2 = -m2 * s + 0j, m1 * s + 0j
    # lens equation w = z - m1/(zc-z1) - m2/(zc-z2): conjugate put in, cleared of fractions -> fifth-order polynomial, found by interpolation at six points
    k = np.exp(2j * np.pi * np.arange(6) / 6) * 1.7
    def poly(z):
        a, b = z - z1, z - z2; num_ = m1 * b + m2 * a; A = (wc[:, None] - z1) * a * b + num_; B = (wc[:, None] - z2) * a * b + num_   # zc - z1, zc - z2 times ab
        return (z - w[:, None]) * A * B - (m1 * B + m2 * A) * a * b
    c = np.fft.fft(poly(k[None, :]), axis=1) / 6 / 1.7 ** np.arange(6)     # coefficients, lowest first
    M = np.zeros((len(t), 5, 5), complex); M[:, 1:, :-1] = np.eye(4); M[:, :, -1] = -c[:, :5] / c[:, 5:6]; z = np.linalg.eigvals(M)
    zc = z.conj(); real = abs(z - m1 / (zc - z1) - m2 / (zc - z2) - w[:, None]) < 1e-4
    J = 1 - abs(m1 / (zc - z1) ** 2 + m2 / (zc - z2) ** 2) ** 2
    return np.where(real, 1 / np.maximum(abs(J), 1e-9), 0).sum(1) - 1

def fluxes(S, F=None):
    """quiet light and light of the lensed star for a given curve; the lensed star is at most 1.02 of the quiet light"""
    F = globals()["F"] if F is None else F; w = 1 / E ** 2; ms, mf = (w * S).sum() / w.sum(), (w * F).sum() / w.sum()
    h = max((w * (S - ms) * (F - mf)).sum() / (w * (S - ms) ** 2).sum(), 0); b = mf - h * ms
    if h > 1.02 * b: g = 1 + 1.02 * S; b = (w * g * F).sum() / (w * g * g).sum(); h = 1.02 * b
    return b, h
def decam(S, share, ratio=R0):
    """change in magnitudes against the two quiet images for each DECam point"""
    x = 1 + np.clip(share * ratio, 0, 1)[:, None] * S.reshape(-1, 3); return -2.5 * np.log10(x[:, 0] / x[:, 1:].mean(1))
def resid(S, use=True, F=None, DV=None):
    F = globals()["F"] if F is None else F; DV = globals()["DV"] if DV is None else DV
    b, h = fluxes(S[:N], F); r = (F - b - h * S[:N]) / E
    if not use: return r
    d = decam(S[N:], h / b); slope = (decam(S[N:], h / b, R0 + .01) - decam(S[N:], h / b, R0 - .01)) / .02
    return np.r_[r, (DV - d) / np.hypot(DE, slope * RS)]
BOX = {"lens": ([2440, -2, 2, -3, -3], [2840, 2, 7, 3, 3], [10, .1, .2, .1, .1]),
       "two": ([2540, 0, 1.6, 2140, 0, -9, 1.6], [2740, 3, 7.3, 3140, 3, 9, 7.3], [5, .1, .2, 15, .1, .4, .2]),
       "pair": ([2140, -4, 2, -1.6, -7, -4], [3140, 4, 7, 2.3, 7, 10], [15, .1, .2, .1, .4, .2])}
def draw(kind, n, m, rg):
    u = lambda a, b: rg.uniform(a, b, m)
    X = {"lens": [u(2561, 2721), u(-1, 1), u(3.3, 6), u(-1, 1), u(-1, 1)], "two": [u(2621, 2661), u(.02, .8), u(2.5, 6), u(2320, 2790), u(.02, 1.3), u(-4, 4), u(2.5, 6)],
         "pair": [u(2340, 2840), u(-1.2, 1.2), u(3.5, 6), u(-1.2, 1.6), u(-3.5, 3.5), u(0, 2 * np.pi)]}[kind]
    return np.array(X[:n]).T
def fit(model, kind, n, use=True, tries=6000, top=20, seed=1, extra=(), **kw):
    """n = how many shape numbers. Random starts, the best and mutually different ones are refined. Returns numbers and chi2"""
    lo, hi, sc = (np.array(b[:n], float) for b in BOX[kind]); X = draw(kind, n, tries, np.random.default_rng(seed)); f = lambda p: resid(model(p), use, **kw)
    c = np.array([(18 * (np.sqrt(1 + (f(x) / 3) ** 2) - 1)).sum() for x in X]); S = [np.array(x[:n]) for x in extra]
    for i in np.argsort(c):
        if len(S) >= top + len(extra): break
        if not any((abs(X[i] - s) < 1.3 * sc).all() for s in S): S.append(X[i])
    best = None
    for s in S:
        try: k = least_squares(f, np.clip(s, lo + 1e-6, hi - 1e-6), bounds=(lo, hi), x_scale=sc, max_nfev=200)
        except (ValueError, np.linalg.LinAlgError): continue
        if best is None or k.cost < best.cost: best = k
    return best.x, 2 * best.cost
