"""Astrometric orbit of Gaia DR4 4384027428613452672 from Gaia DR4 transits and ground-based positions.

Fits a single star and an orbit to the Gaia transits, then an orbit to all positions, finds how much worse the fit gets when the
companion is held at a given mass, draws from the posterior, and tests the DECam images against the orbit predicted without them.  Prints and writes every orbit number of the write-up (results.json).
Needs numpy, scipy and pandas; takes one to three minutes.  Run it from anywhere:  python fit_orbit.py

Units: mas, Julian years, solar masses.  Position, proper motion, refraction and shared survey errors are linear with Gaussian
priors and are integrated out.  That leaves parallax and A, B, F, G at each trial period P, eccentricity e and periastron time tp.

gaia_transits.csv      one row per transit: along-scan position w from RA 249.81416807, Dec +1.16600985 (parallax zero point of -0.0449 mas
                       taken off), its error, scan angle and parallax factor
ground_positions.csv   one row per exposure: x (east) and y (north) from the same point, tied to Gaia by nearby reference stars; pa, pd
                       parallax factors; zx, zy direction of the refraction term; for DECam also the image, the spot on the chip (place)
                       and the error shared by all images with the star on that spot
absolute_magnitude.csv density of the star's absolute magnitude plus extinction, M_G + A_G, from parallaxes and BP/RP spectra of nearby dwarfs
comparison_stars.csv   the same Gaia fit on 30 nearby stars of like brightness and colour, and on the neighbour 7.2 arcsec away
"""
import json
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import qmc

HERE = Path(__file__).resolve().parent
T0 = 2017.5
G = 17.873255
M1_OF_MG = [3.6, 4.2, 4.7, 5.0, 5.6, 6.1, 6.5, 7.0, 7.5, 8.2], [1.25, 1.1, 1.0, 0.95, 0.87, 0.78, 0.73, 0.68, 0.63, 0.57]      # mass of a dwarf from M_G (Pecaut & Mamajek table)
A_G = 0.16
# errors (mas) that exposures have in common, and a factor on the single errors, from field stars of like brightness around the target; refraction: how far (mas per unit tan z) a band may be off, 50 where not given.
# The star is refracted unusually in the DECam g band, so that band is left free.
SHARED = dict(ps1=dict(offset=3.0, night=4.5, season=1.5), ztf=dict(offset=5.6, night=8.0, season=2.0), sdss=dict(offset=3.5),
              decam=dict(offset=1.0, night=0.7, refraction=dict(g=30.0, VR=10.0, r=4.0, i=3.0, z=3.0, M464=3.0, M490=3.0, M517=3.0)))
SCALE = dict(ps1=1.0, ztf=1.0, sdss=1.0, decam=0.82)
MIDDLE, WINDOW = 1.35, 2.0          # periastron is sought within a year of 2018.85: a scan without this limit puts every acceptable orbit between 2018.5 and 2019.2
REFRACTION = 50.0
# companions per unit ln mass among 1,876 well-measured OpenOrbit v2.4 orbits of main-sequence stars (orbit size known to 10 sigma or better); only two of those are above 2 solar masses, so the
# numbers there are rough, and flat above 2.7
POPULATION = [.8, 1.0, 1.2, 1.4, 1.6, 1.85, 2.25, 2.7, 200.], [4500., 4155., 2100., 797., 344., 92., 8., 5., 5.]


def blocks(use=("gaia", "ps1", "ztf", "sdss", "decam"), keep=None, inflate=1.0):
    d = pd.read_csv(HERE / "gaia_transits.csv"); d = d if keep is None else d[keep(d)]; a = np.radians(d.scan_angle_deg.to_numpy()); s, c, t = np.sin(a), np.cos(a), d.t_jyear.to_numpy() - T0
    out = [dict(name="gaia", t=t, y=d.w_mas.to_numpy(), F=np.column_stack([s, c, t * s, t * c]), plx=d.parallax_factor.to_numpy(), east=s, north=c, sig=d.sig_mas.to_numpy(), U=np.zeros((len(d), 1)))]
    h = pd.read_csv(HERE / "ground_positions.csv")
    for name in use:
        if name == "gaia":
            continue
        q = h[h.survey == name].reset_index(drop=True); n = len(q); t, o, z = q.t_jyear.to_numpy() - T0, np.ones(n), np.zeros(n); U = []; e = SHARED[name]
        groups = [(o > 0, e["offset"])] + [(q.night == k, e["night"]) for k in sorted(set(q.night)) if "night" in e] + [(q.season == k, e["season"]) for k in sorted(set(q.season)) if "season" in e]
        groups += [((q.season == k) & (q.band == b), e["season_band"]) for k in sorted(set(q.season)) for b in sorted(set(q.band)) if "season_band" in e]
        groups += [(q.place == k, q.place_err_mas[q.place == k].iloc[0]) for k in sorted(set(q.place.dropna()))]
        for m, w in groups:
            v = np.asarray(m, float) * w
            if v.any():
                U += [np.r_[v, z], np.r_[z, v]]
        U += [e.get("refraction", {}).get(b, REFRACTION) * np.r_[(q.band == b) * q.zx, (q.band == b) * q.zy] for b in sorted(set(q.band))]
        out.append(dict(name=name, t=np.r_[t, t], y=np.r_[q.x_mas, q.y_mas], F=np.column_stack([np.r_[o, z], np.r_[z, o], np.r_[t, z], np.r_[z, t]]), plx=np.r_[q.pa, q.pd], east=np.r_[o, z], north=np.r_[z, o], sig=inflate * SCALE[name] * np.tile(q.sig_mas, 2), U=np.column_stack(U)))
    return [b for b in out if b["name"] in use]


def kepler(M, e):
    M = (M + np.pi) % (2 * np.pi) - np.pi; E = M + np.sign(M) * 0.85 * e
    for _ in range(60):
        f, g = E - e * np.sin(E) - M, 1 - e * np.cos(E); h = e * np.sin(E); step = f / g; step = f / (g - 0.5 * step * h); E = E - step
        if np.abs(step).max() < 1e-11:
            break
    return E


class Model:
    """Everything the data say, as sums over the distinct times: chi-squared is quadratic in parallax, A, B, F, G at fixed P, e, tp."""

    def __init__(self, blocks):
        parts = []
        for b in blocks:                                             # whiten with the full covariance of the block
            C = np.diag(b["sig"] ** 2) + b["U"] @ b["U"].T; L = np.linalg.cholesky(C); t, i = np.unique(b["t"], return_inverse=True); S = np.zeros((len(i), len(t))); S[np.arange(len(i)), i] = 1
            parts.append((t, np.linalg.solve(L, np.column_stack([b["F"], b["plx"], S * b["east"][:, None], S * b["north"][:, None], b["y"]]))))
        self.names = [b["name"] for b in blocks]; self.edges = np.cumsum([0] + [len(R) for _, R in parts]); self.t = np.concatenate([t for t, _ in parts]); E, N = np.zeros((2, self.edges[-1], len(self.t))); j = 0
        for (t, R), i in zip(parts, self.edges):
            n = len(t); E[i:i + len(R), j:j + n] = R[:, 5:5 + n]; N[i:i + len(R), j:j + n] = R[:, 5 + n:5 + 2 * n]; j += n
        F, plx, y = (np.concatenate([R[:, k] for _, R in parts]) for k in (slice(0, 4), 4, -1)); self.raw = F, plx, E, N, y
        Q = np.linalg.qr(F)[0]; plx, E, N, y = (m - Q @ (Q.T @ m) for m in (plx, E, N, y)); self.yy, self.pp, self.yp = y @ y, plx @ plx, y @ plx
        self.EE, self.EN, self.NN, self.pE, self.pN, self.yE, self.yN = E.T @ E, E.T @ N, N.T @ N, E.T @ plx, N.T @ plx, E.T @ y, N.T @ y; self.chi2_single = self.yy - self.yp ** 2 / self.pp

    def xy(self, P, e, tp):
        P, e, tp = (np.atleast_1d(np.asarray(v, float))[:, None] for v in (P, e, tp)); E = kepler(2 * np.pi * (self.t - tp) / P, e); return np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)

    def normal(self, P, e, tp):
        X, Y = self.xy(P, e, tp); H, r = np.empty((len(X), 5, 5)), np.empty((len(X), 5)); H[:, 0, 0], r[:, 0] = self.pp, self.yp
        side = [(X, "N"), (X, "E"), (Y, "N"), (Y, "E")]; K = dict(NN=self.NN, EE=self.EE, EN=self.EN, NE=self.EN.T)
        for i, (u, a) in enumerate(side, 1):
            H[:, 0, i] = H[:, i, 0] = u @ (self.pN if a == "N" else self.pE); r[:, i] = u @ (self.yN if a == "N" else self.yE)
            for j, (v, b) in enumerate(side[i - 1:], i):
                H[:, i, j] = H[:, j, i] = np.einsum("ij,ij->i", u @ K[a + b], v)
        return H, r

    def solve(self, P, e, tp):
        H, r = self.normal(P, e, tp); b = np.linalg.solve(H, r[..., None])[..., 0]; return self.yy - np.einsum("ij,ij->i", r, b), b, H

    def by_block(self, P, e, tp):
        F, plx, E, N, y = self.raw; X, Y = self.xy(P, e, tp); b = self.solve(P, e, tp)[1][0]; z = y - plx * b[0] - E @ (b[2] * X[0] + b[4] * Y[0]) - N @ (b[1] * X[0] + b[3] * Y[0]); z = z - F @ np.linalg.lstsq(F, z, rcond=None)[0]
        return {n: float(z[i:j] @ z[i:j]) for n, i, j in zip(self.names, self.edges, self.edges[1:])}

    def best(self):
        """Best orbit from several starts: (chi-squared, P, e, tp)."""
        out = []
        for P, e, tp in ((11.5, .87, 1.36), (8, .84, 1.36), (6, .8, 1.4), (4.6, .85, 1.45), (20, .88, 1.36), (40, .93, 1.36), (9.5, .81, 1.36), (15, .92, 1.36)):
            r = np.r_[np.log(P), e, tp]
            for _ in range(2):
                m = minimize(lambda q: self.solve(np.exp(q[0]), q[1], q[2])[0][0] if 1 < np.exp(q[0]) < 500 and 0 <= q[1] < .985 else 1e9, r, method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-6, maxiter=1500)); r = m.x
            out.append((float(m.fun), float(np.exp(r[0])), float(r[1]), float(r[2])))
        return min(out)


def elements(b):
    A, B, F, G = np.asarray(b).T[1:]; u, v = np.hypot(A + G, B - F) / 2, np.hypot(A - G, B + F) / 2; a = u + v
    return a, np.arccos(np.clip((u * u - v * v) / a ** 2, -1, 1)), (np.arctan2(B - F, A + G) - np.arctan2(B + F, A - G)) / 2


def constants(a, ci, w, O):
    cw, sw, cO, sO = np.cos(w), np.sin(w), np.cos(O), np.sin(O); return a * np.array([cw * cO - sw * sO * ci, cw * sO + sw * cO * ci, -sw * cO - cw * sO * ci, -sw * sO + cw * cO * ci])


def dark_mass(f, m1):
    m = (f + m1) ** 2 / f
    for _ in range(80):
        m = m - (m ** 3 - f * (m1 + m) ** 2) / (3 * m * m - 2 * f * (m1 + m))
    return m


TABLE = pd.read_csv(HERE / "absolute_magnitude.csv")


def ln_mg(plx):
    """ln density of M_G + A_G at that parallax, and the star's mass."""
    m = G + 5 * np.log10(plx) - 10; return np.interp(m, TABLE.MG_plus_AG, np.log(np.maximum(TABLE.density, 1e-30)), left=-99, right=-99), np.interp(m - A_G, *M1_OF_MG)


def cost_of_mass(model, draws, masses):
    """Chi-squared (positions and brightness) with the companion held at each mass, everything else free.  Several starts: draws with nearly that mass, and the solutions for the masses next to it."""
    peak = np.log(TABLE.density.max()); w = draws["w"]; near = {}

    def f(q, M):
        P, e, plx = np.exp(q[0]), .985 / (1 + np.exp(-q[1])), np.exp(q[6]); lm, m1 = ln_mg(plx)
        if not 1 < P < 1000:
            return 1e9
        H, r = model.normal(P, e, q[2]); a = plx * (M ** 3 / (m1 + M) ** 2 * P * P) ** (1 / 3); b = np.r_[plx, constants(a, np.tanh(q[3]), q[4], q[5])]; return model.yy - 2 * r[0] @ b + b @ H[0] @ b - 2 * (lm - peak)

    def start(k):
        A, B, F, G_ = draws["b"][k][1:]; s, d = np.arctan2(B - F, A + G_), np.arctan2(B + F, A - G_)
        return np.r_[np.log(draws["P"][k]), -np.log(.985 / np.clip(draws["e"][k], .01, .98) - 1), draws["tp"][k], np.arctanh(np.clip(np.cos(draws["i"][k]), -.98, .98)), (s - d) / 2, (s + d) / 2, np.log(draws["plx"][k])]

    def polish(q, M):
        for _ in range(2):
            r = minimize(f, q, args=(M,), method="Powell", options=dict(xtol=1e-4, ftol=1e-7, maxiter=3000)); q = r.x
        return float(r.fun), q
    for M in masses:
        c = np.flatnonzero((np.abs(np.log(draws["m2"] / M)) < .12) & (w > 0)); c = c[np.argsort(-w[c])][:4000]; pick = []
        for a, b in ((0, 7), (7, 10), (10, 15), (15, 30), (30, 1e4)):                       # the best draw in each range of period
            m = c[(draws["P"][c] >= a) & (draws["P"][c] < b)]; pick += [start(m[0])] if len(m) else []
        near[M] = min((polish(q, M) for q in pick), key=lambda z: z[0]) if pick else (np.inf, None)
    for order in (masses, masses[::-1]):                                                     # carry solutions up and down in mass
        for M, L in zip(order, order[1:]):
            if near[M][1] is not None:
                near[L] = min(near[L], polish(near[M][1], L), key=lambda z: z[0])
    lo = min(c for c, _ in near.values()); return {str(M): near[M][0] - lo for M in masses}


def posterior(model, seed=11, k=17, each=16, flat="ln"):
    """Weighted draws.  Priors flat in ln P (3 to 300 yr), e, phase, ln companion mass (0.05 to 200) and orientation; brightness from the table."""
    u = qmc.Sobol(3, scramble=True, seed=seed).random_base2(k); rng = np.random.default_rng(seed); P = 3 * 100 ** u[:, 0]; e = .985 * u[:, 1]
    tp = MIDDLE + np.minimum(P, WINDOW) * (u[:, 2] - .5); jac = np.log(np.minimum(P, WINDOW) / P)
    r = [model.solve(P[i:i + 1024], e[i:i + 1024], tp[i:i + 1024]) for i in range(0, len(P), 1024)]; chi2, b, H = (np.concatenate(v) for v in zip(*r)); ok = np.flatnonzero(chi2 < chi2.min() + 28); L = np.linalg.cholesky(np.linalg.inv(H[ok]))
    b = (b[ok][:, None] + np.einsum("nij,nkj->nki", L, rng.standard_normal((len(ok), each, 5)))).reshape(-1, 5); lw = np.repeat(-.5 * (chi2[ok] + np.linalg.slogdet(H[ok])[1]) + jac[ok], each); P, e, tp = (np.repeat(v[ok], each) for v in (P, e, tp))
    m = b[:, 0] > .03; b, lw, P, e, tp = b[m], lw[m], P[m], e[m], tp[m]; a, i, om = elements(b); plx = b[:, 0]; lm, m1 = ln_mg(plx); f = (a / plx) ** 3 / P ** 2; m2 = dark_mass(f, m1); si = np.sin(i)
    with np.errstate(all="ignore"):
        lw = lw + np.log((m1 + m2) / ((m2 + 3 * m1) * a ** 4 * si ** 2 * plx)) + lm + (np.log(m2) if flat == "linear" else 0)
    lw[(m2 < .05) | (m2 > 200) | ~np.isfinite(lw)] = -np.inf; w = np.exp(lw - lw.max()); w /= w.sum(); return dict(w=w, P=P, e=e, tp=tp, a=a, i=i, om=om, plx=plx, m1=m1, m2=m2, b=b)


def quantiles(v, w):
    j = np.argsort(v); return [float(x) for x in np.interp([.025, .16, .5, .84, .975], np.cumsum(w[j]), v[j])]


def weighted(d):
    """The companion mass when each mass counts as often as it occurs in POPULATION, in place of the flat prior."""
    m = d["m2"]; w = d["w"] * np.exp(np.interp(np.log(m), np.log(POPULATION[0]), np.log(POPULATION[1]))); w = w / w.sum()
    return dict(companion_mass=quantiles(m, w), probability_mass_above={str(k): float(w[m > k].sum()) for k in (1.4, 2.0, 2.2, 2.5, 3.0, 5.0)})


def velocity(d, year):
    E = kepler(2 * np.pi * (year - T0 - d["tp"]) / d["P"], d["e"]); e, om = d["e"], d["om"]
    return 2 * np.pi * 4.740470463 * d["a"] / d["plx"] * np.sin(d["i"]) / d["P"] * (-np.sin(E) * np.sin(om) + np.sqrt(1 - e * e) * np.cos(E) * np.cos(om)) / (1 - e * np.cos(E))


def summary(d):
    w = d["w"]; q = lambda v: quantiles(v, w); nxt = d["tp"] + T0 + d["P"] * np.ceil((2027.0 - T0 - d["tp"]) / d["P"])           # the first periastron after 2027.0
    out = dict(period_yr=q(d["P"]), eccentricity=q(d["e"]), periastron=q(d["tp"] + T0), next_periastron=q(nxt), a0_mas=q(d["a"]), inclination_deg=q(np.degrees(d["i"])), parallax_mas=q(d["plx"]), distance_kpc=q(1 / d["plx"]), star_mass=q(d["m1"]), companion_mass=q(d["m2"]),
               semi_major_axis_au=q(((d["m1"] + d["m2"]) * d["P"] ** 2) ** (1 / 3)), periastron_separation_au=q(((d["m1"] + d["m2"]) * d["P"] ** 2) ** (1 / 3) * (1 - d["e"])))
    out["probability_mass_above"] = {str(k): float(w[d["m2"] > k].sum()) for k in (1.4, 2.0, 2.2, 2.5, 3.0, 5.0)}; out["effective_draws"] = float(1 / (w @ w)); out["weighted_by_how_common_each_mass_is"] = weighted(d)
    out["velocity_half_range_kms"] = q(2 * np.pi * 4.740470463 * d["a"] / d["plx"] * np.sin(d["i"]) / d["P"] / np.sqrt(1 - d["e"] ** 2))
    for n in (1, 2, 3):
        dv = np.abs(velocity(d, 2027.2 + n) - velocity(d, 2027.2)); out["velocity_change_%d_yr_kms" % n] = q(dv); out["chance_change_above_1_kms_%d_yr" % n] = float(w[dv > 1].sum())
    return out


def describe(model, o):
    chi2, P, e, tp = o; _, b, H = model.solve(P, e, tp); a, i, om = (v[0] for v in elements(b)); plx = b[0, 0]
    return dict(chi2=chi2, period_yr=P, eccentricity=e, periastron=tp + T0, a0_mas=a, inclination_deg=np.degrees(i), parallax_mas=plx, parallax_err=np.linalg.inv(H[0])[0, 0] ** .5, mass_function=(a / plx) ** 3 / P ** 2, chi2_by_data=model.by_block(P, e, tp))


def ladder(model, draws):
    return cost_of_mass(model, draws, [1., 1.2, 1.4, 1.7, 2., 2.2, 2.5, 3., 3.5, 4., 5., 6., 8., 10., 14., 20., 40.])


def decam_test(k=16, n=4000, seed=4):
    """The DECam images against the orbit predicted without them: how much better than Gaia's straight path, and how far each season lies from the prediction."""
    m = Model(blocks(USE["before_decam"])); d = posterior(m, k=k); rng = np.random.default_rng(seed); j = rng.choice(len(d["w"]), n, p=d["w"]); b, P, e, tp = d["b"][j].T, d["P"][j], d["e"][j], d["tp"][j]
    g = blocks(("gaia",))[0]; s = np.linalg.lstsq(np.column_stack([g["F"], g["plx"]]) / g["sig"][:, None], g["y"] / g["sig"], rcond=None)[0]; q = blocks(("decam",))[0]; line = q["F"] @ s[:4] + q["plx"] * s[4]
    F, plx, E, N, y = m.raw; X, Y = (v.T for v in m.xy(P, e, tp)); z = y[:, None] - np.outer(plx, b[0]) - E @ (b[2] * X + b[4] * Y) - N @ (b[1] * X + b[3] * Y); lin = np.linalg.pinv(F) @ z + np.linalg.cholesky(np.linalg.inv(F.T @ F)) @ rng.standard_normal((4, n))
    K = kepler(2 * np.pi * (q["t"][:, None] - tp) / P, e); x_, y_ = np.cos(K) - e, np.sqrt(1 - e * e) * np.sin(K); seen = q["F"] @ lin + np.outer(q["plx"], b[0]) + q["east"][:, None] * (b[2] * x_ + b[4] * y_) + q["north"][:, None] * (b[1] * x_ + b[3] * y_)
    C = np.linalg.inv(np.diag(q["sig"] ** 2) + q["U"] @ q["U"].T); cost = lambda r: np.einsum("i...,i...->...", r, C @ r); straight = float(cost(q["y"] - line)); c = cost(q["y"][:, None] - seen); orbit = float(-2 * (np.logaddexp.reduce(-.5 * c) - np.log(n)))
    h = pd.read_csv(HERE / "ground_positions.csv"); h = h[h.survey == "decam"]; run = h.season.replace(2026, 2025).to_numpy(); names = sorted(set(run)); D = np.column_stack([run == r for r in names]).astype(float); O = np.zeros_like(D); T = np.column_stack([np.r_[D, O], np.r_[O, D]])
    V = np.linalg.inv(T.T @ C @ T); mean = V @ T.T @ C; a, pred = mean @ (q["y"] - line), mean @ (seen - line[:, None]); err = np.sqrt(np.diag(V)); spread = pred.std(1); pull = (a - pred.mean(1)) / np.hypot(err, spread); i = len(names); r = a - pred.mean(1)
    out = dict(values=len(q["y"]), chi2_straight_path=straight, chi2_predicted_orbits=orbit, gain=straight - orbit, gain_in_sigma=max(straight - orbit, 0) ** .5, largest_pull=float(np.abs(pull).max()), chi2_of_seasons=float(r @ np.linalg.solve(V + np.cov(pred), r)), seasons=[])
    for u, r_ in enumerate(names):
        for ax, w in (("east", u), ("north", u + i)): out["seasons"].append(dict(season="2025-2026" if r_ == 2025 else str(r_), images=int(D[:, u].sum()), axis=ax, offset_from_straight_path_mas=float(a[w]), error_mas=float(err[w]), predicted_mas=float(pred.mean(1)[w]), spread_of_prediction_mas=float(spread[w]), pull=float(pull[w])))
    return out


USE = dict(gaia=("gaia",), gaia_ps1=("gaia", "ps1"), before_decam=("gaia", "ps1", "ztf", "sdss"), all=("gaia", "ps1", "ztf", "sdss", "decam"))


def task(a):
    kind, name = a
    if kind == "test":
        return decam_test()
    m = Model(blocks(USE[name]))
    if kind == "orbit":
        return dict(single_star_chi2=float(m.chi2_single), **describe(m, m.best()))
    if kind == "ladder":
        return ladder(m, posterior(m, k=15))
    return summary(posterior(m, k=17)) if kind == "posterior" else summary(posterior(m, flat="linear"))["companion_mass"]


if __name__ == "__main__":
    jobs = [(k, n) for k in ("posterior", "ladder", "orbit") for n in ("all", "before_decam", "gaia", "gaia_ps1")] + [("mass_flat_linear_prior", "gaia"), ("test", "decam")]
    with ProcessPoolExecutor(min(5, os.cpu_count() or 1)) as pool:
        out = list(pool.map(task, jobs))
    c = pd.read_csv(HERE / "comparison_stars.csv"); near = c[c.role == "comparison"]; R = dict(percentiles=[2.5, 16, 50, 84, 97.5], comparison_stars=dict(number=len(near), median_gain=float(near.chi2_gain.median()), largest_gain=float(near.chi2_gain.max())))
    for (k, n), v in zip(jobs, out):
        R[n + "_" + k] = v
    R = json.loads(json.dumps(R), parse_float=lambda v: float("%.6g" % float(v))); (HERE / "results.json").write_text(json.dumps(R, indent=1) + "\n", newline="\n"); print(json.dumps(R, indent=1))
