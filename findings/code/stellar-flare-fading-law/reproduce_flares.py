"""Every number of the entry, from flares.csv. Usage: python3 reproduce_flares.py   (about a minute)"""

import json
from pathlib import Path

import numpy as np
import pandas as pd
from flare_law import C0, RIVALS, Pipeline, curve, power
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
T = pd.read_csv(HERE / "flares.csv")
Y = T.filter(regex=r"^b\d\d$").to_numpy(float)
W, STAR = T.fwhm_min.to_numpy(), T.star.to_numpy()
SETS = {
    "TESS, all 20 s flares used to build the law": T.set.isin(["train", "H1", "H3"]).to_numpy(),
    "TESS, new stars": (T.set == "H4").to_numpy(),
    "Kepler": T.set.isin(["Kepler", "GJ1243"]).to_numpy(),
}
rng = np.random.default_rng(0)


def stack(i):
    y = np.nanmedian(Y[i], 0)
    return y, np.hypot(1.2533 * 1.4826 * np.nanmedian(abs(Y[i] - y), 0) / np.sqrt(len(i)), 0.003)


def bins(mask):
    q = [0, 4, 5, 6.5, 8.5, 40] if mask.sum() > 200 else [0, 6, 40]
    return [np.flatnonzero(mask & (W >= a) & (W < b)) for a, b in zip(q[:-1], q[1:])]


def chi2(y, e, p):
    """Free height, all else fixed."""
    g = np.isfinite(y) & np.isfinite(e)
    s = np.sum((p * y / e**2)[g]) / np.sum((p * p / e**2)[g])
    return np.sum((((s * p - y) / e)[g]) ** 2), g.sum()


def free_power(i, pipe, y=None):
    y0, e = stack(i)
    y = y0 if y is None else y
    g = np.isfinite(y) & np.isfinite(e)
    f = lambda p: ((p[0] * pipe(lambda x: (1 + x / p[2]) ** -p[1]) - y) / e)[g]
    return least_squares(f, [1, 1.75, 1.667], bounds=([0.5, 0.3, 0.2], [2, 15, 30])).x[1]


def resample(i):
    stars = np.unique(STAR[i])
    where = {s: i[STAR[i] == s] for s in stars}
    return np.concatenate([where[s] for s in rng.choice(stars, len(stars))])


out = {}
for name, mask in SETS.items():
    B = bins(mask)
    P = [Pipeline(np.percentile(W[i], [17, 50, 83])) for i in B]
    S = [stack(i) for i in B]
    total, N = {"this law (1)": 0.0, **{k: 0.0 for k in RIVALS}}, 0
    for i, p, (y, e) in zip(B, P, S):
        for k in total:
            c, n = chi2(y, e, p(curve(power(np.median(W[i]))) if k == "this law (1)" else RIVALS[k]))
            total[k] += c
        N += n
    r = dict(flares=int(mask.sum()), stars=len(np.unique(STAR[mask])), points=int(N), chi2={k: round(v, 1) for k, v in total.items()})
    halves = [np.flatnonzero(mask & (W < 6)), np.flatnonzero(mask & (W >= 6))]
    r["power by length"] = []
    draws = []
    for i in halves:
        p = Pipeline(np.percentile(W[i], [17, 50, 83]))
        b = [free_power(i, p, np.nanmedian(Y[resample(i)], 0)) for _ in range(60)]
        draws.append(b)
        r["power by length"].append(dict(flares=len(i), median_width=round(np.median(W[i]), 2), power=round(free_power(i, p), 2), low=round(np.percentile(b, 16), 2), high=round(np.percentile(b, 84), 2), law=round(power(np.median(W[i])), 2)))
    r["long flares steeper, share of resamples"] = float(np.mean(np.array(draws[1]) > np.array(draws[0])))

    def constants(data, free):
        def f(q):
            v = []
            for i, p, (y, e), d in zip(B, P, S, data):
                m = p(curve(power(np.median(W[i]), q[0], q[1] if free else 0.5)))
                g = np.isfinite(d) & np.isfinite(e)
                s = np.sum((m * d / e**2)[g]) / np.sum((m * m / e**2)[g])
                v.append(((s * m - d) / e)[g])
            return np.concatenate(v)

        return least_squares(f, [C0, 0.5][: 2 if free else 1], bounds=([0.5, -1][: 2 if free else 1], [6, 2][: 2 if free else 1])).x

    y0 = [y for y, _ in S]
    boot = [[np.nanmedian(Y[resample(i)], 0) for i in B] for _ in range(60)]
    for free, key in ((False, "constant"), (True, "constant and power of width, both free")):
        x, s = constants(y0, free), np.std([constants(d, free) for d in boot], 0)
        r[key] = [f"{a:.2f} +- {b:.2f}" for a, b in zip(x, s)]
    out[name] = r
    print(name, json.dumps(r, indent=1))

m = SETS["TESS, all 20 s flares used to build the law"]
ctl = {}
for k, g in {"stars below 3300 K": T.teff < 3300, "stars above 3300 K": T.teff >= 3300, "small flares": T.peak_height < 0.2, "big flares": T.peak_height >= 0.2}.items():
    v = []
    for j in (W < 6, W >= 6):
        i = np.flatnonzero(m & g.to_numpy() & j)
        v.append([len(i), round(free_power(i, Pipeline(np.percentile(W[i], [17, 50, 83]))), 2)])
    ctl[k] = v
d = []
for _ in range(100):
    s = np.flatnonzero(m)
    q = rng.permutation(W[s])
    a, b = [free_power(s[j], Pipeline([3.6, 4.5, 5.4]) if n == 0 else Pipeline([6.8, 8.6, 13.5])) for n, j in enumerate((q < 6, q >= 6))]
    d.append(b - a)
ctl["widths shuffled among flares: long minus short"] = f"{np.mean(d):.2f} +- {np.std(d):.2f}"
one = [np.flatnonzero(m & (STAR == s)) for s in np.unique(STAR[m])]
both = np.concatenate([i for i in one if (W[i] < 6).any() and (W[i] >= 6).any()])
ctl["only stars with both short and long flares"] = [[int(j.sum()), round(free_power(both[j], Pipeline(np.percentile(W[both[j]], [17, 50, 83]))), 2)] for j in (W[both] < 6, W[both] >= 6)]
out["controls, power for flares under and over 6 minutes"] = ctl
print(json.dumps(ctl, indent=1))
(HERE / "results_flares.json").write_text(json.dumps(out, indent=1))
