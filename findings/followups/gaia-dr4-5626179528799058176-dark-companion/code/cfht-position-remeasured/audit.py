#!/usr/bin/env python3
"""Check of the dark companion of Gaia DR4 5626179528799058176. About three minutes on two cores; numpy, scipy, pandas.
1 orbit from Gaia's passes; 2 the star's place in two CFHT images; 3 mass of the companion; 4 light companions and ordinary stars.
Reads the tables next to it and, for the Las Cumbres and ATLAS positions and the star's brightness, the tables of the entry."""
import os
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "1"
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.stats import qmc
HERE = os.path.dirname(os.path.abspath(__file__)); own = lambda f: os.path.join(HERE, f)
ENTRY = os.path.join(HERE, *[".."] * 4, "code", "gaia-dr4-5626179528799058176-dark-companion")
STAR, STAR_MASS = 5626179528799058176, 1.2
YEARS, PE, PN = np.array([2023.2300832, 2023.2300885]), np.full(2, -.81109), np.full(2, -.32504)     # the two CFHT images; parallax factors east and north
GAIA = pd.read_csv(own("gaia_passes.csv")); STARS = pd.read_csv(own("cfht_stars.csv")); SIMILAR = pd.read_csv(own("similar_stars.csv"))
IMAGES, ATLAS, BRIGHT = (pd.read_csv(os.path.join(ENTRY, f)) for f in ("cfht_lco_positions.csv", "atlas_seasons.csv", "star_brightness.csv"))
PASSES = pd.DataFrame(dict(t=GAIA["days_from_2017.5"] / 365.25, psi=GAIA.scan_angle_deg, w=GAIA.position_mas + .0615 * GAIA.parallax_factor, s=GAIA.error_mas, pf=GAIA.parallax_factor))  # with Gaia's parallax correction

# ---- orbit model: straight path, parallax and a Kepler orbit; everything but period, eccentricity and time of closest approach is solved exactly
def kepler(M, e):
    M = (M + np.pi) % (2 * np.pi) - np.pi; E = M + np.sign(M) * .85 * e
    for _ in range(14): f = E - e * np.sin(E) - M; g = 1 - e * np.cos(E); d = f / g; E = E - f / (g - .5 * d * e * np.sin(E))
    return E

def dark_mass(f, m1):
    m = (f + m1) ** 2 / f + f
    for _ in range(80): m = m - (m ** 3 - f * (m1 + m) ** 2) / (3 * m * m - 2 * f * (m1 + m))
    return m

def size(b): A, B, F, G = np.asarray(b).T[1:]; u, v = np.hypot(A + G, B - F) / 2, np.hypot(A - G, B + F) / 2; return u + v, (u * u - v * v) / (u + v) ** 2

class Model:
    def __init__(s, passes=None, images=(), parallax=None):
        g = PASSES if passes is None else passes; p = np.radians(g.psi.to_numpy()); S, Co, t, e = np.sin(p), np.cos(p), g.t.to_numpy(), g.s.to_numpy()
        parts = [(t, np.c_[S, Co, S * t, Co * t] / e[:, None], g.pf.to_numpy() / e, np.diag(S / e), np.diag(Co / e), g.w.to_numpy() / e)]
        for t, x, y, pe, pn, Cx, Cy in images:
            m = len(t); o, z, I = np.ones(m), np.zeros(m), np.eye(m); W = np.linalg.cholesky(np.block([[Cx, 0 * Cx], [0 * Cy, Cy]])); w = lambda v: np.linalg.solve(W, v)
            parts.append((t, w(np.c_[np.r_[o, z], np.r_[z, o], np.r_[t, z], np.r_[z, t]]), w(np.r_[pe, pn]), w(np.r_[I, 0 * I]), w(np.r_[0 * I, I]), w(np.r_[x, y])))
        s.t = np.concatenate([x[0] for x in parts]); n = sum(len(x[5]) for x in parts); E, N = np.zeros((2, n, len(s.t))); i = j = 0
        for t, _, _, a, b, y in parts: E[i:i + len(y), j:j + len(t)] = a; N[i:i + len(y), j:j + len(t)] = b; i += len(y); j += len(t)
        s.F, pf, y = (np.concatenate([x[k] for x in parts]) for k in (1, 2, 5)); s.n, s.raw = n, (pf, E, N, y); q = np.linalg.qr(s.F)[0]; free = lambda v: v - q @ (q.T @ v)
        E, N, pf, y = map(free, (E, N, pf, y)); s.EE, s.EN, s.NN, s.pE, s.pN, s.pp, s.yE, s.yN, s.yp, s.yy = E.T @ E, E.T @ N, N.T @ N, E.T @ pf, N.T @ pf, pf @ pf, E.T @ y, N.T @ y, pf @ y, y @ y
        if parallax: s.pp += 1 / .002 ** 2; s.yp += parallax / .002 ** 2; s.yy += parallax ** 2 / .002 ** 2          # hold the parallax
    def straight(s): return s.yy - s.yp ** 2 / s.pp
    def smooth(s, degree):
        pf, E, N, y = s.raw; A = np.hstack([s.F, pf[:, None]] + [c[:, None] for k in range(2, degree + 1) for c in (E @ (s.t / 5) ** k, N @ (s.t / 5) ** k)]); r = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]; return float(r @ r), A.shape[1]
    def xy(s, P, e, tp): P, e, tp = (np.atleast_1d(np.asarray(v, float))[:, None] for v in (P, e, tp)); E = kepler(2 * np.pi * (s.t - tp) / P, e); return np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)
    def normal(s, P, e, tp):
        X, Y = s.xy(P, e, tp); H, r = np.empty((len(X), 5, 5)), np.empty((len(X), 5)); H[:, 0, 0], r[:, 0] = s.pp, s.yp; side = [(X, "N"), (X, "E"), (Y, "N"), (Y, "E")]; K = dict(NN=s.NN, EE=s.EE, EN=s.EN, NE=s.EN.T)
        for i, (u, a) in enumerate(side, 1):
            H[:, 0, i] = H[:, i, 0] = u @ (s.pN if a == "N" else s.pE); r[:, i] = u @ (s.yN if a == "N" else s.yE)
            for j, (v, b) in enumerate(side[i - 1:], i): H[:, i, j] = H[:, j, i] = ((u @ K[a + b]) * v).sum(1)
        return H, r
    def solve(s, P, e, tp): H, r = s.normal(P, e, tp); b = np.linalg.solve(H, r[..., None])[..., 0]; return s.yy - (r * b).sum(1), b, H
    def best(s, pmax=500):
        f = lambda q: float(s.solve(np.exp(q[0]), q[1], q[2])[0][0]) if .5 < np.exp(q[0]) < pmax and 0 <= q[1] < .985 else 1e9; out = []
        for P, e, tp in ((20, .5, 3.2), (14, .4, 3.), (30, .6, 3.3), (60, .75, 3.4), (8, .3, 2.5), (120, .85, 2.8)):
            r = np.r_[np.log(P), e, tp]
            for _ in range(2): r = minimize(f, r, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-4, maxiter=900)).x
            out.append((f(r), np.exp(r[0]), r[1], r[2] + 2017.5))
        return min(out)
    def draws(s, m1=STAR_MASS, k=16, each=16, seed=1):
        """weighted draws; flat in log period (1-500 yr), eccentricity, phase, orientation, log companion mass (0.05-1000 Suns) and log parallax"""
        u = qmc.Sobol(3, scramble=True, seed=seed).random_base2(k); rng = np.random.default_rng(seed); P = 500. ** u[:, 0]; e = .985 * u[:, 1]; W = np.minimum(P, 60.); tp = 2.5 + W * (u[:, 2] - .5); lj = np.log(W / P)
        c, b, H = (np.concatenate(v) for v in zip(*[s.solve(P[i:i + 4096], e[i:i + 4096], tp[i:i + 4096]) for i in range(0, len(P), 4096)])); ok = np.flatnonzero(c < c.min() + 28)
        C = np.linalg.cholesky(np.linalg.inv(H[ok])); b = (b[ok][:, None] + np.einsum("nij,nkj->nki", C, rng.standard_normal((len(ok), each, 5)))).reshape(-1, 5); lw = np.repeat(-.5 * (c[ok] + np.linalg.slogdet(H[ok])[1]) + lj[ok], each); P, e, tp = (np.repeat(v[ok], each) for v in (P, e, tp))
        m = b[:, 0] > .05; b, lw, P, e, tp = b[m], lw[m], P[m], e[m], tp[m]; a, ci = size(b); plx = b[:, 0]; M = dark_mass((a / plx) ** 3 / P ** 2, m1)
        lw = lw + np.log((m1 + M) / ((M + 3 * m1) * a ** 4 * np.maximum(1 - ci ** 2, 1e-9))) - np.log(plx); lw[(M > 1000) | (M < .05)] = -np.inf; return dict(P=P, e=e, tp=tp, b=b, plx=plx, M=M, w=np.exp(lw - lw.max()))

def quantiles(v, w, q=(.135, 2.5, 16, 50, 84, 97.5)): o = np.argsort(v); c = np.cumsum(w[o]); return v[o][np.minimum(np.searchsorted(c, np.array(q) / 100 * c[-1]), len(v) - 1)]
sig = lambda x, n=3: float(f"{x:.{n}g}")
def row(d, w):
    M, below = d["M"], d["M"] < 3; rare = w * np.where(below, 1, .01)
    return dict(companion_mass=dict(zip(("0.135%", "2.5%", "16%", "50%", "84%", "97.5%"), map(sig, quantiles(M, w)))), percent_below_3=sig(100 * w[below].sum() / w.sum(), 2), percent_below_3_if_heavier_100_times_rarer=sig(100 * rare[below].sum() / rare.sum(), 2),
                period_yr=[sig(x) for x in quantiles(d["P"], w, (16, 50, 84))], eccentricity=[sig(x) for x in quantiles(d["e"], w, (16, 50, 84))], parallax_mas=[sig(x) for x in quantiles(d["plx"], w, (16, 50, 84))])

# ---- distance: how bright are real stars of the same colour, temperature and dust?
GRID = np.geomspace(.1, 1.5, 900)
def density(d, l=np.radians(257.545), b=np.radians(3.758)): x = d * np.cos(b); R = np.sqrt(8.2 ** 2 + x ** 2 - 2 * 8.2 * x * np.cos(l)); z = abs(d * np.sin(b) + .02); return np.exp(-(R - 8.2) / 2.6 - z / .3) + .1 * np.exp(-(R - 8.2) / 2.5 - z / .9)
def similar(width_T=150, width_dust=.2):
    q = SIMILAR[(abs(SIMILAR.temperature_K - 6551) < width_T) & (abs(SIMILAR.dust_A0 - 1.531) < width_dust) & (abs(SIMILAR.BP_RP - 1.227) < .05)]; M = (q.G + 5 * np.log10(q.parallax_mas) - 10).to_numpy()
    w = np.log(np.exp(-.5 * ((16.6279 + 5 * np.log10(GRID) - 10)[:, None] - M[None]) ** 2 / .12 ** 2).sum(1) + 1e-9) + np.log(density(1 / GRID)) - 4 * np.log(GRID); return w - w.max(), len(q)
def weight(d, distance):
    if distance == "positions": return d["w"]
    x, y = (np.log(BRIGHT.parallax_mas), BRIGHT.ln_weight) if distance == "entry" else (np.log(GRID), similar()[0]); return d["w"] * np.exp(np.interp(np.log(d["plx"]), x, y, left=-99, right=-99)) * d["plx"]

# ---- the CFHT images: every star is measured against the stars around it, never against itself
METHODS = {"Moffat profile": ("x_moffat", "y_moffat"), "weighted mean": ("x_weighted", "y_weighted")}
def offsets(t, ids, cx, cy, radius=1000, degree=3, magnitude=False):
    c = (t.BP_RP - 1.2).to_numpy(); ref = np.array(t.G.between(15.4, 18.8) & (t.ruwe < 1.2) & (t.gaia_multi_peak <= 5) & (t.light_of_neighbours < .03) & (t.fit_chi2 < t.fit_chi2[t.G < 18].median() * 2) & (t.source_id != STAR))
    T = t[["gaia_east_mas", "gaia_north_mas"]].to_numpy(); W0 = 1 / np.array((t.centre_error_pix * 185) ** 2 + (t.motion_error_mas_yr * 5.73) ** 2 + 9); out = {}
    for i in np.flatnonzero(t.source_id.isin(ids)):
        dx, dy = (t[cx] - t[cx][i]).to_numpy() / 1000, (t[cy] - t[cy][i]).to_numpy() / 1000; d = np.hypot(dx, dy) * 1000; k0 = ref & (d < radius) & (np.arange(len(t)) != i); k = k0
        B = np.array([dx ** a * dy ** b for a in range(degree + 1) for b in range(degree + 1 - a)] + [c - c[i], c ** 2 - c[i] ** 2] + ([t.G - t.G[i]] if magnitude else [])).T; W = np.sqrt(W0 * np.exp(-.5 * (1.5 * d / radius) ** 2))[:, None]
        for _ in range(8):
            r = B @ np.linalg.lstsq(B[k] * W[k], T[k] * W[k], rcond=None)[0] - T; new = k0 & (abs(r / (1.4826 * np.median(abs(r[k]), 0))) < 4).all(1)
            if (new == k).all(): break
            k = new
        out[int(t.source_id[i])] = np.r_[r[i], k.sum()]
    return out

def cfht():
    im = [q.reset_index(drop=True) for _, q in STARS.groupby("image")]; a = im[0]; q = a[a.G.between(15.9, 17.3) & (a.ruwe < 1.2) & (a.gaia_multi_peak <= 5) & (a.light_of_neighbours < .05) & a.source_id.isin(im[1].source_id) & a.x_moffat.between(200, 1900) & a.y_moffat.between(300, 4300) & (a.source_id != STAR)]
    ids = [STAR, *q.source_id]; O = {m: [offsets(t, ids, *METHODS[m]) for t in im] for m in METHODS}
    val = np.array([[[O[m][j][i][:2] for i in ids] for j in (0, 1)] for m in METHODS])                    # method, image, star, east/north
    each = val.mean(0); both = each.mean(0); table = pd.DataFrame(dict(source_id=ids, G=[a.G[a.source_id == i].iloc[0] for i in ids], nearest_gaia_star_arcsec=[a.nearest_gaia_star_arcsec[a.source_id == i].iloc[0] for i in ids], east_mas=both[:, 0], north_mas=both[:, 1], east_moffat=val[0].mean(0)[:, 0], east_weighted=val[1].mean(0)[:, 0]))
    table["group"] = np.where(table.source_id == STAR, "This star", np.where(table.nearest_gaia_star_arcsec < 2, "Ordinary stars with another star within 2 arcsec", "Ordinary stars")); table.iloc[::-1].round(3).to_csv(own("chart.csv"), index=False)
    clean, blend = table[table.group == "Ordinary stars"], table[table.group.str.endswith("arcsec")]; vary = [np.mean([offsets(t, [STAR], *METHODS[m], r, g, k)[STAR][:2] for t in im], 0) for m in METHODS for r, g in ((700, 2), (1000, 2), (1000, 3), (1500, 3)) for k in (False, True)]
    s = STARS[STARS.source_id == STAR]; gaia = s[["gaia_east_mas", "gaia_north_mas"]].to_numpy(); near = [i for i in a.source_id if i == 5626179528799057024]; eq = np.mean([offsets(t, near, *METHODS[m])[near[0]][:2] for m in METHODS for t in im], 0) if near else None
    hid = pd.read_csv(own("hidden_star_search.csv")); x = hid[hid.source_id == STAR]; z = (x.light_percent - x.same_for_24_ordinary_stars_percent) / x.their_scatter_percent
    res = dict(offset_from_gaia_straight_path_mas=dict(image_1=each[0, 0].round(2).tolist(), image_2=each[1, 0].round(2).tolist(), mean=both[0].round(2).tolist()), by_method_east_mas={m: round(float(val[k].mean(0)[0, 0]), 2) for k, m in enumerate(METHODS)},
        range_over_16_choices_mas=[np.min(vary, 0).round(2).tolist(), np.max(vary, 0).round(2).tolist()], reference_stars=[int(O["Moffat profile"][j][STAR][2]) for j in (0, 1)],
        ordinary_stars=dict(n=len(clean), scatter_mas=clean[["east_mas", "north_mas"]].std().round(2).tolist(), largest_east_mas=round(float(clean.east_mas.abs().max()), 2)),
        stars_with_a_neighbour_within_2_arcsec=blend[["source_id", "nearest_gaia_star_arcsec", "east_moffat", "east_weighted"]].astype({"source_id": str}).round(2).to_dict("records"), equal_star_7_8_arcsec_away_mas=None if eq is None else eq.round(2).tolist(),
        peak_counts=s.peak_counts.astype(int).tolist(), saturation_counts=63491, hidden_star_search=dict(largest_excess_sigma=round(float(z.max()), 1), at_arcsec=float(x.separation_arcsec[z.idxmax()]), largest_light_percent_beyond_0_6_arcsec=round(float(x.light_percent[x.separation_arcsec >= .6].max()), 2)))
    return res, gaia + each[:, 0]

def positions(p, east=2., north=3., rows=(0, 1)): r = list(rows); I = np.eye(len(r)); return [(YEARS[r] - 2017.5, p[r, 0], p[r, 1], PE[r], PN[r], I * 1.1 ** 2 + east ** 2, I * 1.6 ** 2 + north ** 2)]
def others(lco=True, atlas=True, shared=6.7, grow=1.):
    out = []; q = IMAGES[IMAGES.survey == "lco"]; V = np.eye(len(q)) * 64 + 25; f = lambda q, X, Y: (q.t_jyear.to_numpy() - 2017.5, q.x_mas.to_numpy(), q.y_mas.to_numpy(), q.pa.to_numpy(), q.pd.to_numpy(), X, Y)
    if lco: out.append(f(q, V, V))
    if atlas: X, Y = (ATLAS[[f"cov_{v}_{j + 1}" for j in range(len(ATLAS))]].to_numpy() for v in "xy"); out.append(f(ATLAS, *((c + c.T) / 2 * grow ** 2 + shared ** 2 for c in (X, Y))))
    return out

def mass_case(job): name, passes, images, distance, m1, plx = job; d = Model(passes, images, plx).draws(m1); return name, distance, row(d, weight(d, distance))

# ---- what does Gaia alone expect in the images?
def expected(ranges=((1.2, 2.2), (3, 5), (10, 30))):
    m = Model(); d = m.draws(k=16, seed=5); pf, E, N, y = m.raw; F = m.F; Fi = np.linalg.pinv(F); L = np.linalg.cholesky(np.linalg.inv(F.T @ F)); b0 = np.linalg.lstsq(np.c_[F, pf], y, rcond=None)[0]; t = YEARS.mean() - 2017.5; rng = np.random.default_rng(1); out = {}
    for lo, hi in ranges:
        k = np.flatnonzero((d["M"] >= lo) & (d["M"] < hi) & (d["w"] > 0)); k = rng.choice(k, 3000, p=d["w"][k] / d["w"][k].sum()); v = []
        for j in k:
            P, e, tp = d["P"][j], d["e"][j], d["tp"][j]; X, Y = m.xy(P, e, tp); p, A, B, C, G = d["b"][j]; c = Fi @ (y - pf * p - E @ (B * X[0] + G * Y[0]) - N @ (A * X[0] + C * Y[0])) + L @ rng.normal(size=4); u = kepler(np.array([2 * np.pi * (t - tp) / P]), np.array([e]))[0]
            v.append(c[0] + c[2] * t + B * (np.cos(u) - e) + G * np.sqrt(1 - e * e) * np.sin(u) + p * PE[0] - b0[0] - b0[2] * t - b0[4] * PE[0])
        out[f"{lo} to {hi} Suns"] = np.percentile(v, (16, 50, 84)).round(1).tolist()
    return out

# ---- best orbit for a companion of a given pull: a = reach * parallax * period^(2/3)
reach = lambda M, m1=STAR_MASS: M / (m1 + M) ** (2 / 3)
def ordinary_reach(n, power, m1=STAR_MASS): x = np.linspace(.05, m1, 400); l = n * (x / m1) ** power; return float(((n * x + m1) ** (1 / 3) * abs(n * x / (m1 + n * x) - l / (1 + l))).max())
def held(job):
    images, R = job; m = Model(images=images); rng = np.random.default_rng(7); P = np.exp(rng.uniform(np.log(3.5), np.log(80), 40000)); e = rng.uniform(0, .9, len(P)); tp = 2.5 + np.minimum(P, 30) * (rng.random(len(P)) - .5); c, b, _ = m.solve(P, e, tp); a = size(b)[0]; ci = size(b)[1]; o = np.argsort(c + 40 * np.log(a / np.maximum(b[:, 0], .05) / P ** (2 / 3) / R) ** 2)
    def cost(q):
        P, e, plx, ci = np.exp(q[0]), .985 / (1 + np.exp(-q[1])), np.exp(q[3]), np.tanh(q[4])
        if not .5 < P < 1000 or not .02 < plx < 2: return 1e9
        H, r = m.normal(P, e, q[2]); a = R * plx * P ** (2 / 3); cw, sw, cO, sO = np.cos(q[5]), np.sin(q[5]), np.cos(q[6]), np.sin(q[6]); b = np.array([plx, a * (cw * cO - sw * sO * ci), a * (cw * sO + sw * cO * ci), a * (-sw * cO - cw * sO * ci), a * (-sw * sO + cw * cO * ci)]); return float(m.yy - 2 * r[0] @ b + b @ H[0] @ b)
    best = 1e9
    for lo, hi in ((3.5, 6), (6, 8), (8, 13), (13, 80)):
        for j in [j for j in o if lo <= P[j] < hi][:2]:
            A, B, F, G = b[j][1:]; u, v = np.arctan2(B - F, A + G), np.arctan2(B + F, A - G); q = np.r_[np.log(P[j]), -np.log(.985 / np.clip(e[j], .01, .97) - 1), tp[j], np.log(np.clip(b[j, 0], .1, 1)), np.arctanh(np.clip(ci[j], -.98, .98)), (u - v) / 2, (u + v) / 2]
            for _ in range(2): z = minimize(cost, q, method="Powell", options=dict(xtol=1e-4, ftol=1e-7, maxiter=2500)); q = z.x
            best = min(best, float(z.fun))
    return best

def main():
    save = lambda f, x: (json.dump(x, open(own(f), "w"), indent=1), print(f, json.dumps(x, indent=1)))
    pos, p = cfht(); pos["expected_east_mas_from_gaia_alone_by_companion_mass"] = expected(); save("position.json", pos)
    A = {"Gaia alone": [], "Gaia and our CFHT position": positions(p), "all images": positions(p) + others()}; orb = {}
    for k, im in A.items():
        m = Model(images=im); b = m.best(); s = {f"smooth curve, degree {g}": m.smooth(g) for g in (2, 3, 4, 5, 6)}
        orb[k] = dict(values=m.n, chi2_straight=round(m.straight(), 1), chi2_orbit=round(b[0], 1), best_period_yr=sig(b[1]), eccentricity=sig(b[2]), chi2_and_parameters_smooth={g: [round(c, 1), n] for g, (c, n) in s.items()}, bic_best_smooth_minus_orbit=round(min(c - b[0] + (n - 12) * np.log(m.n) for c, n in s.values()), 1))
    f = lambda P: min(Model().solve(*np.array([(P, e, x * P) for e in np.arange(0, .98, .03) for x in np.arange(60) / 60]).T)[0]); orb["Gaia alone"]["chi2_at_period_yr"] = {P: round(float(f(P)), 1) for P in (4, 5, 6, 10, 20, 50, 200)}; save("orbit.json", orb)
    G = PASSES; odd, even = G.iloc[::2], G.iloc[1::2]; C, S = "Gaia and our CFHT position", "similar"; doubt = positions(p, 3., 4.5) + others(shared=50., grow=1.5)
    jobs = [(k, None, im, d, STAR_MASS, None) for k, im in A.items() for d in ("positions", S, "entry")] + [("Gaia, Las Cumbres and ATLAS, no CFHT", None, others(), S, STAR_MASS, None), ("all images, doubted", None, doubt, S, STAR_MASS, None)]
    jobs += [(C + n, g, im, S, m1, None) for n, g, im, m1 in ((", errors doubled", None, positions(p, 4., 6.), 1.2), (", image 1 only", None, positions(p, rows=(0,)), 1.2), (", image 2 only", None, positions(p, rows=(1,)), 1.2), (", odd Gaia passes", odd, A[C], 1.2), (", even Gaia passes", even, A[C], 1.2), (", without the pass of December 2019", G[abs(G.t - 2.42) > .015], A[C], 1.2), (", star of 1.0 Suns", None, A[C], 1.0), (", star of 1.5 Suns", None, A[C], 1.5))]
    jobs += [(f"{k}, parallax held at {x} mas", None, A[k], "positions", STAR_MASS, x) for k in (C, "all images") for x in (.25, .3, .355, .4, .435)]
    H = [(A[k], reach(M)) for k in A for M in (1.4, 2, 3, 5)]; O = [(A[k], ordinary_reach(n, q)) for k in (C, "all images") for n in (1, 2, 3) for q in (3.5, 4.5)]
    with ProcessPoolExecutor(2) as pool: R = list(pool.map(mass_case, jobs)); h = list(pool.map(held, H + O))
    w, n = similar(); c = np.cumsum(np.exp(w) * np.gradient(GRID)); w2, n2 = similar(300, .4); c2 = np.cumsum(np.exp(w2) * np.gradient(GRID)); at = lambda c: [sig(GRID[np.searchsorted(c, x * c[-1])]) for x in (.16, .5, .84)]
    out = dict(parallax_from_similar_stars_mas=dict(stars=n, value=at(c), wider_choice=dict(stars=n2, value=at(c2))), mass={}); [out["mass"].setdefault(a, {}).__setitem__(b, r) for a, b, r in R]
    base = {k: orb[k]["chi2_orbit"] for k in A}; hh = iter(h); out["chi2_rise_for_a_dark_companion_of"] = {k: {str(M): round(next(hh) - base[k], 1) for M in (1.4, 2, 3, 5)} for k in A}
    out["chi2_rise_for_ordinary_stars_instead"] = {k: {f"{n} star" + "s" * (n > 1): round(min(next(hh), next(hh)) - base[k], 1) for n in (1, 2, 3)} for k in (C, "all images")}; save("mass.json", out)

if __name__ == "__main__": main()
