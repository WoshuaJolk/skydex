"""Could a dark object that only passes in front of Gaia DR4 5703765158055858944 bend its light and move its image like this?
Prints and writes passing_object.json; about a minute.  Needs fit_orbit.py and the tables beside it.  Run it from anywhere:  python passing_object.py

fits   the best passing object below a given mass, next to the best orbit: chi-squared of all positions and of Gaia's brightness measurements (gaia_photometry.csv)
odds   how many orbiting and how many passing black holes per star are expected to look like this one: the likelihood integrated over all their
       properties, each weighted by how common it is.  Black holes in the Galaxy: 1.7e5 per cubic kpc near the Sun (1e8 in all), scale height 0.4 kpc,
       45 km/s along each axis.  Orbits: periods even in the logarithm from 1 to 100 years, any eccentricity below 0.985, any direction.  Both use the same
       black-hole masses: "narrow" is a bell curve in ln mass around 9 solar masses (width 0.45, from 4 to 60), "wide" is even in ln mass from 3 to 60.
       The share of stars that have a black-hole companion is not well known, so the result is the share at which both explanations would be equally likely.

Star minus object: D(t) = D0 + mu t - p P(t) with p the relative parallax and P the parallax factors.  Einstein radius^2 = 8.144 mas x mass x p.
The image of the star moves by D / (u^2 + 2) and brightens by (u^2 + 2) / (u sqrt(u^2 + 4)), where u is D in Einstein radii.
"""
import json
import os
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import gammaln

import fit_orbit as F

KAPPA, RAD_PER_MAS, KMS = 8.144, 4.848e-9, 4.74047
STAR_KPC, PLX, PLX_ERR = 2.7, 0.374, 0.053                       # distance and parallax that the star's type and brightness suggest (star_brightness.csv)
L, B = np.radians([243.3, 12.3])                                # Galactic direction
LIGHT = pd.read_csv(F.HERE / "gaia_photometry.csv")
MOD = F.Model(F.blocks()); T = MOD.t; FF, PLXF, EM, NM, YY = MOD.raw


def factors():
    """Parallax factors (east, north) at the model's times, in the model's order."""
    g = pd.read_csv(F.HERE / "gaia_transits.csv"); g = g[g.used == 1].rename(columns=dict(parallax_east="pa", parallax_north="pd")); h = pd.read_csv(F.HERE / "ground_positions.csv")
    return np.concatenate([q.groupby("t_jyear")[["pa", "pd"]].mean().to_numpy() for q in (g, h[h.survey == "ps1"], h[h.survey == "decam"])]).T


PE, PN = factors(); assert len(PE) == len(T)
LT, LX, W, LPE, LPN = LIGHT.t_jyear.to_numpy() - F.T0, LIGHT.relative_flux.to_numpy(), LIGHT.error.to_numpy() ** -2., LIGHT.parallax_east.to_numpy(), LIGHT.parallax_north.to_numpy(); FLAT = float(W @ (LX - W @ LX / W.sum()) ** 2)
Q4 = np.linalg.qr(FF)[0]; Q5 = np.linalg.qr(np.column_stack([FF, PLXF]))[0]; H = PLXF - Q4 @ (Q4.T @ PLXF)


def look(q):
    """Rows q = (t0, u0, direction, ln motion, ln Einstein radius, ln relative parallax): residuals of the positions (star's own path not yet removed) and chi-squared of the light against constant light."""
    t0, u0, ph, lu, lt, lp = (v[:, None] for v in np.atleast_2d(q).T); mu, b, p = np.exp(lu), u0 * np.exp(lt), np.exp(lp)

    def sep(t, e, n):
        x = mu * (t - t0) * np.cos(ph) - b * np.sin(ph) - p * e; y = mu * (t - t0) * np.sin(ph) + b * np.cos(ph) - p * n; return x, y, (x * x + y * y) / np.exp(2 * lt)
    x, y, u2 = sep(T, PE, PN); r = YY - (x / (u2 + 2)) @ EM.T - (y / (u2 + 2)) @ NM.T; u2 = sep(LT, LPE, LPN)[2]; A = (u2 + 2) / np.sqrt(u2 * (u2 + 4)); f = (A * W) @ LX / ((A * A) @ W)
    return r, (W * (LX - f[:, None] * A) ** 2).sum(1) - FLAT


def fit(limit, seed=1, n=8000):
    """The best passing object of at most this many solar masses."""
    r = np.random.default_rng(seed); lt = r.uniform(np.log(2), np.log(60), n); lm = np.log(r.uniform(.5, limit, n)); S = np.column_stack([r.uniform(-4, 4, n), np.exp(r.uniform(np.log(.5), np.log(12), n)) * r.choice([-1, 1], n), r.uniform(-np.pi, np.pi, n), r.uniform(np.log(3), np.log(200), n), lt, 2 * lt - lm - np.log(KAPPA)])

    def cost(q):
        q = np.atleast_2d(q); ok = (np.abs(q[:, 4]) < 6) & (np.abs(q[:, 5]) < 6) & (np.abs(q[:, 3]) < 9); q = np.where(ok[:, None], q, 0.); R, li = look(q); R = R - (R @ Q5) @ Q5.T; m = 2 * q[:, 4] - q[:, 5] - np.log(KAPPA); return np.where(ok, (R * R).sum(1) + li + 4000 * np.maximum(m - np.log(limit), 0) ** 2, 1e9)
    c = np.concatenate([cost(s) for s in np.array_split(S, 10)]); best = None
    for z in S[np.argsort(c)[:12]]:
        for _ in range(3):
            o = minimize(lambda q: float(cost(q)[0]), z, method="Nelder-Mead", options=dict(maxiter=1500, maxfev=2500, xatol=1e-4, fatol=1e-3, adaptive=True)); z = o.x
        best = o if best is None or o.fun < best.fun else best
    q = best.x; li = float(look(q)[1][0]); p = np.exp(q[5]); u = abs(q[1]); d = 1000 / (p + 1 / STAR_KPC); return dict(chi2=best.fun, chi2_positions=best.fun - li, chi2_light=li, mass=float(np.exp(2 * q[4]) / p / KAPPA), einstein_radius_mas=float(np.exp(q[4])), distance_pc=d, speed_kms=float(np.exp(q[3]) * d / 1000 * KMS), motion_mas_yr=float(np.exp(q[3])), closest=float(F.T0 + q[0]), closest_mas=float(u * np.exp(q[4])), brightening=(u * u + 2) / (u * np.sqrt(u * u + 4)) - 1, q=q.tolist())


def ln_mass(lm, kind):
    m = np.exp(lm)
    with np.errstate(divide="ignore"):
        return np.log(np.where((m > 4) & (m < 60), np.exp(-.5 * ((lm - np.log(9)) / .45) ** 2) / (.45 * np.sqrt(2 * np.pi)) / .963, 0) if kind == "narrow" else np.where((m > 3) & (m < 60), 1 / np.log(20.), 0))


CENTRE = dict(passing=[0.], orbit=[0., 0.])


def passing(q, kind, speed=45., height=.4, density=1.7e5):
    """ln of the expected number of passing black holes per star and unit of q, times the likelihood; the star's position and motion are free, its parallax has the prior above."""
    t0, u0, ph, lu, lt, lp = q.T; p = np.exp(lp); D = 1 / (p + 1 / STAR_KPC); R = np.sqrt((8.2 - D * np.cos(B) * np.cos(L)) ** 2 + (D * np.cos(B) * np.sin(L)) ** 2); n = density * np.exp(-np.abs(D * np.sin(B)) / height - (R - 8.2) / 2.7); s2 = (speed / KMS / D) ** 2 + (35 / KMS / STAR_KPC) ** 2
    pr = np.log(n * D ** 4 * p * RAD_PER_MAS ** 2 * 2) + ln_mass(2 * lt - lp - np.log(KAPPA), kind) - .5 * np.exp(2 * lu) / s2 - np.log(2 * np.pi * s2) + 3 * lu + lt; o = np.full(len(q), -np.inf)
    k = np.flatnonzero(np.isfinite(pr) & (np.abs(t0) < 30) & (np.abs(ph - CENTRE["passing"][0]) < np.pi) & (lu < 9) & (lp > np.log(.01)) & (lp < np.log(200)))
    if len(k):
        r, li = look(q[k]); r = r - (r @ Q4) @ Q4.T; h = H @ H + PLX_ERR ** -2; v = r @ H + PLX / PLX_ERR ** 2; o[k] = pr[k] - .5 * ((r * r).sum(1) + PLX ** 2 / PLX_ERR ** 2 - v * v / h + np.log(h * PLX_ERR ** 2) + li)
    return o


def orbiting(q, kind):
    """The same for a black hole in orbit, per star that has one; q = (ln P, e, tp, cos i, w + O, w - O, ln mass, parallax)."""
    lP, e, tp, ci, su, di, lm, plx = q.T; P = np.exp(lP); w, O = (su + di) / 2, (su - di) / 2; c = CENTRE["orbit"]; o = np.full(len(q), -np.inf); pr = ln_mass(lm, kind) - np.log(np.log(100)) - np.log(.985) - lP - np.log(2) - 2 * np.log(2 * np.pi) - .5 * ((plx - PLX) / PLX_ERR) ** 2 - np.log(PLX_ERR * np.sqrt(2 * np.pi))
    k = np.flatnonzero(np.isfinite(pr) & (P > 1) & (P < 100) & (e >= 0) & (e < .985) & (np.abs(tp - F.MIDDLE) < P / 2) & (np.abs(ci) < 1) & (plx > .1) & (plx < 1.2) & (np.abs(su - c[0]) < np.pi) & (np.abs(di - c[1]) < np.pi))
    if len(k):
        m1 = F.star(plx[k])[1]; m = np.exp(lm[k]); a = plx[k] * (m ** 3 / (m1 + m) ** 2 * P[k] ** 2) ** (1 / 3); A, B_, F_, G_ = F.constants(a, ci[k], w[k], O[k]); E = F.kepler(2 * np.pi * (T - tp[k, None]) / P[k, None], e[k, None]); X, Z = np.cos(E) - e[k, None], np.sqrt(1 - e[k, None] ** 2) * np.sin(E)
        r = YY - PLXF * plx[k, None] - (A[:, None] * X + F_[:, None] * Z) @ NM.T - (B_[:, None] * X + G_[:, None] * Z) @ EM.T; r = r - (r @ Q4) @ Q4.T; o[k] = pr[k] - .5 * (r * r).sum(1)
    return o


def integral(f, z, step, rng, n=2000):
    """ln of the integral of exp(f): walkers explore it, then draws from wide kernels around their positions weigh it."""
    w, d = z.shape; l = f(z); z, l = z[np.isfinite(l)][:w // 2 * 2], l[np.isfinite(l)][:w // 2 * 2]; w = len(z) // 2 * 2; z, l = z[:w], l[:w]; keep = []
    for it in range(n):
        hot = max(1., 25 * (1 - it / (.35 * n)))
        for h in (0, 1):
            me, ot = np.arange(h, w, 2), np.arange(1 - h, w, 2); a, b = rng.choice(ot, (2, len(me))); s = 2.38 / np.sqrt(2 * d) * rng.choice([1, .3, .1], (len(me), 1)) if it % 7 else 1.; q = z[me] + s * (z[a] - z[b]) + step * rng.normal(size=(len(me), d)) * .02; lq = f(q); go = np.log(rng.random(len(me))) < (lq - l[me]) / hot; z[me[go]], l[me[go]] = q[go], lq[go]
        if it > .5 * n and it % 20 == 0:
            keep.append(z.copy())
    Z = np.concatenate(keep); C = np.linalg.cholesky(np.cov(Z.T)) * .4; c = Z[rng.choice(len(Z), 900, replace=False)]; m, nu = 60000, 5; q = c[rng.integers(900, size=m)] + (rng.standard_normal((m, d)) / np.sqrt(rng.chisquare(nu, m) / nu)[:, None]) @ C.T; l = np.concatenate([f(x) for x in np.array_split(q, 15)]); Ci = np.linalg.inv(C); u = c @ Ci.T; de = np.empty(m)
    for k in np.array_split(np.arange(m), 40):
        v = q[k] @ Ci.T; de[k] = np.log(np.mean((1 + ((v * v).sum(1)[:, None] + (u * u).sum(1) - 2 * v @ u.T) / nu) ** (-(nu + d) / 2), 1))
    lw = l - de - (gammaln((nu + d) / 2) - gammaln(nu / 2) - d / 2 * np.log(nu * np.pi) - np.log(np.diag(C)).sum()); w = np.exp(lw - lw.max()); return float(lw.max() + np.log(w.mean())), float(w.sum() ** 2 / (w @ w)), q, w / w.sum()


def turn(v, c): return c + np.angle(np.exp(1j * (v - c)))


def odds(a):
    what, kind, start, kw = a; rng = np.random.default_rng(3); quart = lambda v, w: [float(x) for x in np.interp([.16, .5, .84], np.cumsum(w[np.argsort(v)]), np.sort(v))]
    if what == "passing":
        s = np.array(start); s[:, 1], s[:, 2] = np.where(s[:, 1] < 0, -s[:, 1], s[:, 1]) * np.sign(s[:, 1]), s[:, 2]; c = CENTRE[what][0] = float(np.angle(np.exp(1j * s[:, 2]).mean())); s[:, 2] = turn(s[:, 2], c); step = np.array([.1, .1, .05, .1, .1, .1]); z = np.repeat(s, 100, 0); f = lambda q: passing(q, kind, **kw)
    else:
        d = F.posterior(MOD, k=15); j = rng.choice(len(d["w"]), 500, p=d["w"]); A, B_, F_, G_ = d["b"][j].T[1:]; su, di = np.arctan2(B_ - F_, A + G_), np.arctan2(-(B_ + F_), A - G_); c = CENTRE[what]; c[:] = [float(np.angle(np.exp(1j * v).mean())) for v in (su, di)]
        z = np.column_stack([np.log(np.minimum(d["P"][j], 95)), d["e"][j], d["tp"][j], np.cos(d["i"][j]), turn(su, c[0]), turn(di, c[1]), np.log(np.clip(d["m2"][j], 4.1, 40)), d["plx"][j]]); step = np.array([.1, .02, .05, .05, .1, .1, .1, .02]); f = lambda q: orbiting(q, kind)
    lnz, draws, q, w = integral(f, z + rng.normal(size=z.shape) * step, step, rng); o = dict(ln_integral=lnz, effective_draws=draws)
    if what == "passing":
        p = np.exp(q[:, 5]); D = 1000 / (p + 1 / STAR_KPC); o.update(mass=quart(np.exp(2 * q[:, 4]) / p / KAPPA, w), distance_pc=quart(D, w), speed_kms=quart(np.exp(q[:, 3]) * D / 1000 * KMS, w), einstein_radius_mas=quart(np.exp(q[:, 4]), w))
    else:
        o.update(mass=quart(np.exp(q[:, 6]), w), period_yr=quart(np.exp(q[:, 0]), w))
    return o


if __name__ == "__main__":
    LIMITS = (10., 20., 35., 60., 100.); ASSUME = [("narrow", {}), ("wide", {})]
    with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
        fits = list(pool.map(fit, LIMITS)); starts = [f["q"] for f in fits[:3]]; jobs = [("passing", k, starts, a) for k, a in ASSUME] + [("orbit", k, None, {}) for k in ("narrow", "wide")]; Z = list(pool.map(odds, jobs))
    chi2 = MOD.best()[0]; O = dict(narrow=Z[-2], wide=Z[-1]); R = dict(chi2_orbit=chi2, passing_object_of_at_most={"%g solar masses" % m: dict({k: v for k, v in f.items() if k != "q"}, worse_than_orbit_by=f["chi2"] - chi2) for m, f in zip(LIMITS, fits)}, orbit_integral=O, passing_integral={})
    for (k, a), z in zip(ASSUME, Z):
        R["passing_integral"][k + " masses" + "".join(", %s %g" % x for x in a.items())] = dict(z, equal_if_this_share_of_stars_has_a_black_hole_companion=float(np.exp(z["ln_integral"] - O[k]["ln_integral"])), orbit_more_likely_by_if_1_star_in_10_million_has=float(1e-7 * np.exp(O[k]["ln_integral"] - z["ln_integral"])))
    R = json.loads(json.dumps(R), parse_float=lambda v: float("%.4g" % float(v)) if not 1900 < float(v) < 2100 else round(float(v), 2)); (F.HERE / "passing_object.json").write_text(json.dumps(R, indent=1) + "\n", newline="\n"); print(json.dumps(R, indent=1))
