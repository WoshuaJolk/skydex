"""HD 7977: can an unseen third body bring the closest pass below 1 parsec? (test F of preregistration.md)

Outer bodies are drawn at random on orbits that leave the known pair stable. Each is weighed by three things: whether Gaia's images or catalogue
would have shown it, how much it would bend the star's path during Gaia's 5.4 years, and how far it would push the star off the fitted path
between 1895 and 2013, where the old positions are. Then the pair's motion is corrected for the outer orbit and traced back again.

    python3 third_body.py     about 2 minutes on 4 cores, writes third_body_results.json and third_body_grid.csv
"""
import csv
import json
import os
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

from fit import DR3_LINE, HERE, KMS, PARALLAX, T0, Data, Model, elements, old_positions, propagate, run, to_state
from reproduce import TYCHO_ERROR, TYCHO_LIGHT_SHARE, TYCHO_POSITION, TYCHO_YEAR

GM = 4 * np.pi**2
# faintest G magnitude that would have been missed, against separation in arcsec: images tested with planted stars, Gaia's catalogue beyond 2.35
SEPARATION = np.array([0, .075, .15, .30, .35, .85, 1.1, 2.35, 2.36, 2.9, 3.0, 4.0, 6.0, 10, 1e6])
FAINTEST_G = np.array([13., 15.0, 18.0, 18.2, 19.0, 19.2, 20.0, 20.3, 17.5, 18.0, 20.3, 20.5, 20.6, 20.7, 20.7])
# extra bend of the pair's path allowed by Gaia's positions, mas/yr^2: across the star-companion line -0.018 +- 0.009, along it 0 +- 0.12
BEND_ACROSS, BEND_ACROSS_ERROR, BEND_ALONG_ERROR = 0.018, 0.009, 0.12
AGE, WD_MAG = np.array([.1, .6, 1.1, 1.5, 2.2, 5.1, 7.5, 9.4, 11]), np.array([10.5, 12.0, 12.8, 13.2, 13.8, 14.6, 15.1, 15.6, 16.0])
MASS = np.array([.075, .08, .09, .10, .12, .15, .2, .3, .4, .5, .6, .7, .8, .9, 1.0])
STAR_MAG = np.array([17.5, 16.5, 15.2, 14.4, 13.4, 12.6, 11.6, 10.6, 9.6, 8.7, 7.8, 6.9, 6.0, 5.4, 4.8])
MODULUS = 4.40
SHARE = {"ordinary star": 0.25, "white dwarf": 0.05, "neutron star": 0.005}      # assumed share of systems like this one that have such a third body


def prepare():
    """Fit without the old positions and without Tycho-2, and what that fit expects for each old position."""
    o = run(Model(Data(), tycho_error=None, image_error_scale=1.3), steps=4000, burn=1000, thin=16)
    th, lin, old = o["theta"], o["linear"], old_positions()
    old += [dict(name="Tycho-2", years=np.array([TYCHO_YEAR[j]]), weights=np.ones(1), axis=j, err=TYCHO_ERROR, light=TYCHO_LIGHT_SHARE,
                 value=TYCHO_POSITION[j] - DR3_LINE[j] * (TYCHO_YEAR[j] - 2016.0)) for j in (0, 1)]
    mass, state = th[:, 6] + th[:, 7], to_state(th)
    a, e, _, _ = elements(state, mass)
    year = np.array([(q["years"] * q["weights"]).sum() for q in old])
    expect = np.empty((len(th), len(old)))
    for j, q in enumerate(old):
        pos, _ = propagate(state, mass, q["years"] - T0)
        k = q["axis"]
        expect[:, j] = (lin[:, k] + lin[:, 3 + k] * (year[j] - T0) - DR3_LINE[k] * (year[j] - 2016.0)
                        - (th[:, 7] / mass - q["light"]) * (pos[:, :, k] * q["weights"]).sum(1) * PARALLAX)
    return dict(m1=th[:, 6], m2=th[:, 7], plx=lin[:, 2], line=th[:, :2], a=a, e=e, motion=lin[:, 3:5], rv=o["rv"], expect=expect, year=year,
                value=np.array([q["value"] for q in old]), err=np.array([q["err"] for q in old]), axis=np.array([q["axis"] for q in old]), names=[q["name"] for q in old])


def closest_stable(m, e):
    """Holman & Wiegert (1999), in units of the inner orbit"""
    return 1.60 + 5.10 * e - 2.22 * e**2 + 4.12 * m - 4.27 * e * m - 5.09 * m**2 + 4.61 * e**2 * m**2


def draw(B, kind, n, seed, mass=None, axis=None):
    g = np.random.default_rng(seed)
    i = g.integers(0, len(B["m1"]), n)
    m1, m2, plx, a_in, e_in, motion, line, rv = [B[k][i] for k in ("m1", "m2", "plx", "a", "e", "motion", "line", "rv")]
    pair = m1 + m2
    if kind == "white dwarf":
        m3 = np.clip(np.where(g.random(n) < .9, g.normal(.62, .08, n), g.uniform(.8, 1.3, n)), .45, 1.35)
        mag = np.interp(g.uniform(.3, 9., n), AGE, WD_MAG) + (m3 - .6) + MODULUS
    elif kind == "ordinary star":
        m3 = g.uniform(.08, 1.0, n)
        mag = np.interp(m3, MASS, STAR_MAG) + MODULUS
    else:
        m3, mag = np.full(n, mass or 1.4), np.full(n, 99.)
    total = pair + m3
    if axis is None:                                                    # periods of outer companions of Sun-like stars, Raghavan et al. (2010)
        lp = g.normal(5.03, 2.28, n)
        ok, a = (lp > 4.5) & (lp < 9.6), np.cbrt((10**np.clip(lp, 4.5, 9.6) / 365.25)**2 * total)
    else:
        ok, a = np.ones(n, bool), np.full(n, float(axis))
    e, ci, M = g.uniform(0, .95, n), g.uniform(-1, 1, n), g.uniform(0, 2 * np.pi, n)
    O, w = g.uniform(0, 2 * np.pi, (2, n))
    limit = closest_stable(m2 / pair, np.clip(e_in, 0, .8)) * a_in * np.where(ci > 0, 1., .7)
    ok &= (a * (1 - e) > limit * .75) & (a > limit)
    A, C = np.cos(w) * np.cos(O) - np.sin(w) * np.sin(O) * ci, np.cos(w) * np.sin(O) + np.sin(w) * np.cos(O) * ci
    F, H = -np.sin(w) * np.cos(O) - np.cos(w) * np.sin(O) * ci, -np.sin(w) * np.sin(O) + np.cos(w) * np.cos(O) * ci
    nn, b = 2 * np.pi * np.sqrt(total / a**3), np.sqrt(1 - e * e)

    def place(t):
        q = np.mod(M + nn * t, 2 * np.pi)
        E = q + e * np.sin(q)
        for _ in range(25):
            E = E - (E - e * np.sin(E) - q) / (1 - e * np.cos(E))
        x, y = a * (np.cos(E) - e), a * b * np.sin(E)
        return C * x + H * y, A * x + F * y, E

    X, Y, E = place(0.)
    d = a * (1 - e * np.cos(E))
    vx, vy = -nn * a * a / d * np.sin(E), nn * a * a / d * b * np.cos(E)
    ve, vn, pull = C * vx + H * vy, A * vx + F * vy, m3 / total * plx
    hidden = mag >= np.interp(np.hypot(X, Y) * plx / 1000, SEPARATION, FAINTEST_G)
    bend = GM * m3 / d**3 * plx
    u = line / np.hypot(*line.T)[:, None]
    across, along = bend * (X * u[:, 1] - Y * u[:, 0]), bend * (X * u[:, 0] + Y * u[:, 1])
    s = np.maximum(-((across + BEND_ACROSS) / BEND_ACROSS_ERROR)**2, -((across - BEND_ACROSS) / BEND_ACROSS_ERROR)**2) / 2
    gaia = np.minimum(s - .5 * (along / BEND_ALONG_ERROR)**2 + .5 * (BEND_ACROSS / BEND_ACROSS_ERROR)**2, .5 * (BEND_ACROSS / BEND_ACROSS_ERROR)**2)
    chi3, chi0 = np.zeros(n), np.zeros(n)
    epochs = np.round(B["year"], 1)
    for y in np.unique(epochs):
        xe, xn, _ = place(y - T0)
        shift = (-pull * (xe - X - ve * (y - T0)), -pull * (xn - Y - vn * (y - T0)))       # the pair's own path around the third body
        for j in np.where(epochs == y)[0]:
            miss = B["value"][j] - B["expect"][i, j]
            chi3 += ((miss - shift[B["axis"][j]]) / B["err"][j])**2
            chi0 += (miss / B["err"][j])**2
    new = motion + pull[:, None] * np.c_[ve, vn]
    vt = KMS * np.hypot(*new.T) / plx
    return dict(ok=ok, hidden=hidden, gaia=gaia, chi3=chi3, chi0=chi0, passes=1000 / plx * vt / np.hypot(vt, rv))


def chance(B, kind, pool, n=400000, seeds=8):
    parts = list(pool.map(draw, [B] * seeds, [kind] * seeds, [n] * seeds, range(seeds)))
    z = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
    base, count, f, out = np.exp(-.5 * z["chi0"]).mean(), z["ok"].sum(), SHARE[kind], {}
    for label, w in (("before any test", z["ok"] * 1.), ("images, catalogue and Gaia's positions", z["ok"] * z["hidden"] * np.exp(z["gaia"])),
                     ("and the old positions", z["ok"] * z["hidden"] * np.exp(z["gaia"] - .5 * z["chi3"]) / base)):
        norm = (1 - f) + f * w.sum() / count
        out[label] = {f"pass below {x} pc": float(f * (w * (z["passes"] < x)).sum() / count / norm) for x in (1.0, 0.5)}
    return out


def cell(q):
    B, a, m, seed = q
    z = draw(B, "dark", 60000, seed, mass=m, axis=a)
    ok, base = z["ok"], np.exp(-.5 * z["chi0"]).mean()
    w = ok * np.exp(z["gaia"] - .5 * z["chi3"])
    return a, m, (ok * np.exp(z["gaia"])).sum() / max(ok.sum(), 1), w.sum() / max(ok.sum(), 1) / base, (w * (z["passes"] < 1)).sum() / max(w.sum(), 1e-300)


if __name__ == "__main__":
    B = prepare()
    grid = [(a, m) for a in (50, 60, 80, 100, 110, 120, 130, 140, 150, 200, 300, 500, 1000, 2000) for m in (.1, .2, .3, .45, .6, .8, 1., 1.4, 2., 3., 5.)]
    with ProcessPoolExecutor(4) as pool:
        out = {k: chance(B, k, pool) for k in SHARE}
        rows = list(pool.map(cell, [(B, a, m, i) for i, (a, m) in enumerate(grid)], chunksize=4))
    out["any of the three"] = {lab: {x: sum(out[k][lab][x] for k in SHARE) for x in out["white dwarf"][lab]} for lab in out["white dwarf"]}
    print("weighing of a dark body against no third body; 0.05 means ruled out at 20 to 1")
    for a in sorted({g[0] for g in grid}):
        print(f"{a:5d} au ", " ".join(f"{q[1]}:{q[2]:.2f}/{q[3]:.2f}" for q in rows if q[0] == a), " (Suns: Gaia alone / with old positions)")
    for k, v in out.items():
        print(k, json.dumps(v))
    cov = np.cov(B["expect"].T) + np.diag(B["err"]**2)
    out["misfit added by each source (values, mark)"] = {}
    miss = B["value"] - B["expect"].mean(0)
    for name in dict.fromkeys(B["names"]):
        j = [i for i, q in enumerate(B["names"]) if q == name]
        out["misfit added by each source (values, mark)"][name] = [round(float(miss[j] @ np.linalg.solve(cov[np.ix_(j, j)], miss[j])), 2), len(j), round(len(j) + 2 * (2 * len(j))**.5, 1)]
    out["misfit of all old positions together"] = [round(float(miss @ np.linalg.solve(cov, miss)), 1), len(miss)]
    print(json.dumps(out["misfit added by each source (values, mark)"]), out["misfit of all old positions together"])
    json.dump(out, open(HERE / "third_body_results.json", "w"), indent=1)
    w = csv.writer(open(HERE / "third_body_grid.csv", "w"))
    w.writerow("semi_major_axis_au mass_suns odds_gaia_alone odds_with_old_positions share_of_passes_below_1pc".split())
    w.writerows([(a, m, *(round(float(x), 4) for x in q)) for a, m, *q in rows])
