"""Obtain flux scale and common g - i color term using PS1 DR2 stars."""

from omega_source import *


def mad(v):
    return 1.482602218 * np.nanmedian(abs(v - np.nanmedian(v)))


def solve(q):
    z = []
    stars = []
    for band, g in q.groupby("band"):
        t = g.copy().reset_index(drop=True)
        t = t[t.color.between(-0.3, 3.2)].copy().reset_index(drop=True)
        x = t.color.values - 1.0
        intercept = pd.get_dummies(t.exposure, dtype=float)
        X = np.c_[intercept.values, x]
        prior = t.groupby("exposure").zp.transform("median").values
        good = abs(t.zp.values - prior) < 0.35
        for j in range(6):
            v = np.linalg.lstsq(X[good], t.zp.values[good], rcond=None)[0]
            resid = t.zp.values - X @ v
            good = abs(resid) < max(0.08, 3.5 * mad(resid[good]))
        print(
            band,
            "photos",
            len(t),
            "retained",
            good.sum(),
            "slope",
            round(v[-1], 4),
            "rms",
            round(mad(resid[good]), 4),
        )
        t["accepted"] = good
        t["residual"] = resid
        stars.append(t)
        for j, name in enumerate(intercept.columns):
            u = t[t.exposure == name]
            a = u[u.accepted]
            z.append(
                dict(
                    exposure=name,
                    target=u.target.iloc[0],
                    date=u.date.iloc[0],
                    band=band,
                    matched=len(u),
                    n=len(a),
                    zp_at_1=v[j],
                    median=a.zp.median(),
                    scatter=mad(a.residual),
                    color_term=v[-1],
                    nJy_per_adu=10 ** (0.4 * (31.4 - v[j])),
                )
            )
    q = pd.DataFrame(z)
    q.to_csv(folder / "zeropoint.csv", index=False)
    pd.concat(stars).to_csv(folder / "reference_residuals.csv", index=False)
    print(
        q.groupby(["target", "band"])
        .agg(
            frames=("exposure", "size"),
            min_refs=("n", "min"),
            med_refs=("n", "median"),
            med_zp=("zp_at_1", "median"),
            min_zp=("zp_at_1", "min"),
            max_zp=("zp_at_1", "max"),
            scatter=("scatter", "median"),
        )
        .round(4)
        .to_string()
    )
    if np.min(q.n) < 5:
        print(q[q.n < 5].round(3).to_string(index=False))
    return q
