"""Four smaller checks of this follow-up. Needs the packages of pipeline.py.

python extra_checks.py entry REPO    the entry's own RR Lyrae stars and Cepheids, split by colour. REPO: a clone of github.com/nirbhaysax/dr4-colour-factor
python extra_checks.py constant      constant stars, after: python pipeline.py fetch constant
  - errors of the best multiple of the column from resampling the stars
  - size of the assumed colour error, from the differences between the CCDs of a visit
  - one smooth response curve in colour, fitted to the constant stars and compared with the RR Lyrae stars
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pipeline as p

NB, COLOUR = p.NB, slice(0, 2 * p.NB)
RRL, USED = 1.578, 1.43  # median nu_eff of the RR Lyrae stars; the default of DR4 (1/um)


def scale(y, x, cov):
    """Best multiple of x that fits y, its error, chi-square for 0, 1 and the best multiple"""
    w = np.linalg.pinv(cov, rcond=1e-8, hermitian=True)
    q = x @ w @ y / (x @ w @ x)
    return q, (x @ w @ x) ** -0.5, *((y - k * x) @ w @ (y - k * x) for k in (0, 1, q))


def corr(a, b):
    return np.corrcoef(a, b)[0, 1]


# ---------------------------------------------------------------- the entry's own data


def entry(repo):
    rng = np.random.default_rng(1)
    up = np.triu_indices(54)  # per star: 20 time blocks for each field and 14 terms for the CCD rows
    for name, reduced, sample, result, key, first in (
        ("RR Lyrae stars", "reduced_rrl.npz", "c1_full_analysis_sample.csv", "c1_pf17b.json", "c1_pf17b_time{}_ratio", 0),
        ("Cepheids", "reduced_cepheids.npz", "c1_v5_sample.csv", "c1_v5c.json", "c1_v5c_ratio{}", 1),
    ):
        z = np.load(repo / "data/derived" / reduced)
        f = np.zeros((len(z["b"]), 54, 54))
        f[:, up[0], up[1]] = z["F"]
        f += np.triu(f, 1).transpose(0, 2, 1)
        ratio = [json.loads((repo / "results" / result).read_text())[key.format(j)] for j in (1, 2)]  # the entry's calibration by simulations
        s = pd.read_csv(repo / "data/derived" / sample).drop_duplicates("source_id").set_index("source_id").reindex(z["source_id"].astype("int64"))
        nu = s.nu_eff_used_in_astrometry.to_numpy()
        ok = np.isfinite(nu)
        if "primary" in s:
            ok &= s.primary.astype(str).isin(["1", "True"]).to_numpy()

        def best(i):
            h = f[i].sum(0)
            a = np.linalg.pinv(h, rcond=1e-6, hermitian=True)
            for j in (0, 1):
                b, k = z["b"][i] / ratio[j], slice(j * NB + first, (j + 1) * NB)
                m = a @ b.sum(0)
                e = b - f[i] @ m
                w = np.diag(h)[k]
                level = np.eye(len(w)) - np.outer(np.ones(len(w)), w / w.sum())
                yield scale(level @ m[k], level @ (a @ z["p"][i].sum(0))[k], level @ (a @ (e.T @ e) @ a)[k, k] @ level.T)[0]

        print(f"{name} of the entry: best multiple of the column (preceding, following) by nu_eff")
        edge = np.quantile(nu[ok], [0, 1 / 3, 2 / 3, 1])
        for lo, hi in zip(edge[:-1], edge[1:], strict=True):
            i = np.flatnonzero(ok & (nu >= lo) & (nu <= hi))
            q, e = list(best(i)), np.std([list(best(rng.choice(i, len(i)))) for _ in range(60)], axis=0)
            print(f"  {np.median(nu[i]):.3f} ({len(i)} stars): {q[0]:.2f} +- {e[0]:.2f}, {q[1]:.2f} +- {e[1]:.2f}")


# ---------------------------------------------------------------- constant stars


def smooth_curve(q, dnu, rrl):
    """Measured - column = a(t) + b(t) (nu - 1.47). A star that DR4 took at 1.43 but whose colour is 1.43 + dnu shows the mean between the two"""
    x = USED + dnu / 2 - 1.47
    f, y = q[:, COLOUR, COLOUR], q[:, COLOUR, -1] - q[:, COLOUR, -2]
    x1, x2 = x[:, None, None], (x**2)[:, None, None]
    f = np.concatenate([np.concatenate([f, f * x1], 2), np.concatenate([f * x1, f * x2], 2)], 1)
    y = np.concatenate([y, y * x[:, None]], 1)
    a = np.linalg.pinv(f.sum(0), rcond=1e-9, hermitian=True)
    k = a @ y.sum(0)
    e = y - f @ k
    cov, level = a @ (e.T @ e) @ a, np.eye(NB) - 1 / NB
    for j, (d, v) in enumerate(rrl):
        i = np.r_[j * NB : (j + 1) * NB, (j + 2) * NB : (j + 3) * NB]
        to = level @ np.hstack([np.eye(NB), (RRL - 1.47) * np.eye(NB)])
        m, d = to @ k[i], level @ d
        s = scale(d, m, level @ v @ level + to @ cov[np.ix_(i, i)] @ to.T)
        shifted = max(corr(np.roll(m, n), d) for n in range(1, NB))
        print(f"  field {j + 1}: predicted rms {np.sqrt((m**2).mean()):.2f}, RR Lyrae stars {np.sqrt((d**2).mean()):.2f} = {s[0]:.2f} +- {s[1]:.2f} of the prediction")
        print(f"    correlation {corr(m, d):.2f} (up to {shifted:.2f} if shifted in time); chi2 with no mismatch {s[2]:.0f}, as predicted {s[3]:.0f}")


def constant():
    c = json.loads((p.HERE / "curves.json").read_text())["curves"]
    rrl = [(np.array(c[f"rrl_new_{j}"]["measured"]) - np.array(c[f"rrl_new_{j}"]["column"]), np.array(c[f"rrl_new_{j}"]["cov"])) for j in (1, 2)]
    s = pd.read_csv(p.HERE / "stars_constant.csv").set_index("source_id")
    sky = pd.read_parquet(p.OUT / "constant_sky.parquet")
    got = [(i, q, d.cc.sum(), d.cy.sum()) for i, d in sky.groupby("source_id") if s.group[i].startswith("wrong") and (q := p.star(d, dnu=s.dnu[i])) is not None]
    ids, q, cc, cy = (np.array(x) for x in zip(*got, strict=True))
    dnu, group = s.dnu.reindex(ids).to_numpy(), s.group.reindex(ids).to_numpy()
    rng = np.random.default_rng(1)

    def numbers(i):
        r = list(p.curves(*p.solve(q[i], COLOUR)))
        return [*(scale(m, x, v)[0] for m, v, x in r), *(corr(m - x, d) for (m, _, x), (d, _) in zip(r, rrl, strict=True)), -(cy * dnu)[i].sum() / (cc * dnu**2)[i].sum()]

    for g in ("wrong_blue", "wrong_red"):
        i = np.flatnonzero(group == g)
        a, e = numbers(i), np.std([numbers(rng.choice(i, len(i))) for _ in range(200)], axis=0)
        print(f"{g} ({len(i)} stars), errors from resampling the stars")
        print(f"  best multiple of the column: {a[0]:.2f} +- {e[0]:.2f}, {a[1]:.2f} +- {e[1]:.2f}")
        print(f"  correlation with the RR Lyrae mismatch: {a[2]:.2f} +- {e[2]:.2f}, {a[3]:.2f} +- {e[3]:.2f}")
        print(f"  colour error within visits / assumed: {a[4]:.2f} +- {e[4]:.2f}")
    print("one smooth response curve for all colours, from the constant stars")
    smooth_curve(q, dnu, rrl)


if __name__ == "__main__":
    np.set_printoptions(precision=2, suppress=True)
    if sys.argv[1:2] == ["entry"]:
        entry(Path(sys.argv[2]))
    else:
        constant()
