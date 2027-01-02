"""Tides and projected obliquities. Run offline, optionally with --write or --sources sample.csv nea.csv."""

import argparse
from pathlib import Path
from math import comb
import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.special import expit, softmax
from scipy.stats import norm

here = Path(__file__).resolve().parent
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument("--write", action="store_true")
cli.add_argument("--sources", nargs=2)
args = cli.parse_args()


def check(name, data):
    data = pd.DataFrame(data)
    path = here / (name + ".csv")
    if args.write:
        data.to_csv(path, index=False, float_format="%.12g")
    pd.testing.assert_frame_equal(
        pd.read_csv(path),
        data.reset_index(drop=True),
        check_dtype=False,
        rtol=1e-9,
        atol=1e-9,
    )


if args.sources:
    parent, archive = map(pd.read_csv, args.sources)
    a = parent.query("lambda_err_deg < 50").merge(
        archive, left_on="planet", right_on="pl_name", how="left", validate="1:1"
    )
    assert a.gaia_dr4_id.nunique() == len(a) == 183
    for key, ref in [
        ("period_d", "pl_orbper"),
        ("teff_k", "st_teff"),
        ("planet_mass_mjup", "pl_bmassj"),
    ]:
        np.testing.assert_allclose(a[key], a[ref], rtol=0.0001)
    check(
        "systems",
        a[
            [
                "planet",
                "teff_k",
                "period_d",
                "planet_mass_mjup",
                "lambda_abs_deg",
                "lambda_err_deg",
                "companion_sep_au",
                "dec_deg",
                "st_mass",
                "st_rad",
                "pl_ratdor",
                "st_age",
                "distance_pc",
                "g_mag",
                "pl_projobliq",
                "pl_projobliqerr1",
                "pl_projobliqerr2",
            ]
        ],
    )

a = pd.read_csv(here / "systems.csv")
assert len(a) == a.planet.nunique() == 183
T = (a.teff_k.to_numpy() - 6100) / 500
c = a.companion_sep_au.between(50, 2000).to_numpy()
ell = a.lambda_abs_deg.to_numpy()
e = a.lambda_err_deg.to_numpy()
y = (ell > 10) & (ell > 2 * e)
assert (c.sum(), (c & y).sum(), (~c & y).sum()) == (48, 21, 40)
ms = a.st_mass.to_numpy()
mp = a.planet_mass_mjup.to_numpy() * 0.000954588
sma = ((ms + mp) * (a.period_d.to_numpy() / 365.25) ** 2) ** (1 / 3)
q = np.log10(mp / ms)
r = np.log10(0.00465047 * a.st_rad.to_numpy() / sma)
f = 2 * q + 6 * r
assert np.isfinite(f).all()
tb = np.digitize(a.teff_k, [5700, 6100, 6400, 6800])
fb = np.digitize(f, np.quantile(f, [1 / 3, 2 / 3]))
bins = tb * 3 + fb
check(
    "diagnostics",
    dict(
        planet=a.planet,
        with_companion=c.astype(int),
        tilted=y.astype(int),
        a_au=sma,
        log10_forcing=f,
        T_bin=tb,
        forcing_bin=fb,
    ),
)


def fit(label, *cols, z=y, keep=None, term=1):
    X = np.column_stack([np.ones(len(c)), c, *cols])
    valid = np.isfinite(X).all(axis=1)
    if keep is not None:
        valid &= keep
    X = X[valid]
    Z = z[valid].astype(float)
    b = np.zeros(X.shape[1])
    for _ in range(60):
        p = expit(X @ b)
        info = (X.T * (p * (1 - p))) @ X
        step = np.linalg.solve(info, X.T @ (Z - p))
        b += step
        if abs(step).max() < 1e-10:
            break
    else:
        raise RuntimeError(label)
    se = np.sqrt(np.linalg.inv(info)[term, term])
    lo, odds, hi = np.exp(b[term] + se * np.array([-1.96, 0, 1.96]))
    return dict(
        test=label,
        n=len(X),
        companion_n=int(X[:, 1].sum()),
        tilted_with=int(Z @ X[:, 1]),
        tilted_other=int(Z.sum() - Z @ X[:, 1]),
        odds=odds,
        lo=lo,
        hi=hi,
        p=2 * norm.sf(abs(b[term] / se)),
    )


alt_l = abs((a.pl_projobliq.to_numpy() + 180) % 360 - 180)
alt_e = np.maximum(
    abs(a.pl_projobliqerr1.to_numpy()), abs(a.pl_projobliqerr2.to_numpy())
)
alt_keep = np.isfinite(alt_l) & (alt_e < 50)
alt_y = (alt_l > 10) & (alt_l > 2 * alt_e)
print(
    "Alternative angles",
    alt_keep.sum(),
    "changes",
    a.planet[(alt_y != y) & alt_keep].tolist(),
)
models = [
    fit("temperature", T),
    fit("temperature and forcing", T, f),
    fit("separate mass ratio and radius terms", T, q, r),
    fit("alternate radius exponent", T, 2 * q + 8.5 * r),
    fit("quadratic temperature", T, T * T, f),
    fit("split slopes at 6250 K", T, T >= 0.3, f, f * (T >= 0.3)),
    fit("archive a/Rstar", T, 2 * q - 6 * np.log10(a.pl_ratdor)),
    fit("add log age", T, f, np.log10(a.st_age)),
    fit(
        "exclude wider or closer only",
        T,
        f,
        keep=c | a.companion_sep_au.isna().to_numpy(),
    ),
    fit("south of minus 30", T, f, keep=a.dec_deg.to_numpy() < -30),
    fit("add log error", T, f, np.log(e)),
    fit("error <= 10", T, f, keep=e <= 10),
    fit("error < 20", T, f, keep=e < 20),
    fit("angle only", T, f, z=ell > 10),
    fit("outcome is error <= 10", T, f, z=e <= 10),
    fit(
        "precision outcome with distance and G",
        T,
        f,
        np.log(a.distance_pc),
        a.g_mag,
        z=e <= 10,
    ),
    fit("tilt with distance and G", T, f, np.log(a.distance_pc), a.g_mag),
    fit("interaction ratio for error <= 10", T, f, e <= 10, c & (e <= 10), term=-1),
    fit("original angles on overlap", T, f, keep=alt_keep),
    fit("NASA angles on overlap", T, f, keep=alt_keep, z=alt_y),
]
check("models", models)
print(pd.DataFrame(models).round(4).to_string(index=False))
curve = []
for floor in range(10, 91, 5):
    row = fit("floor", T, f, z=(ell > floor) & (ell > 2 * e))
    curve.append(dict(degrees=floor, null=1, **row))
check("thresholds", curve)
loo = [fit(name, T, f, keep=np.arange(len(a)) != i) for i, name in enumerate(a.planet)]
check("influence", loo)
print(
    "Leave-one-out extremes", min(x["odds"] for x in loo), max(x["odds"] for x in loo)
)


def exact(label, groups):
    # Count all assignments preserving companion and tilt totals in each stratum.
    poly = np.array([1], dtype=object)
    informative = 0
    for g in np.unique(groups):
        k = groups == g
        n, v, u = map(int, [sum(k), sum(k & y), sum(k & c)])
        poly = np.convolve(
            poly,
            np.array(
                [comb(v, j) * comb(n - v, u - j) for j in range(u + 1)], dtype=object
            ),
        )
        if 0 < v < n and 0 < u < n:
            informative += n
    j = np.flatnonzero(poly)
    logw = np.log(poly[j].astype(float))

    def dist(logodds):
        return softmax(logw + j * logodds)

    def solve(fn):
        return np.exp(brentq(lambda x: fn(dist(x)), -20, 20))

    obs = (y & c).sum()
    h = dist(0)
    return dict(
        grouping=label,
        n_informative=informative,
        observed=obs,
        expected=h @ j,
        odds=solve(lambda p: p @ j - obs),
        lo=solve(lambda p: p[j >= obs].sum() - 0.025),
        hi=solve(lambda p: p[j <= obs].sum() - 0.025),
        p=min(1, 2 * min(h[j >= obs].sum(), h[j <= obs].sum())),
    )


tests = [
    exact("temperature", tb),
    exact("temperature and forcing", bins),
    exact("temperature and median forcing", tb * 2 + (f > np.median(f))),
    exact("temperature and error", tb * 4 + np.digitize(e, [5, 10, 20])),
    exact("temperature, forcing, error <=10", bins * 2 + (e <= 10)),
]
print(pd.DataFrame(tests).round(5).to_string(index=False))
check("exact", tests)
rng = np.random.default_rng(715)
counts = np.zeros(100000, dtype=int)
for i in np.unique(bins):
    k = bins == i
    counts += rng.hypergeometric(
        (k & y).sum(), (k & ~y).sum(), (k & c).sum(), len(counts)
    )
p_mc = 2 * np.mean(counts >= (c & y).sum())
print(
    "Simulated two-sided tail", p_mc, "median errors", np.median(e[c]), np.median(e[~c])
)
assert abs(p_mc - tests[1]["p"]) < 0.002
