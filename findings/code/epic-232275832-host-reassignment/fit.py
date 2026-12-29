"""Transit fit of our light curve, with and without the density expected for the star. Needs numpy, batman-package, emcee."""
import csv
import pathlib
from concurrent.futures import ProcessPoolExecutor

import batman
import emcee
import numpy as np

T0 = 2457697.4744; P0 = 2.30813
rows = [r for r in csv.DictReader(open(pathlib.Path(__file__).parent / "light_curves.csv")) if r["source"] == "own"]
t = np.array([float(r["bjd_tdb"]) for r in rows]) - T0; y = np.array([float(r["flux_ppm"]) for r in rows]) / 1e6
sig = 1.4826 * np.median(np.abs(y))
near = (np.abs((t + P0 / 2) % P0 - P0 / 2) < .3) & (np.abs(y) < 12 * sig); t, y = t[near], y[near]


def model(P, T, rp, b, rho):
    m = batman.TransitParams(); m.t0, m.per, m.rp = T, P, rp
    m.a = (rho * 1410 * 6.674e-11 * (P * 86400) ** 2 / (3 * np.pi)) ** (1 / 3)
    m.inc = np.degrees(np.arccos(min(b / m.a, 1))); m.ecc, m.w, m.u, m.limb_dark = 0, 90, [.42, .22], "quadratic"
    return batman.TransitModel(m, t, supersample_factor=11, exp_time=.0204).light_curve(m) - 1


def logp(q, prior):
    P, T, rp, b, rho, ls, z = q
    if not (2.30 < P < 2.316 and abs(T) < .1 and 0 < rp < .3 and 0 <= b < 1 + rp and .02 < rho < 20 and -1 < ls < 1.5): return -np.inf
    s = sig * np.exp(ls); r = (y - model(P, T, rp, b, rho) - z) / s      # 5% outliers, five times wider
    l = np.sum(np.log(.95 * np.exp(-.5 * r * r) / s + .05 * np.exp(-.5 * (r / 5) ** 2) / (5 * s)))
    return l - (.5 * ((rho - 1.76) / .35) ** 2 if prior else 0)


def run(prior):
    rng = np.random.default_rng(2); np.random.seed(2)
    p0 = np.array([P0, 0, .038, .5, 1.7, 0, 0]) + rng.normal(size=(28, 7)) * [1e-4, .002, .002, .15, .2, .05, 1e-5]; p0[:, 3] = np.abs(p0[:, 3])
    s = emcee.EnsembleSampler(28, 7, logp, args=(prior,)); s.run_mcmc(p0, 1500); c = s.get_chain(discard=700, flat=True)
    base = model(*np.median(c[:, :5], 0)); return prior, np.percentile(c, [16, 50, 84], 0), np.percentile(c[:, 2] * 109.1 * rng.normal(.82, .05, len(c)), [16, 50, 84]), -base.min() * 1e6


if __name__ == "__main__":
    with ProcessPoolExecutor(2) as pool:
        for prior, q, R, d in pool.map(run, (True, False)):
            print("with the star's expected density (1.76 +- 0.35 solar)" if prior else "density left free")
            for i, k in enumerate(("period (d)", f"mid-transit - {T0} (d)", "radius ratio", "impact parameter", "density (solar)")):
                print(f"  {k}: {q[1][i]:.5f} +{q[2][i] - q[1][i]:.5f} -{q[1][i] - q[0][i]:.5f}")
            print(f"  radius for a star of 0.82 +- 0.05 solar radii: {R[1]:.2f} +{R[2] - R[1]:.2f} -{R[1] - R[0]:.2f} Earth radii; deepest 30-minute model point {d:.0f} ppm")
