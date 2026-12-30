#!/usr/bin/env python3
"""Orbit, distance and mass of the dark companion of Gaia DR4 5703765158055858944.
Run  python3 audit.py  for everything (about 12 minutes), or name the parts: orbit distance mass planted.
Needs numpy, scipy and pandas. Reads the tables in this folder and the image positions of the entry."""
import json, os, sys
for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[k] = "1"      # same rounding on every run
import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.stats import qmc
HERE = os.path.dirname(os.path.abspath(__file__)); YR = 365.25; path = lambda f: os.path.join(HERE, f)
ENTRY = os.path.join(HERE, "../../../../code/gaia-dr4-5703765158055858944-dark-companion/ground_positions.csv")      # image positions measured by the author of the entry
OFFSET = .05786                                      # mas, added to Gaia's parallax (minus its tentative_parallax_bias for this star)
PAIR, OTHER, FOUR = [40, 41], [15, 40], [15, 19, 40, 66]      # passes left out: as in the entry; as chosen by two other analyses; harshest cut (counting from 0)
STAR_MASS, G, COLOUR = .8, 17.8888, .98694; Y_PLX, Y_ERR = .337, .0324       # the star; parallax of the neighbour, corrected, error as in the entry
Q = (.135, 2.5, 16, 50, 84, 97.5)

def save(f, d): json.dump(d, open(path(f), "w"), indent=1); print("wrote", f)
def rnd(x, n=2): return [round(float(v), n) for v in np.atleast_1d(x)]
def quantiles(v, w, q=Q): o = np.argsort(v); c = np.cumsum(w[o]); return v[o][np.minimum(np.searchsorted(c, np.array(q) / 100 * c[-1]), len(v) - 1)]
def kepler(M, e):
    M = (M + np.pi) % (2 * np.pi) - np.pi; E = M + np.sign(M) * .85 * e
    for _ in range(12): f = E - e * np.sin(E) - M; g = 1 - e * np.cos(E); d = f / g; E = E - f / (g - .5 * d * e * np.sin(E))
    return E
def dark_mass(f, m1):
    """M2 from M2^3 / (M1 + M2)^2 = f"""
    m = (f + m1) ** 2 / f + f
    for _ in range(60): m = m - (m ** 3 - f * (m1 + m) ** 2) / (3 * m * m - 2 * f * (m1 + m))
    return m
def images(surveys=("ps1", "decam")): g = pd.read_csv(ENTRY); return g[g.survey.isin(surveys)]
def gaia(drop=PAIR): d = pd.read_csv(path("gaia_passes.csv")); return d.iloc[np.setdiff1d(np.arange(len(d)), drop)]

class Model:
    """Positions, motion and shared errors are integrated out; chi2 is then quadratic in parallax and four orbit constants."""
    def __init__(s, d, g=None):
        p = np.radians(d.scan_angle_deg.to_numpy()); t = d["days_from_2017.5"].to_numpy() / YR; e = d.error_mas.to_numpy(); S, C = np.sin(p), np.cos(p)
        parts = [(t, np.c_[S, C, S * t, C * t] / e[:, None], d.parallax_factor.to_numpy() / e, np.diag(S / e), np.diag(C / e), (d.position_mas + OFFSET * d.parallax_factor).to_numpy() / e)]
        shared = dict(ps1=(2.7, 2.7, 0.), decam=(1., 1.7, 3.))                         # mas: whole survey, season, night (from the entry)
        for name, q in ([] if g is None else g.groupby("survey", sort=False)):
            m = len(q); t = q.t_jyear.to_numpy() - 2017.5; o, z = np.ones(m), np.zeros(m); a, b, c = shared[name]; same = lambda k: q[k].to_numpy()[:, None] == q[k].to_numpy()[None]
            V = a ** 2 + b ** 2 * same("season") + c ** 2 * same("night"); V = np.block([[V, 0 * V], [0 * V, V]]); V[np.diag_indices(2 * m)] += np.tile(q.sig_mas.to_numpy() ** 2, 2)
            for band in q.band.unique(): u = 30 * np.r_[(q.band == band) * q.zx, (q.band == band) * q.zy]; V += np.outer(u, u)
            L = np.linalg.cholesky(V); w = lambda v: np.linalg.solve(L, v); I = np.eye(m)
            parts.append((t, w(np.c_[np.r_[o, z], np.r_[z, o], np.r_[t, z], np.r_[z, t]]), w(np.r_[q.pa, q.pd]), w(np.r_[I, 0 * I]), w(np.r_[0 * I, I]), w(np.r_[q.x_mas, q.y_mas])))
        s.t = np.concatenate([x[0] for x in parts]); n = sum(len(x[5]) for x in parts); E, N = np.zeros((2, n, len(s.t))); i = j = 0
        for t, _, _, a, b, y in parts: E[i:i + len(y), j:j + len(t)] = a; N[i:i + len(y), j:j + len(t)] = b; i += len(y); j += len(t)
        F, pf, y = (np.concatenate([x[k] for x in parts]) for k in (1, 2, 5)); s.values = n; s.raw = F, pf, E, N, y; q = np.linalg.qr(F)[0]; s.free = lambda v: v - q @ (q.T @ v)
        s.E, s.N, s.pf = s.free(E), s.free(N), s.free(pf); s.EE, s.EN, s.NN, s.pE, s.pN, s.pp = s.E.T @ s.E, s.E.T @ s.N, s.N.T @ s.N, s.E.T @ s.pf, s.N.T @ s.pf, s.pf @ s.pf; s.set(y)
    def set(s, y): y = s.free(y); s.yE, s.yN, s.yp, s.yy = s.E.T @ y, s.N.T @ y, s.pf @ y, y @ y
    def straight(s): return s.yy - s.yp ** 2 / s.pp
    def xy(s, P, e, tp): P, e, tp = (np.atleast_1d(np.asarray(v, float))[:, None] for v in (P, e, tp)); E = kepler(2 * np.pi * (s.t - tp) / P, e); return np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)
    def normal(s, P, e, tp):
        X, Y = s.xy(P, e, tp); H, r = np.empty((len(X), 5, 5)), np.empty((len(X), 5)); H[:, 0, 0], r[:, 0] = s.pp, s.yp; side = [(X, "N"), (X, "E"), (Y, "N"), (Y, "E")]; K = dict(NN=s.NN, EE=s.EE, EN=s.EN, NE=s.EN.T)
        for i, (u, a) in enumerate(side, 1):
            H[:, 0, i] = H[:, i, 0] = u @ (s.pN if a == "N" else s.pE); r[:, i] = u @ (s.yN if a == "N" else s.yE)
            for j, (v, b) in enumerate(side[i - 1:], i): H[:, i, j] = H[:, j, i] = ((u @ K[a + b]) * v).sum(1)
        return H, r
    def solve(s, P, e, tp): H, r = s.normal(P, e, tp); b = np.linalg.solve(H, r[..., None])[..., 0]; return s.yy - (r * b).sum(1), b, H
    def draws(s, k=17, each=30, seed=1, m1=STAR_MASS, P0=3., P1=40., cut=24):
        """Weighted draws. Priors flat in ln period, eccentricity, phase, orientation, ln companion mass and ln parallax."""
        u = qmc.Sobol(3, scramble=True, seed=seed).random_base2(k); rng = np.random.default_rng(seed); P = P0 * (P1 / P0) ** u[:, 0]; e = .985 * u[:, 1]; tp = P * (u[:, 2] - .5)
        c, b, H = (np.concatenate(v) for v in zip(*[s.solve(P[i:i + 4096], e[i:i + 4096], tp[i:i + 4096]) for i in range(0, len(P), 4096)])); ok = np.flatnonzero(c < c.min() + cut)
        L = np.linalg.cholesky(np.linalg.inv(H[ok])); b = (b[ok][:, None] + np.einsum("nij,nkj->nki", L, rng.standard_normal((len(ok), each, 5)))).reshape(-1, 5); lw = np.repeat(-.5 * (c[ok] + np.linalg.slogdet(H[ok])[1]), each); P, e, tp = (np.repeat(v[ok], each) for v in (P, e, tp))
        m = b[:, 0] > .05; b, lw, P, e, tp = b[m], lw[m], P[m], e[m], tp[m]; a, ci = size(b); plx = b[:, 0]; f = (a / plx) ** 3 / P ** 2; M = dark_mass(f, m1)
        lw += np.log((m1 + M) / ((M + 3 * m1) * a ** 4 * np.maximum(1 - ci ** 2, 1e-9))) - np.log(plx); w = np.exp(lw - lw.max()); return dict(P=P, e=e, tp=tp, b=b, a=a, ci=ci, plx=plx, f=f, M=M, w=w)
def size(b): A, B, F, G_ = np.asarray(b).T[1:]; u, v = np.hypot(A + G_, B - F) / 2, np.hypot(A - G_, B + F) / 2; a = u + v; return a, (u * u - v * v) / a ** 2

# ---------------------------------------------------------------- distance from real stars of the same colour
GRID = np.geomspace(.1, 1.5, 700)                     # parallax, mas
def star_density(d, l=np.radians(243.32), b=np.radians(12.26)):
    """Thin + thick disc (scale heights 0.3 and 0.9 kpc, lengths 2.6 and 2.5 kpc, 10% thick)."""
    x = d * np.cos(b); R = np.sqrt(8.2 ** 2 + x ** 2 - 2 * 8.2 * x * np.cos(l)); z = abs(d * np.sin(b) + .02); return np.exp(-(R - 8.2) / 2.6 - z / .3) + .1 * np.exp(-(R - 8.2) / 2.5 - z / .9)
def colour_sample(sample="near", quality=10., colour=COLOUR):
    q = pd.read_csv(path("same_colour_stars.csv")); q = q[(q["sample"] == sample) & (abs(q.BP_RP - colour) < .03) & (q.parallax_mas > quality * q.parallax_error_mas)]; return (q.G + 5 * np.log10(q.parallax_mas) - 10).to_numpy()
def weight_from_stars(M): m = G + 5 * np.log10(GRID) - 10; return with_density(np.log(np.exp(-.5 * ((m[:, None] - M[None]) / .12) ** 2).sum(1) + 1e-9))
def with_density(lnphi): w = lnphi + np.log(star_density(1 / GRID)) - 4 * np.log(GRID); return w - w.max()          # ln weight per unit parallax
def apply(d, lnw=None, neighbour=False):
    w = d["w"].copy()
    if lnw is not None: w *= np.exp(np.interp(np.log(d["plx"]), np.log(GRID), lnw, left=-99, right=-99) + np.log(d["plx"]))
    if neighbour: w *= np.exp(-.5 * ((d["plx"] - Y_PLX) / Y_ERR) ** 2)
    return w

# ================================================================ orbit
def part_orbit():
    """Is the orbit real, and how well is it known? Writes orbit.json (about 1 minute)."""
    def best(m):
        out = []
        for P, e, tp in ((7.5, .58, -1.35), (6, .45, -1.3), (10, .67, -1.2), (20, .8, -1.15), (40, .88, -1.1)):
            f = lambda q: float(m.solve(np.exp(q[0]), q[1], q[2])[0][0]) if .5 < np.exp(q[0]) < 200 and 0 <= q[1] < .985 else 1e9; r = np.r_[np.log(P), e, tp]
            for _ in range(2): r = minimize(f, r, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-4, maxiter=900)).x
            out.append((f(r), np.exp(r[0]), r[1], r[2]))
        c, P, e, tp = min(out); _, b, H = m.solve(P, e, tp); a, ci = size(b); return dict(values=m.values, chi2_straight=rnd(m.straight(), 1)[0], chi2_orbit=rnd(c, 1)[0], period_yr=rnd(P)[0], e=rnd(e, 3)[0], size_mas=rnd(a[0])[0], inclination=rnd(np.degrees(np.arccos(ci[0])), 1)[0], parallax=rnd(b[0, 0], 3)[0], parallax_error=rnd(np.linalg.inv(H[0])[0, 0] ** .5, 3)[0])
    out = {}; g = images()
    for name, drop in (("as_entry", PAIR), ("rows_16_41_out", OTHER), ("four_out", FOUR), ("none_out", [])): out["all_data_" + name] = best(Model(gaia(drop), g)); print(name, out["all_data_" + name])
    m = Model(gaia()); out["gaia_only"] = best(m); print("Gaia", out["gaia_only"]); at = {}
    for P in (5, 6, 7.4, 10, 20, 50):
        grid = [(P, e, ph * P) for e in np.arange(0, .98, .02) for ph in np.arange(100) / 100]; at[P] = [rnd(x.solve(*np.array(grid).T)[0].min(), 1)[0] for x in (m, Model(gaia(), g))]
    out["chi2_at_period_gaia_and_all"] = at; print(at)
    # scrambled passes: shuffle the leftovers of the straight path, search 0.3 to 40 years again
    grid = np.array([(P, e, ph * P) for P in np.r_[np.geomspace(.3, 2, 60), np.geomspace(2.1, 40, 40)] for e in (0, .35, .65) for ph in np.arange(10) / 10]).T; real = m.solve(*grid)[0].min()
    F, pf, E, N, y = m.raw; A = np.c_[F, pf]; fit = A @ np.linalg.lstsq(A, y, rcond=None)[0]; rng = np.random.default_rng(3); low = []
    for _ in range(300): m.set(fit + (y - fit)[rng.permutation(len(y))]); low.append(m.solve(*grid)[0].min())
    out["scrambled"] = dict(trials=300, real_chi2_same_grid=rnd(real, 1)[0], lowest_scrambled=rnd(min(low), 1)[0], median_scrambled=rnd(np.median(low), 1)[0]); print(out["scrambled"])
    save("orbit.json", out)

# ================================================================ distance
def part_distance():
    """How far is the star? Its brightness against real stars of its colour, and the star next to it. Writes distance.json (seconds)."""
    def summary(w): c = np.cumsum(np.exp(w) * np.gradient(GRID)); return rnd(GRID[np.searchsorted(c, np.array([.025, .16, .5, .84, .975]) * c[-1])], 3)
    out = {}; needed = G + 5 * np.log10(.56) - 10
    cases = dict(main=colour_sample(), any_parallax_quality=colour_sample(quality=0), far_sample=colour_sample("far"), colour_0p03_bluer=colour_sample(colour=COLOUR - .03), colour_0p03_redder=colour_sample(colour=COLOUR + .03))
    out["parallax_2.5_16_50_84_97.5"] = {k: dict(stars=len(M), parallax=summary(weight_from_stars(M))) for k, M in cases.items()}
    out["main_sequence_median"] = rnd(np.median(cases["main"][cases["main"] > 4]))[0]; out["brightness_needed_at_0.56_mas"] = rnd(needed)[0]
    out["share_that_faint"] = {f"parallax over error above {q}": [int((colour_sample(quality=q) > needed).sum()), len(colour_sample(quality=q))] for q in (0, 10, 20)}
    out["far_sample_faint_limit"] = rnd([17.3 + 5 * np.log10(p) - 10 for p in (.5, .68)]); out["metal_poor_dwarf"] = summary(with_density(-.5 * ((G + 5 * np.log10(GRID) - 10 - 6.5) / .35) ** 2))
    for k, v in out.items(): print(k, v)
    # the neighbour: motion of the centre of mass against the motion of the other star
    m = Model(gaia(), images()); d = m.draws(k=15, each=8, seed=5); w = apply(d, weight_from_stars(cases["main"])); rng = np.random.default_rng(6); pick = rng.choice(len(w), 1500, p=w / w.sum()); F, pf, E, N, y = m.raw; Fi = np.linalg.pinv(F); L = np.linalg.cholesky(np.linalg.inv(F.T @ F)); pm = []
    for j in pick:
        X, Y = m.xy(d["P"][j], d["e"][j], d["tp"][j]); p, A, B, FF, GG = d["b"][j]; pm.append((Fi @ (y - pf * p - E @ (B * X[0] + GG * Y[0]) - N @ (A * X[0] + FF * Y[0])) + L @ rng.normal(size=4))[2:4])
    mu, cov = np.mean(pm, 0), np.cov(np.array(pm).T); other = np.array([-4.2017, 3.0351]); chi = lambda v: np.einsum("...i,ij,...j", v - mu, np.linalg.inv(cov + np.eye(2) * .016 ** 2), v - mu)
    s = pd.read_csv(path("stars_with_similar_motion.csv")); k = chi(s[["pmra", "pmdec"]].to_numpy()) < chi(other); fit = abs(s.plx - .40) < 2 * np.hypot(s.parallax_error, .05); area = (8.76 / 7200) ** 2
    out["centre_motion"] = dict(east=rnd([mu[0], cov[0, 0] ** .5], 3), north=rnd([mu[1], cov[1, 1] ** .5], 3), difference_mas_yr=rnd(np.hypot(*(other - mu)), 3)[0], chi2_2_values=rnd(chi(other))[0])
    out["unrelated_star_by_chance"] = dict(motion=rnd(k.sum() * area, 5)[0], motion_and_parallax=rnd((k & fit).sum() * area, 5)[0]); p = pd.read_csv(path("close_pairs.csv")); real = {}
    for lo, hi in ((0, .15), (0, .2), (0, .3), (.08, .26)):
        q = p[p.motion_difference.between(lo, hi)]; q = q if lo == 0 else q[q.parallax_difference.between(.05, .22)]; n = int(q.separation_arcsec.between(6, 12).sum()); c = (q.separation_arcsec > 25).sum() / (60 ** 2 - 25 ** 2) * (12 ** 2 - 6 ** 2); real[f"motion differs by {lo} to {hi}"] = dict(found=n, by_chance=rnd(c, 1)[0], share_real=rnd(1 - c / n)[0])
    out["pairs_6_to_12_arcsec"] = real
    for k in ("centre_motion", "unrelated_star_by_chance", "pairs_6_to_12_arcsec"): print(k, out[k])
    save("distance.json", out)

# ================================================================ mass
def part_mass():
    """Mass of a dark companion for each source of the distance; ordinary stars instead. Writes mass.json and chart.csv (about 3 minutes)."""
    LN = dict(brightness=weight_from_stars(colour_sample()), metal_poor=with_density(-.5 * ((G + 5 * np.log10(GRID) - 10 - 6.5) / .35) ** 2))
    CASES = dict(positions_only=(None, False), brightness=(LN["brightness"], False), neighbour=(None, True), both=(LN["brightness"], True), metal_poor_dwarf=(LN["metal_poor"], False))
    def many(m, m1=STAR_MASS, seeds=(1, 2)): D = [m.draws(seed=s, m1=m1) for s in seeds]; return {k: np.concatenate([d[k] for d in D]) for k in ("P", "e", "plx", "M", "w")}
    def row(d, lnw, nb):
        w = apply(d, lnw, nb); M = d["M"]; rare = w * np.where(M > 3, .01, 1); f = lambda v, x: float(v[M < x].sum() / v.sum())
        return dict(mass=rnd(quantiles(M, w)), below_2=round(f(w, 2), 5), below_3=round(f(w, 3), 5), below_3_if_heavier_are_100_times_rarer=round(f(rare, 3), 4), parallax=rnd(quantiles(d["plx"], w, (16, 50, 84)), 3))
    g = images(); out = dict(percentiles=Q); D = {}
    for name, drop in (("as_entry", PAIR), ("rows_16_41_out", OTHER), ("four_out", FOUR), ("none_out", [])):
        D[name] = many(Model(gaia(drop), g)); out[name] = {k: row(D[name], *c) for k, c in CASES.items()}; print("==", name); [print("  ", k, v) for k, v in out[name].items()]
    d = D["as_entry"]; out["period_yr_16_50_84"] = rnd(quantiles(d["P"], d["w"], (16, 50, 84))); out["e_16_50_84"] = rnd(quantiles(d["e"], d["w"], (16, 50, 84)))
    for m1 in (.7, .95): e = many(Model(gaia(), g), m1, (3,)); out[f"star_of_{m1}"] = {k: row(e, *CASES[k])["mass"] for k in ("positions_only", "brightness", "both")}
    full = gaia(); n = len(full); t = 2017.5 + full["days_from_2017.5"] / YR
    for name, a, b in (("odd_passes", full.iloc[::2], g), ("even_passes", full.iloc[1::2], g), ("pan_starrs_only", full, images(("ps1",))), ("decam_only", full, images(("decam",))), ("without_closest_approach", full[~t.between(2016., 2016.32)], g)):
        e = many(Model(a, b), seeds=(4,)); out["part_" + name] = {k: row(e, *CASES[k])["mass"] for k in ("positions_only", "brightness")}; print(name, out["part_" + name])
    # ordinary stars, none heavier than the star, with their own light (light ~ mass^p): largest possible orbit of the light, then the best fit that respects it
    m = Model(gaia(), g); start = m.draws(k=14, each=4, seed=9); best = float(m.solve(start["P"], start["e"], start["tp"])[0].min()); order = np.argsort(-start["w"])[:400]; res = {}
    def cost(q, R):
        P, e, plx, ci = np.exp(q[0]), .985 / (1 + np.exp(-q[1])), np.exp(q[3]), np.tanh(q[4]); H, r = m.normal(P, e, q[2]); a = R * plx * P ** (2 / 3); cw, sw, cO, sO = np.cos(q[5]), np.sin(q[5]), np.cos(q[6]), np.sin(q[6])
        b = np.r_[plx, a * np.array([cw * cO - sw * sO * ci, cw * sO + sw * cO * ci, -sw * cO - cw * sO * ci, -sw * sO + cw * cO * ci])]; return float(m.yy - 2 * r[0] @ b + b @ H[0] @ b)
    def first(k):
        A, B, F, G_ = start["b"][k][1:]; s, u = np.arctan2(B - F, A + G_), np.arctan2(B + F, A - G_); return np.r_[np.log(start["P"][k]), -np.log(.985 / start["e"][k] - 1), start["tp"][k], np.log(start["plx"][k] * 1.6), np.arctanh(np.clip(start["ci"][k], -.95, .95)), (s - u) / 2, (s + u) / 2]
    for stars in (1, 2, 3):
        for p in (4, 6, 8):
            q = np.linspace(.05, 1, 400); L = stars * q ** p; x = stars * q; R = ((STAR_MASS * (1 + x)) ** (1 / 3) * (x / (1 + x) - L / (1 + L))).max(); f = 1e9
            for k in order[::80]:
                z = first(k)
                for _ in range(3): z = minimize(cost, z, args=(R,), method="Nelder-Mead", options=dict(maxiter=2500, xatol=1e-4, fatol=1e-3, adaptive=True)).x
                f = min(f, cost(z, R))
            res[f"{stars} star(s), light ~ mass^{p}"] = rnd(f - best, 1)[0]; print(stars, p, round(R, 2), res[f"{stars} star(s), light ~ mass^{p}"], flush=True)
    out["ordinary_stars_chi2_worse_by"] = res; save("mass.json", out)
    # chart: chance (%) that the companion is lighter than each mass
    M = np.round(np.geomspace(1, 30, 60), 3); t = pd.DataFrame(dict(mass=M))
    for k in ("positions_only", "brightness", "both", "metal_poor_dwarf"): w = apply(d, *CASES[k]); o = np.argsort(d["M"]); c = np.cumsum(w[o]) / w.sum(); t[k] = np.round(100 * c[np.minimum(np.searchsorted(d["M"][o], M), len(o) - 1)], 2)
    t.to_csv(path("chart.csv"), index=False); print("wrote chart.csv")

# ================================================================ planted
def part_planted():
    """Plant dark companions of known mass in simulated data with the real dates and errors. Writes planted.json (about 6 minutes)."""
    m = Model(gaia(), images()); F, pf, E, N, y = m.raw; ln = weight_from_stars(colour_sample()); d = m.draws(k=15, each=8, seed=5); w = apply(d, ln); seen = quantiles(d["M"], w, (2.5, 50)); rng = np.random.default_rng(8)
    true = GRID[rng.choice(len(GRID), 60, p=np.exp(ln) * np.gradient(GRID) / (np.exp(ln) * np.gradient(GRID)).sum())]; pick = rng.choice(len(w), 60, p=w / w.sum()); out = dict(real_star_2p5_and_median=rnd(seen), trials_each=60)
    for M in (1.4, 2., 3., 7.):
        R = []
        for s in range(60):
            P, e, tp = d["P"][pick[s]], d["e"][pick[s]], d["tp"][pick[s]]; p = true[s]; a = p * (M ** 3 / (M + STAR_MASS) ** 2 * P * P) ** (1 / 3); ci = rng.uniform(0, 1); o, O = rng.uniform(0, 2 * np.pi, 2); cw, sw, cO, sO = np.cos(o), np.sin(o), np.cos(O), np.sin(O); X, Y = m.xy(P, e, tp)
            m.set(pf * p + E @ (a * (cw * sO + sw * cO * ci) * X[0] + a * (-sw * sO + cw * cO * ci) * Y[0]) + N @ (a * (cw * cO - sw * sO * ci) * X[0] + a * (-sw * cO - cw * sO * ci) * Y[0]) + rng.normal(size=len(y)))
            z = m.draws(k=14, each=12, seed=s); R.append(quantiles(z["M"], apply(z, ln), (2.5, 50, 97.5)))
        R = np.array(R); out[f"true_{M}"] = dict(median_16_50_84=rnd(np.percentile(R[:, 1], (16, 50, 84)), 1), as_heavy_as_seen=int((R[:, 1] >= seen[1]).sum()), true_mass_inside_95=int(((R[:, 0] <= M) & (R[:, 2] >= M)).sum())); print(M, out[f"true_{M}"], flush=True)
    save("planted.json", out)

if __name__ == "__main__":
    for part in sys.argv[1:] or ["orbit", "distance", "mass", "planted"]: globals()["part_" + part]()
