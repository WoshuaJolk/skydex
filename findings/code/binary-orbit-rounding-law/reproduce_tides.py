"""Every number of the entry from the attached tables. Usage: python3 reproduce_tides.py   (one to two minutes)"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.stats import rankdata
from tide_law import AU, FORMS, FROZEN, bashi_period, find_step, separation, step_with_error

HERE = Path(__file__).resolve().parent
rng = np.random.default_rng(0)
out = {}


def auc(far, score):
    r, n = rankdata(score), far.sum()
    return (r[far].sum() - n * (n + 1) / 2) / (n * (len(far) - n))


def fit(form, p0, B, floor):
    e = np.hypot(B.step_error, floor)
    r = least_squares(lambda p: np.log(form(B.radius, B.mass, B.teff, p) / B.step) / e, p0)
    scale = max(1, 2 * r.cost / (len(B) - len(p0)))
    return r.x, np.sqrt(np.linalg.inv(r.jac.T @ r.jac).diagonal() * scale), 2 * r.cost, np.sqrt(np.mean(np.log10(form(B.radius, B.mass, B.teff, r.x) / B.step) ** 2)), np.linalg.inv(r.jac.T @ r.jac) * scale


# 1. training: 45 groups in radius and mass
B = pd.read_csv(HERE / "training_steps.csv")
U = B[B.used]
o = {"groups": len(U), "stars": int(U.stars.sum())}
for k, (f, p0) in FORMS.items():
    x, s, c, rms, cov = fit(f, p0, U, 0.04)
    o[k] = dict(constants=[f"{a:.3f} +- {b:.3f}" for a, b in zip(x, s)], chi2=round(c, 1), rms_dex=round(rms, 3))
    if k == "k (R + R0)":
        draw = rng.multivariate_normal(x, cov, 20000)
        o["floor k R0 in au"] = f"{x[0] * x[1] / AU:.4f} +- {np.std(draw[:, 0] * draw[:, 1]) / AU:.4f}"
d = np.log10(U.step / FORMS["k (R + R0)"][0](U.radius, U.mass, U.teff, FROZEN["k (R + R0)"]))
o["median departure in dex"] = {n: round(float(d[g].median()), 3) for n, g in {"below 5000 K": U.teff < 5000, "5000-6500 K": U.teff.between(5000, 6500), "above 6500 K": U.teff > 6500, "mass below 1.1": U.mass < 1.1, "mass above 1.5": U.mass > 1.5}.items()}
V = B[~B.used & (B.radius > 8.5)]
o["left out: red clump and M > 1.5 giants, step / law"] = [round(float(v), 2) for v in np.percentile(V.step / FORMS["k (R + R0)"][0](V.radius, V.mass, V.teff, FROZEN["k (R + R0)"]), [0, 50, 100])]
out["training"] = o

# 2. frozen laws on other stars
D = pd.concat([pd.read_csv(HERE / "test_left_out.csv").assign(set="Gaia, stars left out"), pd.read_csv(HERE / "test_other.csv")])
EDGES = {"Gaia, stars left out": [0.5, 0.7, 0.9, 1.1, 1.4, 1.8, 2.4, 3.2, 4.5, 6, 8.5, 22, 28, 36, 50, 75, 130]}
steps = []
for name, X in D.groupby("set", sort=False):
    q = EDGES.get(name)
    if name == "Gaia, astrometric giants":
        q = [17, 20, 24, 29, 36, 46, 60, 130]
    elif q is None:
        q = np.unique(np.quantile(X.radius, np.linspace(0, 1, 5 if "eclipsing" in name else 8)))
        q[-1] += 1e-6
    least, rows = 250 if name in EDGES else 60, []
    for a, b in zip(q[:-1], q[1:]):
        Z = X[(X.radius >= a) & (X.radius < b)]
        if len(Z) >= least:
            s = step_with_error(Z.separation.to_numpy(), Z.eccentricity.to_numpy(), np.geomspace(8, 900, 80) if name in EDGES else np.geomspace(12, 500, 60))
            rows.append((name, Z.radius.median(), Z.mass.median(), Z.teff.median(), len(Z), *s))
    S = pd.DataFrame(rows, columns=["set", "radius", "mass", "teff", "stars", "step", "step_error", "ecc_inside", "ecc_outside"])
    steps.append(S)
    far, r = (X.eccentricity > 0.15).to_numpy(), {"stars": len(X)}
    base = None
    for k, p in FROZEN.items():
        f = FORMS[k][0]
        v = np.log10(S.step / f(S.radius, S.mass, S.teff, p))
        sc = np.log(X.separation / f(X.radius, X.mass, X.teff, p)).to_numpy()
        base = sc if base is None else base
        g = [auc(far[i], sc[i]) - auc(far[i], base[i]) for i in rng.integers(0, len(X), (200, len(X)))]
        r[k] = dict(median_ratio=round(10 ** v.median(), 2), rms_dex=round(np.sqrt(np.mean(v**2)), 3), auc=round(auc(far, sc), 3), auc_minus_law=f"{np.mean(g):+.3f} +- {np.std(g):.3f}")
    x, s, *_ = fit(*FORMS["k (R + R0)"], S, 0.06)
    r["refitted k, R0"] = [f"{a:.2f} +- {b:.2f}" for a, b in zip(x, s)]
    dw = X[(X.radius < 3) & (X.teff.between(4500, 7500))]
    if len(dw) > 100:
        y = (dw.eccentricity > 0.15).to_numpy()
        r["dwarfs only, auc"] = dict(stars=len(dw), law=round(auc(y, dw.separation / (dw.radius + 5.168)), 3), bashi_2023=round(auc(y, dw.separation / separation(bashi_period(dw.teff), 1.5 * dw.mass)), 3), fixed_period=round(auc(y, dw.period), 3))
    out[name] = r
pd.concat(steps).round(4).to_csv(HERE / "test_steps.csv", index=False)

# 3. controls on a sample of the training orbits
S = pd.read_csv(HERE / "training_sample.csv")
R, A, E = S.radius.to_numpy(), S.separation.to_numpy(), S.eccentricity.to_numpy()
q = [0.7, 0.9, 1.1, 1.4, 1.8, 2.4, 3.2, 4.5, 6, 8.5, 22, 28, 36, 50, 75, 130]
wide = E[A > 4 * 4.292 * (R + 5.168)]


def measure(e, r, keep=slice(None)):
    e, r, a = e[keep], r[keep], A[keep]
    v = np.array([(np.median(r[i]), find_step(a[i], e[i], np.geomspace(6, 900, 70))[1]) for i in (np.flatnonzero((r >= x) & (r < y)) for x, y in zip(q[:-1], q[1:])) if len(i) > 150])
    x = least_squares(lambda p: np.log(p[0] * (v[:, 0] + p[1]) / v[:, 1]), [4, 5], bounds=([0, -0.7], [500, 3000])).x
    return dict(k=round(x[0], 2), R0=round(x[1], 2), steps=[round(float(s), 1) for s in v[:, 1]])


c = {"real orbits": measure(E, R)}
for k, p in FROZEN.items():
    step = FORMS[k][0](S.radius, S.mass, S.teff, p).to_numpy()
    fake = np.where(rng.random(len(S)) < 1 / (1 + (step / A) ** (1 / 0.15)), rng.choice(wide, len(S)), abs(rng.normal(0, 0.04, len(S))))
    c["planted: " + k] = measure(fake, R)
c["radii shuffled"] = measure(E, rng.permutation(R))
half = rng.random(len(S)) < 0.5
c["random half 1"], c["random half 2"] = measure(E, R, half), measure(E, R, ~half)
out["controls"] = c
(HERE / "results_tides.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
