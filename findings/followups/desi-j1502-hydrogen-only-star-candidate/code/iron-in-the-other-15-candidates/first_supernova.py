#!/usr/bin/env python3
"""Which kind of first star could have made the elements in DESI J1502+3505?

Compares the star with published explosion models on two abundance scales: the usual one-dimensional one
and the one corrected for three-dimensional, non-equilibrium effects (element_limits.csv).

Usage: python3 first_supernova.py PATH_TO_STARFIT_DB
The models are part of StarFit 0.19.1 (Heger & Woosley 2010 and others). Unpack
`pip download starfit==0.19.1 --no-deps --no-binary :all:`; the folder is src/starfit/data/db.
Needs numpy, scipy, pandas. Runs in about a minute.
"""
import sys
import types
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import chi2

HERE = Path(__file__).resolve().parent
Z = dict(C=6, O=8, Na=11, Mg=12, Al=13, Si=14, Ca=20, Ti=22, Cr=24, Mn=25, Fe=26, Co=27, Ni=28)
SUN = np.array([8.46, 8.69, 6.22, 7.55, 6.43, 7.51, 6.30, 4.97, 5.62, 5.42, 7.46, 4.94, 6.20])
GRID = np.arange(-16, 4.001, 0.02)
NODES, WEIGHTS = np.polynomial.hermite_e.hermegauss(9)
WEIGHTS = WEIGHTS / WEIGHTS.sum()
HYDROGEN = 0.75
STEPS = np.linspace(0, 1, 61)


def star_db(folder):
    """StarFit's own reader, without its compiled solver."""
    root = Path(folder).resolve().parents[1]
    package = types.ModuleType("starfit")
    package.__path__ = [str(root)]
    sys.modules["starfit"] = package
    from starfit.autils.stardb import StarDB
    return lambda name: StarDB(str(Path(folder) / name), silent=True)


def yields(db):
    """log10 of the ejected number of atoms (solar masses per atomic mass unit) and the model parameters."""
    charge = [ion.Z for ion in db.ions]
    table = db.data[:, [charge.index(z) for z in Z.values()]].astype(float)
    par = {f: np.round(np.array(db.fielddata[f], float), 6) for f in db.fieldnames}
    return table, par


def least_gas(energy):
    """Smallest gas mass the explosion mixes with: Magg et al. 2020, eq. 2 (log10 of solar masses)."""
    return np.maximum(np.log10(1.9e4) + 0.96 * np.log10(np.maximum(energy, 1e-3)), 3.0)


def offset(log_gas):
    return 12 + np.log10(1.008) - (log_gas + np.log10(HYDROGEN))


def with_leak(number, par):
    """Strong fallback, with a small fraction of the inner layers escaping (Umeda & Nomoto type)."""
    pure = np.where(par["mixing"] == 0)[0]
    fractions = 10 ** np.round(np.arange(-7, -0.19, 0.2), 2)
    out, mass, energy = [], [], []
    for m in np.unique(par["mass"]):
        idx = pure[par["mass"][pure] == m]
        full = [k for k in idx if par["energy"][k] in (1.2, 1.8, 3.0, 5.0, 10.0)]
        for a in idx:
            for k in full:
                if par["remnant"][k] < par["remnant"][a] - 0.3:
                    inner = np.maximum(number[k] - number[a], 0)
                    out.append(number[a] + fractions[:, None] * inner)
                    mass += [m] * len(fractions)
                    energy += [par["energy"][a]] * len(fractions)
    return np.vstack(out), np.array(mass), np.array(energy)


def tables(star, scale, theory):
    """Log-likelihood of each element as a function of the predicted [X/H]."""
    rows = []
    for element in Z:
        s = star.loc[element]
        value = s["value_" + scale]
        if s["kind"] == "measured":
            rows.append(-0.5 * ((GRID - value) / np.hypot(s["error_" + scale], theory))**2)
        else:                                   # not seen: strength 0 (iron 0.26) +/- 1 sigma, limit = 3 sigma
            seen = 0.26 if element == "Fe" else 0.0
            p = sum(w * np.exp(-0.5 * np.minimum(
                3 * 10**np.clip(GRID + theory * g - value, -30, 6) - seen, 1e3)**2)
                for g, w in zip(NODES, WEIGHTS))
            rows.append(np.log(np.maximum(p, 1e-300)))
    return np.array(rows)


def likelihood(log_number, energy, table):
    relative = np.maximum(log_number, -40) - SUN
    first, last = offset(least_gas(energy)), offset(7.0)
    shift = first[:, None] * (1 - STEPS) + last * STEPS
    out = np.zeros((len(relative), len(STEPS)), np.float32)
    for k in range(len(Z)):
        j = np.rint((relative[:, k][:, None] + shift - GRID[0]) / 0.02).astype(int)
        out += table[k][np.clip(j, 0, len(GRID) - 1)].astype(np.float32)
    return out


def mass_weights(mass):
    """Every star mass counts in proportion to its share of the logarithmic mass scale."""
    u, count = np.unique(mass, return_counts=True)
    mid = np.sqrt(u[1:] * u[:-1])
    edges = np.r_[u[0]**2 / mid[0], mid, u[-1]**2 / mid[-1]]
    return (np.diff(np.log(edges)) / count)[np.searchsorted(u, mass)]


def main():
    load = star_db(sys.argv[1])
    log = lambda a: np.log10(np.maximum(a, 1e-60))
    ten, par = yields(load("znuc2012.S4.star.el.y.stardb.gz"))
    ten_ye, par_ye = yields(load("znuc2012.Ye.star.el.y.stardb.gz"))
    number = ten * (par["mass"] - par["remnant"])[:, None]
    number_ye = ten_ye * (par_ye["mass"] - par_ye["remnant"])[:, None]
    leak, leak_mass, leak_energy = with_leak(number, par)
    pair, pair_par = yields(load("he2sn.HW02.star.el.y.stardb.gz"))
    pair = pair * pair_par["mass"][:, None]                      # the whole star is thrown out
    rng = np.random.default_rng(5)
    i, j = rng.integers(0, len(number), (2, 40000))
    two = number[i] + 10**rng.uniform(-1, 1, 40000)[:, None] * number[j]
    classes = {
        "one supernova with fallback": (log(np.r_[number, number_ye]), np.r_[par["mass"], par_ye["mass"]],
                                        np.r_[par["energy"], par_ye["energy"]]),
        "fallback with a small leak": (log(leak), leak_mass, leak_energy),
        "two supernovae mixed": (log(two), par["mass"][i], np.maximum(par["energy"][i], par["energy"][j])),
        "pair-instability explosion": (log(pair), pair_par["mass"], np.full(len(pair), 30.0)),
    }
    star = pd.read_csv(HERE / "element_limits.csv").set_index("element")
    print(f"{'scale':<6}{'theory error':<14}{'model family':<30}{'best chi2':>10}{'p':>9}   star mass, 95% range")
    for scale in ("1D", "3D", "3D_CI"):
        for theory in (0.2, 0.3):
            table = tables(star, scale, theory)
            for name, (numbers, mass, energy) in classes.items():
                ll = likelihood(numbers, energy, table)
                worst = 2 * (table.max(1).sum() - ll.max())
                weight = np.exp(np.maximum(ll - ll.max(), -60)).mean(1) * mass_weights(mass)
                order = np.argsort(mass)
                cdf = np.cumsum(weight[order]) / weight.sum()
                lo, hi = np.interp([0.025, 0.975], cdf, mass[order])
                p = chi2.sf(worst, 1)
                rng_text = f"{lo:.0f} to {hi:.0f}" if p > 0.003 else "excluded"
                print(f"{scale:<6}{theory:<14}{name:<30}{worst:>10.1f}{p:>9.1g}   {rng_text}")


if __name__ == "__main__":
    main()
