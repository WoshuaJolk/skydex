"""HD 7977: orbit and closest pass with old star positions, with and without Gaia's images (tests C and D of preregistration.md).

Builds on reproduce.py of the parent entry. New here:
- the star's place on old plates and in catalogues (old_positions.csv), as offsets from the straight line of Gaia DR3
- the measured velocities sit inside the likelihood, and the orbit and its mirror image are weighed exactly.

    python3 fit.py            all fits (about 5 minutes on 4 cores), writes fit_results.json
    python3 fit.py --quick    the two main fits only
"""
import csv
import json
import os
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "code" / "hd-7977-missed-the-solar-system"))
import reproduce as r
from reproduce import (COMPANION_VELOCITY, KMS, LISTED_FLUX_RATIO, PARALLAX, STAR_VELOCITIES, T0, TYCHO_LIGHT_SHARE,
                       TYCHO_POSITION, TYCHO_YEAR, VELOCITY_SCALE_ERROR, Bovy, Data, closest_pass, elements, propagate, to_state)

DR3_LINE = (0.144, 0.010)          # mas/yr, east and north, through the 2016.0 position


def old_positions(skip=(), scale=1.0):
    """Offsets from the DR3 line; each is a mean over the years (and weights) in old_position_years.csv."""
    years = {}
    for row in csv.DictReader(open(HERE / "old_position_years.csv")):
        years.setdefault((row["source"], row["axis"]), []).append((float(row["year"]), float(row["weight"])))
    out = []
    for row in csv.DictReader(open(HERE / "old_positions.csv")):
        if any(word in row["source"] for word in skip):
            continue
        yw = np.array(years[row["source"], row["axis"]])
        out.append(dict(name=row["source"], axis=("east", "north").index(row["axis"]), years=yw[:, 0], weights=yw[:, 1] / yw[:, 1].sum(),
                        value=float(row["offset_mas"]), err=float(row["error_mas"]) * scale, light=float(row["companion_light_share"])))
    return out


class Model(r.Model):
    def __init__(self, data, old=(), star_velocity=True, companion_velocity=True, image_error_scale=1.0, **kw):
        super().__init__(data, **kw)
        self.old, self.star_velocity, self.companion_velocity = list(old), star_velocity, companion_velocity
        data.a, data.b = data.a / image_error_scale**2, data.b / image_error_scale**2

    def positions_part(self, theta, state, mass):
        """Gaia, Tycho-2 and old positions; the six linear unknowns (place, motion, parallax, pull) are solved exactly."""
        d, share = self.d, theta[:, 7] / mass
        pos, _ = propagate(state, mass, d.t)
        sep = (pos[:, :, 0] * d.sin + pos[:, :, 1] * d.cos) * PARALLAX
        x = np.clip((sep - d.pull_grid[0]) / (d.pull_grid[1] - d.pull_grid[0]), 0, len(d.pull_grid) - 1.000001)
        i, k = x.astype(int), np.arange(len(d.t))[None, :]
        pull = d.pull[k, i] * (1 - (x - i)) + d.pull[k, i + 1] * (x - i)
        n, m = sep.shape
        rows = [(np.array([TYCHO_YEAR[j]]), np.ones(1), j, TYCHO_POSITION[j], self.tycho_error or 1e6, TYCHO_LIGHT_SHARE) for j in (0, 1)]
        rows += [(q["years"], q["weights"], q["axis"], q["value"] + (DR3_LINE[q["axis"]] * (q["years"] - 2016.0) * q["weights"]).sum(),
                  q["err"], q["light"]) for q in self.old]
        D, y, var = np.zeros((n, m + len(rows), 6)), np.empty((n, m + len(rows))), np.empty((n, m + len(rows)))
        D[:, :m, 0], D[:, :m, 1], D[:, :m, 2] = d.sin, d.cos, d.plx_factor
        D[:, :m, 3], D[:, :m, 4], D[:, :m, 5] = d.sin * d.t, d.cos * d.t, LISTED_FLUX_RATIO * pull
        y[:, :m], var[:, :m] = d.w + share[:, None] * sep, d.err**2 + np.exp(2 * theta[:, 8:9])
        path, _ = propagate(state, mass, np.concatenate([q[0] for q in rows]) - T0)
        c = 0
        for j, (yy, w, axis, value, err, light) in enumerate(rows):
            rel = (path[:, c:c + len(yy), axis] * w).sum(1)
            c += len(yy)
            D[:, m + j, axis], D[:, m + j, 3 + axis] = 1, (w * (yy - T0)).sum()
            y[:, m + j], var[:, m + j] = value + (share - light) * rel * PARALLAX, err * err
        W = D / var[:, :, None]
        N, R = np.einsum("nki,nkj->nij", W, D), np.einsum("nki,nk->ni", W, y)
        N[:, 5, 5] += 1e-6
        L = np.linalg.solve(N, R[:, :, None])[:, :, 0]
        return L, N, (y**2 / var).sum(1) - (R * L).sum(1), -0.5 * np.log(var[:, :m]).sum(1)

    def velocity_part(self, theta):
        """ln likelihood of the velocities for the orbit as it stands and for its mirror image; the pair's own velocity is free."""
        mass = theta[:, 6] + theta[:, 7]
        share, years, spans = theta[:, 7] / mass, [], []
        for first, last, _, _ in STAR_VELOCITIES:
            q = np.linspace(first, last, 6 if last > first else 1)
            spans.append((len(years), len(years) + len(q)))
            years += list(q)
        years.append(COMPANION_VELOCITY[0])
        _, vz = propagate(to_state(theta), mass, np.array(years) - T0)
        vz = vz * KMS
        seen, W = np.array([q[2] for q in STAR_VELOCITIES]), 1 / np.array([q[3] for q in STAR_VELOCITIES])**2
        rel = np.array([vz[:, a:b].mean(1) for a, b in spans]).T
        lnl, centre = [], []
        for sign in (1, -1):
            v = seen + share[:, None] * rel * sign
            c, q = (v * W).sum(1) / W.sum(), np.zeros(len(theta))
            if self.star_velocity:
                q += ((v - c[:, None])**2 * W).sum(1)
            if self.companion_velocity:
                q += ((sign * vz[:, -1] - COMPANION_VELOCITY[1]) / COMPANION_VELOCITY[2])**2
            lnl.append(-0.5 * q)
            centre.append(c)
        return np.array(lnl), np.array(centre), 1 / np.sqrt(W.sum())

    def log_posterior(self, theta):
        lp = super().log_posterior(theta)
        ok = np.isfinite(lp)
        if (self.star_velocity or self.companion_velocity) and ok.any():
            v = self.velocity_part(theta[ok])[0]
            lp[ok] += np.logaddexp(v[0], v[1])
        return lp


def run(model, seed=1, steps=3000, burn=1000, thin=20):
    rng = np.random.default_rng(seed + 100)
    theta, _, _, acc, rhat = r.sample(model, walkers=128, steps=steps, burn=burn, thin=thin, seed=seed)
    theta = r.fold(theta)
    v, centre, se = model.velocity_part(theta)
    side = np.where(rng.random(len(theta)) < 1 / (1 + np.exp(np.clip(v[1] - v[0], -500, 500))), 0, 1)
    theta[:, [2, 5]] *= np.where(side == 0, 1, -1)[:, None]
    rv = rng.normal(centre[side, np.arange(len(theta))], np.hypot(se, VELOCITY_SCALE_ERROR))
    state, mass = to_state(theta), theta[:, 6] + theta[:, 7]
    L, N, _, _ = model.positions_part(theta, state, mass)
    linear = np.array([rng.multivariate_normal(a, np.linalg.inv(b)) for a, b in zip(L, N)])
    parallax = linear[:, 2] + 0.03 + rng.normal(0, 0.02, len(theta))          # DR4 zero point and its error, as in the parent entry
    d, t, _ = closest_pass(parallax, linear[:, 3], linear[:, 4], rv, Bovy())
    a, e, period, inc = elements(state, mass)
    return dict(theta=theta, linear=linear, rv=rv, d=d, t=t, a=a, e=e, P=period, inc=inc, acc=acc, rhat=rhat)


RUNS = {
    "without images": dict(images=False),
    "without images, old errors x1.3": dict(images=False, old_scale=1.3),
    "without images, without Harvard": dict(images=False, skip=("Harvard",)),
    "without images, without Hamburg": dict(images=False, skip=("Hamburg",)),
    "without images, without UCAC5, 2MASS, URAT1": dict(images=False, skip=("UCAC5", "2MASS", "URAT1")),
    "without images, companion 0.5 +- 0.25 Suns": dict(images=False, mass_prior=(0.5, 0.25)),
    "without images, without the companion's velocity": dict(images=False, companion_velocity=False),
    "without images, without old positions": dict(images=False, no_old=True),
    "everything, image errors x1.3 (adopted)": dict(image_error_scale=1.3),
    "everything, image errors as published": dict(),
    "everything, image errors x2": dict(image_error_scale=2.0),
    "everything, no assumed companion mass, x1.3": dict(image_error_scale=1.3, mass_prior=None),
}


def job(name):
    k = dict(RUNS[name])
    old = [] if k.pop("no_old", False) else old_positions(k.pop("skip", ()), k.pop("old_scale", 1.0))
    steps = 3000 if k.get("images", True) else 4000
    return name, run(Model(Data(), old=old, **k), steps=steps, burn=steps // 3)


def ranges(x):
    q = np.percentile(x, [50, 15.87, 84.13, 2.5, 97.5])
    return dict(median=round(q[0], 3), range68=[round(q[1], 3), round(q[2], 3)], range95=[round(q[3], 3), round(q[4], 3)])


if __name__ == "__main__":
    names = [n for n in RUNS if "--quick" not in sys.argv or n in ("without images", "everything, image errors x1.3 (adopted)")]
    out, keep = {}, {}
    with ProcessPoolExecutor(4) as pool:
        for name, o in pool.map(job, names):
            out[name] = dict(closest_pass_pc=ranges(o["d"]), million_years_ago=ranges(-o["t"]), share_below_1pc=float((o["d"] < 1).mean()),
                             motion_mas_yr=ranges(np.hypot(o["linear"][:, 3], o["linear"][:, 4])), period_yr=ranges(o["P"]), semi_major_axis_au=ranges(o["a"]),
                             eccentricity=ranges(o["e"]), companion_suns=ranges(o["theta"][:, 7]), samples=len(o["d"]))
            q = out[name]["closest_pass_pc"]
            print(f"{name:50s} pass {q['median']:.2f} pc (95% {q['range95'][0]:.2f} to {q['range95'][1]:.2f}), below 1 pc {out[name]['share_below_1pc']:.4f}, "
                  f"period {out[name]['period_yr']['median']:.1f} ({out[name]['period_yr']['range95'][0]:.1f} to {out[name]['period_yr']['range95'][1]:.1f})", flush=True)
            keep[name] = np.round(o["d"], 3)
    if "--quick" not in sys.argv:
        json.dump(out, open(HERE / "fit_results.json", "w"), indent=1)
        cols = ["without images", "without images, without old positions", "everything, image errors x1.3 (adopted)"]
        n = 1500
        with open(HERE / "closest_pass_samples.csv", "w") as f:
            w = csv.writer(f)
            w.writerow(["without_images", "without_images_or_old_positions", "everything"])
            w.writerows(zip(*[keep[c][np.linspace(0, len(keep[c]) - 1, n).astype(int)] for c in cols]))
