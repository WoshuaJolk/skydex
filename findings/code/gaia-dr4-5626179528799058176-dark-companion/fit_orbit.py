"""Astrometric orbit of Gaia DR4 5626179528799058176 from Gaia DR4 transits and from positions measured in CFHT, Las Cumbres and ATLAS images.

Fits a single star and an orbit, finds how much worse the fit gets when the companion is held at a given mass, and draws from the posterior.
Prints and writes the orbit numbers of the write-up (results.json).  Needs numpy, scipy and pandas; takes a few minutes.  Run it from anywhere:  python fit_orbit.py

In results.json, *_posterior* are percentiles of the draws and *_ladder* the increase in chi-squared when the companion is held at each mass.  Plain names use the
positions and the star's brightness; _positions_only leaves out the brightness; _without_... leaves out Gaia visits; _harsh doubts the images (see HARSH).
_light_companion keeps only draws with a companion of 1.2 to 2.2 solar masses, to show what such a companion would do to the star's velocity.
*_mass_function_test* is the test of El-Badry et al. (arXiv:2612.41239), which has its own priors and uses positions alone.

Units: mas, Julian years, solar masses.  Position, proper motion and shared survey errors are linear with Gaussian priors and are integrated out.
That leaves parallax and A, B, F, G at each trial period P, eccentricity e and periastron time tp.

gaia_transits.csv       one row per transit: along-scan position w from RA 130.87183801749, Dec -36.42897738728 (parallax zero point of -0.0615 mas taken off), its
                        error, scan angle and parallax factor
cfht_lco_positions.csv  one row per exposure: x (east) and y (north) from the same point, tied to Gaia by nearby stars; pa, pd parallax factors
atlas_seasons.csv       ATLAS positions averaged by season (September to July), with the covariance of their errors: cov_x_1 ... east, cov_y_1 ... north
star_brightness.csv     ln weight of each parallax, and the star's mass there, from its brightness: temperature and metallicity from the Gaia spectrum with
                        infrared magnitudes, MIST isochrones, star counts and speeds of the Galaxy
ordinary_stars.csv      this star (first row) and 77 ordinary stars: shift east in CFHT, and drift east in ATLAS in units of the drift that Gaia alone predicts for a
                        companion above 4 solar masses (the middle prediction, 8.0 mas in March 2023)
planted_companions.csv  companions of known mass planted in the noise of real stars, and what a quicker version of this analysis finds; lower_limit is the mass at which
                        chi-squared rises by 9 (1.4 stands for 1.4 or less); it is 4.4 for this star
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
# errors (mas): own = of a single exposure, shared = common to all exposures of the survey, per axis; from ordinary stars of like brightness in the same images
ERRORS = dict(cfht=dict(own=0.9, shared=2.0), lco=dict(own=8.0, shared=5.0), atlas=dict(shared=6.7, grow_x=1.0, grow_y=1.0))
# a harsher reading: CFHT off by up to 3 mas, the place of the star in ATLAS free (50 mas) so that only its drift counts, ATLAS errors larger by a fifth
HARSH = dict(cfht=dict(own=0.9, shared=3.0), lco=dict(own=8.0, shared=5.0), atlas=dict(shared=50.0, grow_x=1.19, grow_y=1.19))
MIDDLE, WINDOW = 0.0, 200.0         # periastron may fall anywhere in the orbit
# the Gaia visits that say most about the mass: left out in turn as a test
LEFT_OUT = dict(without_1_visit=[(2019.92, .015)], without_2_visits=[(2019.92, .015), (2014.91, .015)])


def blocks(use=("gaia", "cfht", "lco", "atlas"), keep=None, errors=ERRORS):
    d = pd.read_csv(HERE / "gaia_transits.csv"); d = d if keep is None else d[keep(d)]; a = np.radians(d.scan_angle_deg.to_numpy()); s, c, t = np.sin(a), np.cos(a), d.t_jyear.to_numpy() - T0
    out = [dict(name="gaia", t=t, y=d.w_mas.to_numpy(), F=np.column_stack([s, c, t * s, t * c]), plx=d.parallax_factor.to_numpy(), east=s, north=c, C=np.diag(d.sig_mas.to_numpy() ** 2))]
    h = pd.read_csv(HERE / "cfht_lco_positions.csv")
    for name in use:
        if name == "gaia":
            continue
        q = pd.read_csv(HERE / "atlas_seasons.csv") if name == "atlas" else h[h.survey == name].reset_index(drop=True); n = len(q); t, o, z = q.t_jyear.to_numpy() - T0, np.ones(n), np.zeros(n); e = errors[name]; C = np.zeros((2 * n, 2 * n))
        for k, v in enumerate("xy"):
            i = slice(k * n, (k + 1) * n); C[i, i] = (q[["cov_%s_%d" % (v, j + 1) for j in range(n)]].to_numpy() * e["grow_" + v] ** 2 if name == "atlas" else np.eye(n) * e["own"] ** 2) + e["shared"] ** 2
        out.append(dict(name=name, t=np.r_[t, t], y=np.r_[q.x_mas, q.y_mas], F=np.column_stack([np.r_[o, z], np.r_[z, o], np.r_[t, z], np.r_[z, t]]), plx=np.r_[q.pa, q.pd], east=np.r_[o, z], north=np.r_[z, o], C=(C + C.T) / 2))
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
            L = np.linalg.cholesky(b["C"]); t, i = np.unique(b["t"], return_inverse=True); S = np.zeros((len(i), len(t))); S[np.arange(len(i)), i] = 1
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
        for P, e, tp in ((20, .5, 3.2), (14, .4, 3.), (30, .6, 3.3), (60, .75, 3.4), (10, .3, 3.), (8, .3, 2.5), (20, .3, 2.), (15, .6, 3.5)):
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


TABLE = pd.read_csv(HERE / "star_brightness.csv")


def star(plx):
    """ln weight of a parallax (per unit parallax) from the star's brightness and speed, and the star's mass at that parallax."""
    x = np.log(plx); y = np.log(TABLE.parallax_mas); return np.interp(x, y, TABLE.ln_weight, left=-99, right=-99), np.interp(x, y, TABLE.star_mass)


def cost_of_mass(model, draws, masses, brightness=1.0):
    """Chi-squared with the companion held at each mass, everything else free: positions plus -2 ln of the brightness density (unless brightness=0).  Several starts: draws with nearly that mass, and the solutions for the masses next to it."""
    peak = TABLE.ln_weight.max(); w = draws["w"]; near = {}

    def f(q, M):
        P, e, plx = np.exp(q[0]), .985 / (1 + np.exp(-q[1])), np.exp(q[6]); lm, m1 = star(plx)
        if not 1 < P < 1000:
            return 1e9
        H, r = model.normal(P, e, q[2]); a = plx * (M ** 3 / (m1 + M) ** 2 * P * P) ** (1 / 3); b = np.r_[plx, constants(a, np.tanh(q[3]), q[4], q[5])]; return model.yy - 2 * r[0] @ b + b @ H[0] @ b - 2 * brightness * (lm - peak)

    def start(k):
        A, B, F, G_ = draws["b"][k][1:]; s, d = np.arctan2(B - F, A + G_), np.arctan2(B + F, A - G_)
        return np.r_[np.log(draws["P"][k]), -np.log(.985 / np.clip(draws["e"][k], .01, .98) - 1), draws["tp"][k], np.arctanh(np.clip(np.cos(draws["i"][k]), -.98, .98)), (s - d) / 2, (s + d) / 2, np.log(draws["plx"][k])]

    def polish(q, M):
        for _ in range(2):
            r = minimize(f, q, args=(M,), method="Powell", options=dict(xtol=1e-4, ftol=1e-7, maxiter=3000)); q = r.x
        return float(r.fun), q
    for M in masses:
        c = np.flatnonzero((np.abs(np.log(draws["m2"] / M)) < .12) & (w > 0)); c = c[np.argsort(-w[c])][:4000]; pick = []
        for a, b in ((0, 8), (8, 12), (12, 18), (18, 35), (35, 1e4)):                       # the best draw in each range of period
            m = c[(draws["P"][c] >= a) & (draws["P"][c] < b)]; pick += [start(m[0])] if len(m) else []
        near[M] = min((polish(q, M) for q in pick), key=lambda z: z[0]) if pick else (np.inf, None)
    for order in (masses, masses[::-1]):                                                     # carry solutions up and down in mass
        for M, L in zip(order, order[1:]):
            if near[M][1] is not None:
                near[L] = min(near[L], polish(near[M][1], L), key=lambda z: z[0])
    lo = min(c for c, _ in near.values()); return {str(M): near[M][0] - lo for M in masses}


def posterior(model, seed=11, k=17, each=16, brightness=True):
    """Weighted draws.  Priors flat in ln P (1 to 500 yr), e, phase, ln companion mass (0.05 to 1000) and orientation; star's brightness from the table, or left out."""
    u = qmc.Sobol(3, scramble=True, seed=seed).random_base2(k); rng = np.random.default_rng(seed); P = 500 ** u[:, 0]; e = .985 * u[:, 1]
    tp = MIDDLE + np.minimum(P, WINDOW) * (u[:, 2] - .5); jac = np.log(np.minimum(P, WINDOW) / P)
    r = [model.solve(P[i:i + 1024], e[i:i + 1024], tp[i:i + 1024]) for i in range(0, len(P), 1024)]; chi2, b, H = (np.concatenate(v) for v in zip(*r)); ok = np.flatnonzero(chi2 < chi2.min() + 28); L = np.linalg.cholesky(np.linalg.inv(H[ok]))
    b = (b[ok][:, None] + np.einsum("nij,nkj->nki", L, rng.standard_normal((len(ok), each, 5)))).reshape(-1, 5); lw = np.repeat(-.5 * (chi2[ok] + np.linalg.slogdet(H[ok])[1]) + jac[ok], each); P, e, tp = (np.repeat(v[ok], each) for v in (P, e, tp))
    m = b[:, 0] > .02; b, lw, P, e, tp = b[m], lw[m], P[m], e[m], tp[m]; a, i, om = elements(b); plx = b[:, 0]; lm, m1 = star(plx); f = (a / plx) ** 3 / P ** 2; m2 = dark_mass(f, m1); si = np.sin(i)
    with np.errstate(all="ignore"):
        lw = lw + np.log((m1 + m2) / ((m2 + 3 * m1) * a ** 4 * si ** 2)) + (lm if brightness else -np.log(plx))
    lw[(m2 < .05) | (m2 > 1000) | ~np.isfinite(lw)] = -np.inf; w = np.exp(lw - lw.max()); w /= w.sum(); return dict(w=w, P=P, e=e, tp=tp, a=a, i=i, om=om, plx=plx, m1=m1, m2=m2, b=b)


def mass_function_test(model, star_mass=1.21, seed=5, k=19, each=24):
    """The test of El-Badry et al. (arXiv:2612.41239), from positions alone: priors flat in 1/P (100 to 30,000 d), e and phase; parallax, A, B, F, G drawn around their best values.
    Percentiles of the mass function and of the dark companion's mass that it needs.  They ask for a mass function above 1 solar mass at the 0.135th percentile."""
    u = qmc.Sobol(3, scramble=True, seed=seed).random_base2(k); rng = np.random.default_rng(seed); lo, hi = 365.25 / 30000, 365.25 / 100; P = 1 / (lo + (hi - lo) * u[:, 0]); e = .99 * u[:, 1]; tp = P * u[:, 2]
    r = [model.solve(P[i:i + 2048], e[i:i + 2048], tp[i:i + 2048]) for i in range(0, len(P), 2048)]; chi2, b, H = (np.concatenate(v) for v in zip(*r)); ok = np.flatnonzero(chi2 < chi2.min() + 40); L = np.linalg.cholesky(np.linalg.inv(H[ok]))
    b = (b[ok][:, None] + np.einsum("nij,nkj->nki", L, rng.standard_normal((len(ok), each, 5)))).reshape(-1, 5); w = np.repeat(np.exp(-.5 * (chi2[ok] - chi2.min())), each); P = np.repeat(P[ok], each); m = b[:, 0] > .02; b, w, P = b[m], w[m] / w[m].sum(), P[m]
    f = (elements(b)[0] / b[:, 0]) ** 3 / P ** 2; return dict(mass_function=quantiles(f, w), companion_mass=quantiles(dark_mass(f, star_mass), w), effective_draws=float(1 / (w @ w)))


def quantiles(v, w):
    j = np.argsort(v); return [float(x) for x in np.interp([.00135, .025, .16, .5, .84, .975], np.cumsum(w[j]), v[j])]


def velocity(d, year):
    E = kepler(2 * np.pi * (year - T0 - d["tp"]) / d["P"], d["e"]); e, om = d["e"], d["om"]
    return 2 * np.pi * 4.740470463 * d["a"] / d["plx"] * np.sin(d["i"]) / d["P"] * (-np.sin(E) * np.sin(om) + np.sqrt(1 - e * e) * np.cos(E) * np.cos(om)) / (1 - e * np.cos(E))


def summary(d):
    w = d["w"]; q = lambda v: quantiles(v, w); nxt = d["tp"] + T0 + d["P"] * np.ceil((2027.0 - T0 - d["tp"]) / d["P"]); first = d["tp"] + T0 + d["P"] * np.ceil((2012.5 - T0 - d["tp"]) / d["P"])
    au = ((d["m1"] + d["m2"]) * d["P"] ** 2) ** (1 / 3)
    out = dict(period_yr=q(d["P"]), eccentricity=q(d["e"]), periastron=q(first), next_periastron=q(nxt), a0_mas=q(d["a"]), inclination_deg=q(np.degrees(d["i"])), parallax_mas=q(d["plx"]), distance_kpc=q(1 / d["plx"]), star_mass=q(d["m1"]), companion_mass=q(d["m2"]),
               mass_function=q((d["a"] / d["plx"]) ** 3 / d["P"] ** 2), semi_major_axis_au=q(au), periastron_separation_au=q(au * (1 - d["e"])))
    out["probability_mass_above"] = {str(k): float(w[d["m2"] > k].sum()) for k in (1.4, 2.0, 2.5, 3.0, 5.0, 10.0)}; out["effective_draws"] = float(1 / (w @ w));
    out["velocity_half_range_kms"] = q(2 * np.pi * 4.740470463 * d["a"] / d["plx"] * np.sin(d["i"]) / d["P"] / np.sqrt(1 - d["e"] ** 2))
    for n in (1, 2, 3, 4):
        dv = np.abs(velocity(d, 2027.05 + n) - velocity(d, 2027.05)); out["velocity_change_%d_yr_kms" % n] = q(dv); out["chance_change_above_2_kms_%d_yr" % n] = float(w[dv > 2].sum())
    return out


def describe(model, o):
    chi2, P, e, tp = o; _, b, H = model.solve(P, e, tp); a, i, om = (v[0] for v in elements(b)); plx = b[0, 0]
    return dict(chi2=chi2, values=int(model.edges[-1]), period_yr=P, eccentricity=e, periastron=tp + T0, a0_mas=a, inclination_deg=np.degrees(i), parallax_mas=plx, parallax_err=np.linalg.inv(H[0])[0, 0] ** .5, mass_function=(a / plx) ** 3 / P ** 2, chi2_by_data=model.by_block(P, e, tp))


def ladder(model, draws, brightness=1.0):
    return cost_of_mass(model, draws, [.8, 1., 1.4, 2., 2.5, 3., 4., 5., 7., 10., 15., 25., 50.], brightness)


USE = dict(gaia=("gaia",), gaia_images_2023=("gaia", "cfht", "lco"), gaia_atlas=("gaia", "atlas"), all=("gaia", "cfht", "lco", "atlas"))


def task(a):
    """One line of results.json.  Names: posterior, ladder or orbit; _positions_only leaves out the star's brightness; _without_... leaves out Gaia visits; _harsh uses the larger errors of HARSH."""
    kind, name = a; cut = next((v for k, v in LEFT_OUT.items() if kind.endswith(k)), []); keep = (lambda d: np.all([np.abs(d.t_jyear - y) > h for y, h in cut], axis=0)) if cut else None
    m = Model(blocks(USE[name], keep=keep, errors=HARSH if "harsh" in kind else ERRORS)); bright = "positions_only" not in kind
    if kind.startswith("mass_function_test"):
        return mass_function_test(m)
    if kind.startswith("orbit"):
        return dict(single_star_chi2=float(m.chi2_single), **describe(m, m.best()))
    if kind.startswith("ladder"):
        return ladder(m, posterior(m, k=17, brightness=bright), float(bright))
    d = posterior(m, k=19, brightness=bright)
    if "light_companion" in kind:
        k = (d["m2"] > 1.2) & (d["m2"] < 2.2); d = {n: v[k] for n, v in d.items()}; d["w"] = d["w"] / d["w"].sum()
    return summary(d)


if __name__ == "__main__":
    jobs = [(k, n) for k in ("posterior", "ladder", "orbit") for n in USE] + [("posterior_positions_only", n) for n in USE]
    jobs += [("posterior" + p + "_" + c, n) for c in LEFT_OUT for p in ("", "_positions_only") for n in ("all", "gaia")] + [("posterior" + p + "_harsh" + c, "all") for p in ("", "_positions_only") for c in ("", "_without_1_visit", "_without_2_visits")]
    jobs += [("posterior_light_companion", "gaia")]
    jobs += [("mass_function_test" + h + c, n) for h, names in (("", USE), ("_harsh", ("gaia_atlas", "all"))) for n in names for c in ("", "_without_1_visit", "_without_2_visits")]
    with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
        out = list(pool.map(task, jobs))
    R = dict(percentiles=[0.135, 2.5, 16, 50, 84, 97.5])
    for (k, n), v in zip(jobs, out):
        R[n + "_" + k] = v
    R = json.loads(json.dumps(R), parse_float=lambda v: float("%.6g" % float(v))); (HERE / "results.json").write_text(json.dumps(R, indent=1) + "\n", newline="\n"); print(json.dumps(R, indent=1))
