#!/usr/bin/env python3
"""Checks the dark companion of Gaia DR4 2191868389796910336: is the motion real, what kind of star is it, how heavy is the companion?

    python3 audit.py        (numpy and scipy; several minutes; writes signal.json, star.json, mass.json and chart.csv)

Masses are in Suns, angles and parallaxes in milliarcseconds (mas), periods in years. Seeds are fixed.
Used from the entry, not measured again: ground_positions.csv (2MASS, Pan-STARRS1, ZTF) with its shared errors.
"""
import os
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(name, "1")
import csv, json, math
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
GROUND = os.path.join(HERE, "..", "..", "..", "..", "code", "gaia-dr4-2191868389796910336-dark-companion", "ground_positions.csv")
T0, G = 2017.5, 17.9082
ZERO = -0.051817      # Gaia's own tentative parallax offset for this star
SHIFT, SHARED = 0.09, 0.2  # July 2014: offset and shared error, from the neighbours (the blind checks used 0.16)
PERCENT = (0.00135, 0.025, 0.16, 0.5, 0.84, 0.975)
COLOURS, COLOUR_ERRORS = np.array([1.1277, 0.5975, 0.3361, 0.2480]), np.array([0.0108, 0.0055, 0.0029, 0.0061, 0.0072])  # g-r r-i i-z z-y; g r i z y


def table(name):
    return list(csv.DictReader(open(name if os.path.isabs(name) else os.path.join(HERE, name))))


def column(rows, name):
    return np.array([float(r[name]) if r[name] != "" else np.nan for r in rows])


def rounded(x, n=2):
    if isinstance(x, dict):
        return {k: rounded(v, n) for k, v in x.items()}
    if isinstance(x, (list, tuple, np.ndarray)):
        return [rounded(v, n) for v in x]
    return round(float(x), n) if isinstance(x, (float, np.floating)) else (int(x) if isinstance(x, np.integer) else x)


# ---------------------------------------------------------------- orbit
def kepler(M, e):
    M = (M + np.pi) % (2 * np.pi) - np.pi; E = M + np.sign(M) * 0.85 * e
    for _ in range(40):
        f = E - e * np.sin(E) - M; d = f / (1 - e * np.cos(E)); d = np.clip(f / (1 - e * np.cos(E) - 0.5 * d * e * np.sin(E)), -1, 1); E = E - d
        if np.abs(d).max() < 1e-11:
            break
    return E


class Data:
    """Positions y = S * east + C * north + f * parallax, divided by their errors (or whitened)."""
    def __init__(self, blocks):
        self.t = np.concatenate([b[0] for b in blocks]) - T0
        self.S, self.C, self.f, y = (np.concatenate([b[i] for b in blocks]) for i in (1, 2, 3, 4))
        self.n = len(y); self.W = np.zeros((self.n, self.n)); i = 0
        for b in blocks:
            k = len(b[0]); self.W[i:i + k, i:i + k] = np.diag(b[5]) if b[5].ndim == 1 else b[5]; i += k
        self.y = self.W @ y
        self.B = self.W @ np.column_stack([self.S, self.C, self.t * self.S, self.t * self.C, self.f])

    def fit(self, *extra):
        M = np.column_stack([self.B] + [self.W @ x if x.shape[0] == self.n else x for x in extra])
        b = np.linalg.lstsq(M, self.y, rcond=None)[0]; r = self.y - M @ b
        return float(r @ r), b

    def ellipse(self, P, e, tp):
        E = kepler(2 * np.pi * (self.t - tp) / P, e); X, Y = np.cos(E) - e, math.sqrt(1 - e * e) * np.sin(E)
        return np.column_stack([X * self.C, X * self.S, Y * self.C, Y * self.S])

    def orbit(self, seed=1, n=16000, Pmax=300.0, emax=0.97, P=None):
        r = np.random.default_rng(seed); p = np.full(n, P) if P else 2 * (Pmax / 2) ** r.random(n); e = emax * r.random(n)
        tp = np.where(r.random(n) < 0.5, r.uniform(self.t.min() - 1, self.t.max() + 1, n), p * (r.random(n) - 0.5))
        Q = np.linalg.qr(self.B)[0]; pr = lambda v: v - Q @ (Q.T @ v); y = pr(self.y); WS, WC = pr(self.W * self.S), pr(self.W * self.C); c = np.empty(n)
        for i in range(0, n, 2000):
            s = slice(i, i + 2000); E = kepler(2 * np.pi * (self.t - tp[s, None]) / p[s, None], e[s, None]); X, Y = np.cos(E) - e[s, None], np.sqrt(1 - e[s, None] ** 2) * np.sin(E)
            M = np.stack([X @ WC.T, X @ WS.T, Y @ WC.T, Y @ WS.T], 2); H = np.einsum("kia,kib->kab", M, M) + 1e-12 * np.eye(4); g = M.transpose(0, 2, 1) @ y
            c[s] = y @ y - np.einsum("ka,ka->k", g, np.linalg.solve(H, g[..., None])[..., 0])
        best = (1e99,)
        for j in np.argsort(c)[:6]:
            f = lambda q: self.fit(self.ellipse(P or math.exp(q[0]), q[1], q[2]))[0] if math.log(2) <= q[0] <= math.log(Pmax) and 0 <= q[1] <= emax else 1e9
            o = minimize(f, [math.log(p[j]), e[j], tp[j]], method="Nelder-Mead", options=dict(maxiter=1500, xatol=1e-5, fatol=1e-4))
            if o.fun < best[0]:
                best = (o.fun, P or math.exp(o.x[0]), o.x[1], o.x[2])
        return best


def block(rows, shift=0.0, shared=0.0, zero=0.0):
    a = np.radians(column(rows, "scan_angle_deg")); e = column(rows, "error_mas"); f = column(rows, "parallax_factor")
    W = 1 / e if not shared else np.linalg.inv(np.linalg.cholesky(np.diag(e ** 2) + shared ** 2))
    return column(rows, "year"), np.sin(a), np.cos(a), f, column(rows, "position_mas") - shift - zero * f, W


def ground():
    out = []; rows = table(GROUND)
    for survey, (whole, night, season) in dict(twomass=(8, 0, 0), ps1=(3.5, 4, 2.5), ztf=(3.5, 4, 2.5)).items():
        a = [r for r in rows if r["survey"] == survey]; n = len(a); cov = np.diag(column(a, "sig_mas") ** 2) + whole ** 2
        for key, size in (("night", night), ("season", season)):
            v = np.array([r[key] for r in a]); same = v[:, None] == v[None]; cov = cov + size ** 2 * same * (same.sum(1) > 1)[:, None]
        W = np.linalg.inv(np.linalg.cholesky(cov)); t, one, no = column(a, "t_jyear"), np.ones(n), np.zeros(n)
        out += [(t, one, no, column(a, "pa"), column(a, "x_mas"), W), (t, no, one, column(a, "pd"), column(a, "y_mas"), W)]
    return out


def waves(rows_or_angle):
    a = np.radians(column(rows_or_angle, "scan_angle_deg")); return np.column_stack([g(k * a) for k in (3, 5) for g in (np.cos, np.sin)])


def misses(A, B, orbit=None):
    """Fit group A, predict group B (July 2014): mean difference for a straight path, a scan-angle error and an orbit."""
    d = Data([block(A)]); t, S, C, f, y, w = block(B); t = t - T0; M = np.column_stack([S, C, t * S, t * C, f]); mean = lambda v: (w ** 2 * v).sum() / (w ** 2).sum()
    c0, b0 = d.fit(); c1, b1 = d.fit(waves(A)); out = [c0, c1, mean(y - M @ b0), mean(y - np.column_stack([M, waves(B)]) @ b1)]
    if orbit:
        b = d.fit(d.ellipse(*orbit[1:]))[1]; E = kepler(2 * np.pi * (t - orbit[3]) / orbit[1], orbit[2]); X, Y = np.cos(E) - orbit[2], math.sqrt(1 - orbit[2] ** 2) * np.sin(E)
        out.append(mean(y - np.column_stack([M, X * C, X * S, Y * C, Y * S]) @ b))
    return out


def curve_miss(A, B, n):
    d = Data([block(A)]); t, S, C, f, y, w = block(B); t = t - T0; wave = lambda t, S, C: np.column_stack([v * t ** k for k in range(2, n + 1) for v in (S, C)])
    b = d.fit(wave(d.t, d.S, d.C))[1]; r = y - np.column_stack([S, C, t * S, t * C, f, wave(t, S, C)]) @ b; return (w ** 2 * r).sum() / (w ** 2).sum()


def neighbour_row(source, passes):
    """Used by fetch_gaia.py: one line of july2014_neighbours.csv."""
    rows = [dict(group=q[1], year=q[2], position_mas=q[3], error_mas=q[4], scan_angle_deg=q[5], parallax_factor=q[6]) for q in passes]
    A, B = [r for r in rows if r["group"] == "A"], [r for r in rows if r["group"] == "B"]; m = misses(A, B); d = Data([block(A)])
    return [source, f"{np.median([q[10] for q in passes]):.3f}", len(A), len(B), f"{m[0]:.1f}", f"{m[1]:.1f}", f"{d.orbit(n=4000, Pmax=120)[0]:.1f}", f"{m[2]:.3f}", f"{m[3]:.3f}"]


# ---------------------------------------------------------------- orbit samples and masses
def elements(A, B, F, H):
    u, v = (A * A + B * B + F * F + H * H) / 2, A * H - B * F; a = np.sqrt(u + np.sqrt(np.maximum(u * u - v * v, 0))); return a, np.clip(v / a ** 2, -1, 1)


def samples(d, best, n=300000, seed=0, draws=10, emax=0.97):
    """Orbits with weights for: period and mass flat in log (2-1,000 years), eccentricity flat (0-0.97), random orientation, parallax flat."""
    r = np.random.default_rng(seed); Q = np.linalg.qr(d.B[:, :4])[0]; pr = lambda v: v - Q @ (Q.T @ v)
    y, f, WS, WC = pr(d.y), pr(d.B[:, 4]), pr(d.W * d.S), pr(d.W * d.C); out = []
    P, e, lo, hi = 2 * 500 ** r.random(n), emax * r.random(n), -2.6, -0.6
    tp = np.where(r.random(n) < 0.25, P * (r.random(n) - 0.5), r.uniform(lo, hi, n)); ok = np.abs(tp) <= P / 2
    first = np.where(ok, -np.log(P) - np.log(0.25 / P * ok + 0.75 * ((tp > lo) & (tp < hi)) / (hi - lo)), -np.inf)
    for i in range(0, n, 2000):
        s = slice(i, i + 2000); E = kepler(2 * np.pi * (d.t - tp[s, None]) / P[s, None], e[s, None]); X, Y = np.cos(E) - e[s, None], np.sqrt(1 - e[s, None] ** 2) * np.sin(E)
        M = np.stack([np.broadcast_to(f, (len(X), len(f))), X @ WC.T, X @ WS.T, Y @ WC.T, Y @ WS.T], 2)
        H = np.einsum("kia,kib->kab", M, M) + 1e-13 * np.eye(5); g = M.transpose(0, 2, 1) @ y; L = np.linalg.cholesky(H); b = np.linalg.solve(H, g[..., None])[..., 0]
        c = y @ y - np.einsum("ka,ka->k", g, b); k = np.where((c < best + 45) & np.isfinite(first[s]))[0]
        if not len(k):
            continue
        q = b[k][:, None] + np.einsum("kab,kna->knb", np.linalg.inv(L[k]), r.normal(size=(len(k), draws, 5)))
        a, ci = elements(*(q[..., j] for j in (1, 2, 3, 4))); plx = q[..., 0]; good = (plx > 0.02) & (plx < 3)
        w = (-0.5 * (c[k] - best) - np.log(np.einsum("kii->ki", L[k])).sum(1) + first[s][k])[:, None] - 4 * np.log(a) - np.log(np.maximum(1 - ci ** 2, 1e-12))
        full = lambda v: np.broadcast_to(v[s][k][:, None], a.shape)[good]
        out.append(np.column_stack([a[good], plx[good], full(P), full(e), w[good]]))
    return np.vstack(out)


def dark_mass(function, star):
    m = np.maximum(function, np.cbrt(function)) + 0.5
    for _ in range(80):
        m = m - (m ** 3 - function * (star + m) ** 2) / (3 * m * m - 2 * function * (star + m))
    return m


def weigh(O, star=1.0, prior=None, rare=1.0):
    a, plx, P, _, lw = O.T; star = star(plx) if callable(star) else np.full(len(plx), star); m = dark_mass((a / plx) ** 3 / P ** 2, star)
    w = np.where((m > 0.05) & (m < 1000), lw - np.log((3 * star + m) / (star + m)), -np.inf)
    if prior is not None:
        w = w + np.log(np.maximum(prior(plx), 1e-300))
    w = np.exp(w - w.max() + (np.where(m > 3, math.log(rare), 0) if rare != 1 else 0)); return m, w / w.sum(), plx


def quantiles(v, w, q=PERCENT):
    i = np.argsort(v); return np.interp(q, np.cumsum(w[i]), v[i])


def describe(mwp):
    m, w, plx = mwp; return dict(mass=rounded(quantiles(m, w)), below_3_percent=rounded(100 * w[m < 3].sum()), below_2_percent=rounded(100 * w[m < 2].sum()),
                                 parallax=rounded(quantiles(plx, w, (0.16, 0.5, 0.84)), 3), effective_samples=int(1 / (w * w).sum()))


def held(d, O, amplitude, tries=3):
    """Lowest chi2 when the orbit must have size parallax * P^(2/3) * amplitude(parallax)."""
    Q = np.linalg.qr(d.B[:, :4])[0]; pr = lambda v: v - Q @ (Q.T @ v); y, f = pr(d.y), pr(d.B[:, 4]); WS, WC = pr(d.W * d.S), pr(d.W * d.C)
    def chi2(q):
        P, e, tp, ci, w, o, plx = math.exp(q[0]), q[1], q[2], math.cos(q[3]), q[4], q[5], q[6]
        if not (2 <= P <= 1000 and 0 <= e <= 0.97 and 0.03 < plx < 3):
            return 1e9
        a = plx * P ** (2 / 3) * amplitude(plx); E = kepler(2 * np.pi * (d.t - tp) / P, e); X, Y = np.cos(E) - e, math.sqrt(1 - e * e) * np.sin(E); cw, sw, co, so = math.cos(w), math.sin(w), math.cos(o), math.sin(o)
        r = y - plx * f - WC @ (a * ((cw * co - sw * so * ci) * X + (-sw * co - cw * so * ci) * Y)) - WS @ (a * ((cw * so + sw * co * ci) * X + (-sw * so + cw * co * ci) * Y)); return r @ r
    r = np.random.default_rng(4); best = 1e99; starts = []
    for _ in range(3000):
        P = math.exp(r.uniform(math.log(5), math.log(40))); starts.append([math.log(P), r.uniform(0.3, 0.9), r.uniform(-2.2, -1), r.uniform(0, math.pi), r.uniform(0, 2 * math.pi), r.uniform(0, 2 * math.pi), r.uniform(0.25, 0.9)])
    starts.sort(key=chi2)
    for q in starts[:tries * 4]:
        for _ in range(4):
            o = minimize(chi2, q, method="Nelder-Mead", options=dict(maxiter=3000, adaptive=True, xatol=1e-6, fatol=1e-4)); q = o.x
        best = min(best, o.fun)
    return best


# ---------------------------------------------------------------- what the passing of a dark object would do
def lens(d, u0):
    def fit(t0, lt):
        u = (d.t - t0) / math.exp(lt); D = u * u + u0 * u0 + 2; x, z = u / D, u0 / D; out = []
        for s in (1, -1):
            c, b = d.fit(np.column_stack([d.S * x - s * d.C * z, s * d.S * z + d.C * x])); out.append((c, float(np.hypot(*b[-2:]))))
        return min(out)
    o = min((minimize(lambda q: fit(*q)[0] if -4 < q[0] < 3 and -4 < q[1] < 3 else 1e9, [t, l], method="Nelder-Mead") for t in (-2.4, -1.9, -1.5, -1) for l in (-1.5, -0.5, 0.5)), key=lambda o: o.fun)
    return o.fun, o.x[0], math.exp(o.x[1]), fit(*o.x)[1]


def passing_object(d, light):
    """Moving dark mass with its own yearly parallax: lowest chi2 (positions and brightness) for each mass, over distances and speeds up to 600 km/s."""
    ra, de = math.radians(320.2153346), math.radians(60.0531107)
    def sun(t):
        n = t * 365.25 + (T0 - 2000) * 365.25; L, g = np.radians(280.460 + 0.9856474 * n), np.radians(357.528 + 0.9856003 * n); l = L + np.radians(1.915 * np.sin(g) + 0.02 * np.sin(2 * g)); R, o = 1.00014 - 0.01671 * np.cos(g), math.radians(23.4393)
        x, y, z = R * np.cos(l), R * math.cos(o) * np.sin(l), R * math.sin(o) * np.sin(l)
        return -x * math.sin(ra) + y * math.cos(ra), -x * math.cos(ra) * math.sin(de) - y * math.sin(ra) * math.sin(de) + z * math.cos(de)
    t2, mag, w2 = light[0] - T0, light[1], 1 / light[2]; p1, p2 = sun(d.t), sun(t2); Q = np.linalg.qr(d.B)[0]; flat = mag - np.average(mag, weights=w2 ** 2); steady = ((flat * w2) ** 2).sum()
    def chi2(q, near, angle):
        t0, b, me, mn = q; m = math.hypot(me, mn) + 1e-9
        path = lambda t, p: (-(b * mn / m + me * (t - t0)) - near * p[0], (b * me / m - mn * (t - t0)) - near * p[1])
        x, y = path(d.t, p1); u2 = (x * x + y * y) / angle ** 2 + 2; r = d.y - d.W @ (x / u2 * d.S + y / u2 * d.C); r = r - Q @ (Q.T @ r)
        x, y = path(t2, p2); u2 = (x * x + y * y) / angle ** 2; v = mag + 2.5 * np.log10((u2 + 2) / np.sqrt(u2 * (u2 + 4))); v = v - np.average(v, weights=w2 ** 2); return r @ r + ((v * w2) ** 2).sum() - steady
    out = {}
    for mass in (1.4, 3, 5, 8, 12, 20, 40):
        best = 1e99
        for near in (1, 2, 4, 8, 16, 32):
            angle, top = math.sqrt(8.144 * mass * near), 600 / 4.74 * (near + 0.37); f = lambda q: chi2(q, near, angle) if math.hypot(q[2], q[3]) < top else 1e6; starts = []
            for u in ((3, 5) if angle > 8 else (1.5, 3)):
                for turn in np.arange(0, 2 * np.pi, np.pi / 5):
                    for side in (1, -1):
                        v = min(0.9 * top, u * angle / 1.3); starts.append([-1.64, side * u * angle, v * math.cos(turn), v * math.sin(turn)])
            some = sorted((minimize(f, s, method="Nelder-Mead", options=dict(maxiter=350)) for s in starts), key=lambda o: o.fun)[:3]
            best = min([best] + [minimize(f, o.x, method="Nelder-Mead", options=dict(maxiter=5000, maxfev=5000, adaptive=True, fatol=1e-3, xatol=1e-4)).fun for o in some])
        out[str(mass)] = best
    return out


# ---------------------------------------------------------------- type of the star
TT, AA, GG = np.meshgrid(np.arange(4500, 7401, 50), np.arange(1.0, 3.81, 0.05), np.array([2.5, 3.0, 3.4, 3.7, 4.0, 4.2, 4.4, 4.6]), indexing="ij")


def terms(t, a, g):
    h, a, g = (5040 / t - 0.9) / 0.1, (a - 2.4) / 0.5, (g - 4) / 0.6; return np.column_stack([np.ones_like(h), h, a, h * a, h * h, a * a, g, g * h, g * a, h ** 3])


GRID = terms(TT.ravel().astype(float), AA.ravel(), GG.ravel())


def learn(types, values, weight=None):
    """How the spectrum or the colours change with temperature, dust and gravity, from real stars; outliers count less."""
    F = terms(*types.T); base = np.ones(len(F)) if weight is None else weight; w = np.ones(len(F))
    for _ in range(6):
        c = np.linalg.lstsq(F * (w * base)[:, None], values * (w * base)[:, None], rcond=None)[0]; r = values - F @ c; s = 1.48 * np.median(np.abs(r), 0) + 1e-9; w = 1 / np.maximum(1, np.sqrt(np.mean((r / s) ** 2, 1)) / 1.5)
    return c, np.cov((r * w[:, None]).T)


def match(x, cov, model):
    c, scatter = model; W = np.linalg.cholesky(np.linalg.inv(cov + scatter)).T; return (((W @ x)[:, None] - W @ (GRID @ c).T) ** 2).sum(0).reshape(TT.shape)


COOL = (TT > 4800) & (TT < 6000); SWOLLEN, DWARF, HOT = COOL & (GG < 3.9), COOL & (GG > 4.15), TT > 6200


def summary(c):
    i = c.argmin(); p = np.exp(-0.5 * (c - c.min())); pt, pa = p.sum((1, 2)) / p.sum(), p.sum((0, 2)) / p.sum(); q = (0.16, 0.5, 0.84)
    return dict(best=[int(TT.flat[i]), rounded(AA.flat[i]), rounded(GG.flat[i], 1)], temperature=rounded(np.interp(q, np.cumsum(pt), TT[:, 0, 0]), 0), dust_A0=rounded(np.interp(q, np.cumsum(pa), AA[0, :, 0])),
                hotter_than_6000_percent=rounded(100 * pt[TT[:, 0, 0] > 6000].sum(), 0), extra_chi2=dict(cool_swollen=rounded(c[SWOLLEN].min() - c.min(), 1), cool_dwarf=rounded(c[DWARF].min() - c.min(), 1), hot=rounded(c[HOT].min() - c.min(), 1)))


def true_parallaxes(rows, keep):
    """Spread of the true parallaxes of a group of stars, with the measurement noise taken out. No cut on parallax."""
    x, e, grid = column(rows, "parallax_mas")[keep], 1.08 * column(rows, "parallax_error_mas")[keep], np.linspace(0.02, 2, 397); L = np.exp(-0.5 * ((x[:, None] - grid) / e[:, None]) ** 2) / e[:, None]
    f, K = np.ones(397) / 397, np.exp(-0.5 * ((grid[:, None] - grid) / 0.02) ** 2); K /= K.sum(0)
    for _ in range(300):
        p = L * f; p /= p.sum(1, keepdims=True); f = K @ p.mean(0); f /= f.sum()
    return (lambda p: np.interp(p, grid, f, left=f[0], right=1e-12)), dict(stars=int(keep.sum()), parallax=rounded(np.interp((0.16, 0.5, 0.84), np.cumsum(f), grid), 2))


MAGNITUDES = np.array([2.5, 3.3, 3.8, 4.2, 4.6, 5.0, 5.4, 5.8, 6.3]), np.array([1.25, 1.2, 1.12, 1.06, 1.0, 0.95, 0.90, 0.85, 0.78])
HOT_MAGNITUDES = np.array([1.5, 2.2, 2.8, 3.3, 3.8, 4.3]), np.array([1.9, 1.65, 1.5, 1.4, 1.3, 1.15])
absolute = lambda plx, dust: G - dust + 5 * np.log10(np.maximum(plx, 1e-3)) - 10
cool_star = lambda plx: np.interp(absolute(plx, 1.85), *MAGNITUDES)
hot_star = lambda plx: np.interp(absolute(plx, 2.6), *HOT_MAGNITUDES)
DWARFS = np.array([1.15, 1.1, 1.05, 1.0, 0.95, 0.9, 0.85, 0.8, 0.75, 0.7, 0.65, 0.6, 0.55, 0.5, 0.4, 0.3]), np.array([3.9, 4.15, 4.4, 4.66, 5.0, 5.35, 5.7, 6.1, 6.6, 7.1, 7.65, 8.2, 8.8, 9.6, 10.5, 11.6])  # mass, M_G of ordinary stars (standard dwarf table, rounded)


def ordinary(number, star, dust):
    """Largest pull that so many equal ordinary stars, none brighter than the visible one, can show after their own light is counted."""
    def amplitude(plx):
        total, m1, best = absolute(plx, dust), float(star(plx)), 1e-6
        for m, g in zip(*DWARFS):
            share = number * 10 ** (-0.4 * (g - total))
            if share < number / (number + 1):
                M = m1 + number * m; best = max(best, M ** (1 / 3) * (number * m / M - share))
        return best
    return amplitude


def main():
    rows = table("gaia_passes.csv"); A, B = [r for r in rows if r["group"] == "A"], [r for r in rows if r["group"] == "B"]; near = table("july2014_neighbours.csv"); save = lambda name, x: json.dump(x, open(os.path.join(HERE, name), "w"), indent=1)
    a, ab = Data([block(A, zero=ZERO)]), Data([block(A, zero=ZERO), block(B, SHIFT, SHARED, ZERO)]); every = Data([block(A, zero=ZERO), block(B, SHIFT, SHARED, ZERO)] + ground())
    # 1. is the motion real?
    best = {k: d.orbit() for k, d in (("a", a), ("ab", ab), ("all", every))}; raw = Data([block(A)]).orbit(); m = misses(A, B, raw)
    straight, scan = column(near, "miss_straight_mas"), column(near, "miss_scan_angle_mas"); robust = lambda v: [np.median(v), 1.4826 * np.median(np.abs(v - np.median(v)))]
    light = [column(table("brightness.csv"), k) for k in ("year", "magnitude", "error")]; keep = np.abs(light[1] - np.median(light[1])) < 4.5 * light[2]; lenses = {}
    for u0 in (1, 1.5, 2, 3, 5):
        c, t0, te, angle = lens(ab, u0); u2 = u0 ** 2 + ((light[0] - T0 - t0) / te) ** 2; x = -2.5 * np.log10((u2 + 2) / np.sqrt(u2 * (u2 + 4))); M = np.column_stack([np.ones(keep.sum()), x[keep]]) / light[2][keep][:, None]; y = (light[1][keep] - 17.9) / light[2][keep]; b = np.linalg.lstsq(M, y, rcond=None)[0]
        s = math.sqrt(np.linalg.inv(M.T @ M)[1, 1] * ((y - M @ b) ** 2).sum() / (len(y) - 2))
        lenses[str(u0)] = dict(chi2=rounded(c, 1), closest_in_2015=rounded(t0 + T0), brightening_mmag=rounded(2500 * math.log10((u0 ** 2 + 2) / (u0 * math.sqrt(u0 ** 2 + 4))), 0), part_seen=rounded([b[1], s]))
    rng = np.random.default_rng(5); W5 = a.W @ waves(A); five = W5[:, 2:]; shares = []; truth = a.y.copy(); O = samples(a, best["a"][0], n=120000, seed=7); w = weigh(O)[1]
    res, base = a.y - a.B @ a.fit()[1], a.B @ a.fit()[1]; lowest = 1e99
    signal = a.B @ a.fit(a.ellipse(*best["a"][1:]))[1][:5]
    part = lambda d: (d.fit()[0] - d.fit(np.linalg.solve(d.W, five))[0]) / (d.fit()[0] - d.n + 12)
    for _ in range(600):   # real orbits of other shapes near the best one, seen with the same scans
        P, e, tp = best["a"][1] * math.exp(rng.normal(0, 0.5)), min(0.95, max(0.3, best["a"][2] + rng.normal(0, 0.1))), best["a"][3] + rng.normal(0, 0.15); a.y = truth; c = a.fit(a.ellipse(P, e, tp))
        if c[0] < best["a"][0] + 12:
            a.y = a.W @ a.ellipse(P, e, tp) @ c[1][5:] + rng.normal(size=a.n); shares.append(part(a))
    for k in range(100):
        a.y = base + rng.permutation(res); lowest = min(lowest, a.orbit(seed=k, n=3000)[0])
    a.y = truth; fake = ab.y.copy(); W = ab.W @ waves(A + B); cb = ab.fit(np.linalg.solve(ab.W, W)); false = []
    for k in range(100):  # a false signal tied to the scan direction, as large as the one seen
        ab.y = np.column_stack([ab.B, W]) @ cb[1] + 1.08 * rng.normal(size=ab.n); false.append(ab.fit(np.linalg.solve(ab.W, W))[0] - ab.orbit(seed=k, n=3000)[0])
    ab.y = fake; curve = lambda d, n: d.fit(np.column_stack([v * d.t ** k for k in range(2, n + 1) for v in (d.S, d.C)]))[0]
    save("signal.json", {
        "Gaia passes": dict(used=len(A), july_2014=len(B), chi2_straight=rounded(a.fit()[0], 1), chi2_scan_angle_error=rounded(a.fit(waves(A))[0], 1), chi2_orbit=rounded(best["a"][0], 1), best_period_years=rounded(best["a"][1], 1)),
        "with July 2014": dict(chi2_straight=rounded(ab.fit()[0], 1), chi2_scan_angle_error=rounded(ab.fit(waves(A + B))[0], 1), chi2_orbit=rounded(best["ab"][0], 1)),
        "chi2 cost of a period, Gaia": {str(P): rounded(a.orbit(P=P, n=4000)[0] - best["a"][0], 1) for P in (4, 5, 6, 8, 100)},
        "July 2014, measured minus predicted from the other passes (mas)": dict(straight_path=rounded(m[2]), scan_angle_error=rounded(m[3]), orbit=rounded(m[4])),
        "the same for neighbours (median, scatter)": dict(stars=len(near), straight_path=rounded(robust(straight)), scan_angle_error=rounded(robust(scan)), farther_than_1_3=int((np.abs(straight - np.median(straight)) > 1.3).sum())),
        "smooth curves of order 3 to 7: chi2 Gaia, miss in July 2014 (mas)": {str(n): [rounded(curve(a, n), 1), rounded(curve_miss(A, B, n))] for n in (3, 4, 5, 6, 7)},
        "part of the signal a scan-angle error of 5 times the angle can copy": dict(this_star=rounded(part(a)), true_orbits_median=rounded(np.median(shares)), true_orbits_at_least_as_much=rounded(np.mean(np.array(shares) >= part(a))), orbits=len(shares)),
        "false scan-angle signals: chi2 of that error minus chi2 of an orbit": dict(real_star=rounded(ab.fit(waves(A + B))[0] - best["ab"][0], 1), largest_of_100_simulated=rounded(max(false), 1)),
        "scrambled data, lowest orbit chi2 of 100": rounded(lowest, 1), "dark object passing in front, by closest distance in Einstein radii": lenses,
        "dark object passing in front, by its mass: chi2 above the orbit": rounded({k: v - best["ab"][0] for k, v in passing_object(ab, [v[keep] for v in light]).items()}, 0)})
    chart = [[r["G"], r["miss_straight_mas"], "Neighbours, straight path"] for r in near if abs(float(r["miss_straight_mas"])) < 5]
    chart += [[G, f"{m[2]:.3f}", "This star, straight path"], [G, f"{m[3]:.3f}", "This star, scan-direction error"], [G, f"{m[4]:.3f}", "This star, orbit"]]
    with open(os.path.join(HERE, "chart.csv"), "w", newline="") as f:
        csv.writer(f).writerows([["brightness", "miss_mas", "group"]] + chart)
    # 2. what kind of star is it?
    bright, colours, dust, faint = table("bright_spectra.csv"), table("bright_colours.csv"), table("dust_stars.csv"), table("faint_stars.csv"); x = table("star_spectrum.csv"); names = [r["coefficient"] for r in x]
    value, cov = column(x, "value"), np.array([[float(r[n]) for n in names] for r in x]); types = np.column_stack([column(bright, k) for k in ("T", "A0", "logg")]); S = np.column_stack([column(bright, n) for n in names]); scale = value[0] + value[30]; S = S / (S[:, 0] + S[:, 30])[:, None]; value, cov = value / scale, cov / scale ** 2
    ct = np.column_stack([column(colours, k) for k in ("T", "A0", "logg")]); h, edges = np.histogram(ct[:, 0], np.arange(4000, 8001, 300)); weight = 1 / np.sqrt(np.maximum(h[np.clip(np.digitize(ct[:, 0], edges) - 1, 0, len(h) - 1)], 5)); J = np.eye(4, 5) - np.eye(4, 5, 1)
    by_colour = match(COLOURS, J @ np.diag(COLOUR_ERRORS ** 2) @ J.T, learn(ct, np.column_stack([column(colours, k) for k in ("g_r", "r_i", "i_z", "z_y")]), weight))
    p, pe = column(dust, "parallax_mas"), column(dust, "parallax_error_mas"); beside = column(dust, "A0")[(column(dust, "distance_arcmin") < 8) & (p > 0.15) & (p < 0.6) & (p / pe > 5)]; axis = AA[0, :, 0]
    density = 0.97 * np.exp(-0.5 * ((axis[:, None] - beside) / 0.15) ** 2).sum(1) / len(beside) / (0.15 * math.sqrt(2 * math.pi)) + 0.03 / 2.8; by_dust = (-2 * np.log(density / density.max()))[None, :, None]; star = dict(comparison_stars=dict(spectra=len(bright), colours=len(colours), dust=len(beside)))
    for n in (12, 20, 30):
        use = np.r_[0:n, 30:30 + n]; c = match(value[use], cov[np.ix_(use, use)], learn(types, S[:, use])); star[f"spectrum, {n}+{n} numbers"] = summary(c); star[f"all three, {n}+{n} numbers"] = summary(c + by_colour + by_dust)
    star["colours"] = summary(by_colour); star["dust A0 beside the star (16, 50, 84%)"] = rounded(np.quantile(beside, (0.16, 0.5, 0.84))); star["neighbours with A0 above 3.0 and 3.2 (percent)"] = rounded([100 * np.mean(beside > 3.0), 100 * np.mean(beside > 3.2)], 0)
    for n in (12, 20, 30):  # could an ordinary dwarf with this star's noise look as swollen?
        use = np.r_[0:n, 30:30 + n]; cv = cov[np.ix_(use, use)]; c = match(value[use], cv, learn(types, S[:, use])); mine = c[DWARF].min() - c[SWOLLEN].min(); noise = np.linalg.cholesky(cv); rng = np.random.default_rng(3); tries = {"swollen": [], "dwarf": []}
        for j, (t, _, g) in enumerate(types):
            if 5000 < t < 5800 and not 3.9 <= g <= 4.2:
                others = np.arange(len(types)) != j; model = learn(types[others], S[others][:, use])
                for _ in range(12):
                    c = match(S[j, use] + noise @ rng.normal(size=len(use)), cv, model); tries["dwarf" if g > 4.2 else "swollen"].append((c[DWARF].min() - c[SWOLLEN].min(), j))
        star[f"swollen or dwarf, {n}+{n} numbers: chi2 of the best cool dwarf minus the best cool swollen star"] = dict(this_star=rounded(mine, 1), **{k: dict(stars=len({q for _, q in v}), tries=len(v), at_least_as_large=int(sum(x >= mine for x, _ in v)), from_stars=len({q for x, q in v if x >= mine}), largest=rounded(max(v)[0], 1)) for k, v in tries.items()})
    T, A0 = column(faint, "T"), column(faint, "A0"); cool, star["equally faint cool stars"] = true_parallaxes(faint, (T >= 5000) & (T <= 5700) & (A0 >= 2) & (A0 <= 2.65)); hot, star["equally faint hot stars"] = true_parallaxes(faint, (T >= 6300) & (T <= 7300) & (A0 >= 2.8) & (A0 <= 3.6)); save("star.json", star)
    # 3. how heavy is the companion?
    draws = {"Gaia": samples(a, best["a"][0], seed=1), "Gaia with July 2014": samples(ab, best["ab"][0], seed=2), "all": np.vstack([samples(every, best["all"][0], seed=s) for s in (3, 4)])}; O = draws["all"]; out = {"columns": "0.135, 2.5, 16, 50, 84, 97.5 percent"}
    for k, v in draws.items():
        out[f"{k}, no distance, star 1.0"] = describe(weigh(v))
    c, h = weigh(O, cool_star, cool), weigh(O, hot_star, hot); out["cool star"], out["hot star"] = describe(c), describe(h); lw = np.exp(O[:, 4] - O[:, 4].max()); support = [(lw * f(O[:, 1])).sum() for f in (cool, hot)]
    for share in (0.05, 0.15, 0.35):
        k = share * support[1] / (share * support[1] + (1 - share) * support[0]); mixed = [np.concatenate([x, y]) for x, y in zip((c[0], c[1] * (1 - k), c[2]), (h[0], h[1] * k, h[2]))]; out[f"both, hot {share:.2f} before the orbit"] = dict(hot_after=rounded(k), **describe(mixed))
    only = lambda p: cool(p) / (1 + np.exp((p - 0.45) / 0.02)); out["cool and swollen"] = describe(weigh(O, cool_star, only)); out["ordinary 5,300 K dwarf, 0.9"] = describe(weigh(O, 0.9, lambda p: np.exp(-0.5 * ((absolute(p, 1.85) - 5.3) / 0.35) ** 2)))
    for k, v in (("no distance", (1.0, None)), ("cool star", (cool_star, cool)), ("cool and swollen", (cool_star, only))):
        out[f"companions above 3 Suns 100 times rarer, {k}"] = describe(weigh(O, *v, rare=0.01))
    day = lambda r: 2019.317 < float(r["year"]) < 2019.320; sub = dict(telescope_1=[r for r in A if r["telescope"] == "1"], telescope_2=[r for r in A if r["telescope"] == "2"], without_27_April_2019=[r for r in A if not day(r)])
    for k, v in sub.items():
        d = Data([block(v, zero=ZERO)]) if "telescope" in k else Data([block(v, zero=ZERO), block(B, SHIFT, SHARED, ZERO)] + ground()); out[k] = dict(passes=len(v), **describe(weigh(samples(d, d.orbit()[0], n=200000, seed=6))))
    floor = best["all"][0]; free = min(floor, held(every, O, lambda p: 6.5 / 7.6 ** (2 / 3)) - 0); out["chi2 above the best orbit when the companion is held at a mass (star 1.1)"] = {str(x): rounded(held(every, O, lambda p, x=x: x / (1.1 + x) ** (2 / 3)) - free, 1) for x in (1.4, 2, 3, 5)}
    out["chi2 above the best orbit for one, two, three ordinary stars"] = {k: [rounded(held(every, O, ordinary(n, s, e)) - free, 0) for n in (1, 2, 3)] for k, s, e in (("cool", cool_star, 1.85), ("hot", hot_star, 2.6))}
    save("mass.json", out)


if __name__ == "__main__":
    main()
