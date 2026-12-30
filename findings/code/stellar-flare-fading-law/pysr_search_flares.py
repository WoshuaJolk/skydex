"""The two PySR searches. Usage: python3 pysr_search_flares.py   (needs PySR; about five minutes)

1. Height against time after the peak, all training flares together, no exponential offered at first.
2. Height against time and flare width, eight width groups of the 1,103 TESS flares."""

from pathlib import Path

import numpy as np
import pandas as pd
from flare_law import EDGES, MID, Pipeline, curve, power
from pysr import PySRRegressor

T = pd.read_csv(Path(__file__).resolve().parent / "flares.csv")
Y, W = T.filter(regex=r"^b\d\d$").to_numpy(float), T.fwhm_min.to_numpy()


def stack(i, floor):
    y = np.nanmedian(Y[i], 0)
    return y, np.hypot(1.2533 * 1.4826 * np.nanmedian(abs(Y[i] - y), 0) / len(i) ** 0.5, floor)


def search(X, y, e, names, powers, unary, size, seed):
    extra = dict(constraints={"^": (-1, 5 if len(names) > 1 else 1)}) if powers else {}
    if unary:
        extra["nested_constraints"] = {u: {v: 0 for v in unary} for u in unary}
    m = PySRRegressor(niterations=2000, timeout_in_seconds=60, populations=20, maxsize=size, binary_operators=["+", "-", "*", "/"] + ["^"] * powers, unary_operators=unary, progress=False, verbosity=0, random_state=seed, precision=64, **extra)
    m.fit(X, y, weights=e**-2 / np.mean(e**-2), variable_names=names)
    q = m.equations_
    q["chi2"] = q.loss * np.sum(e**-2)
    print(names, unary, "with powers" if powers else "")
    print(q[["complexity", "chi2", "equation"]].to_string())


y, e = stack(np.flatnonzero(T.set == "train"), 0.002)
search(MID[:, None], y, e, ["t"], 0, [], 15, 1)
search(MID[:, None], y, e, ["t"], 1, ["exp"], 15, 2)

tess = T.set.isin(["train", "H1", "H3"]).to_numpy()
q = np.quantile(W[tess], np.linspace(0, 1, 9))
rows = []
for a, b in zip(q[:-1], q[1:]):
    i = np.flatnonzero(tess & (W >= a) & (W <= b))
    y, e = stack(i, 0.003)
    w = np.median(W[i])
    f = curve(power(w, 1.916, 0.539))  # only used to put back the small part that the baseline step removes
    seen = Pipeline(np.percentile(W[i], [17, 50, 83]))(f)
    true = np.array([f(np.linspace(u, v, 30)).mean() for u, v in zip(EDGES[:-1], EDGES[1:])])
    s = np.sum(seen * y / e**2) / np.sum(seen**2 / e**2)
    rows += [(x, w, v / s + g - h, u / s) for x, v, u, g, h in zip(MID, y, e, true, seen)]
D = np.array(rows)
for k, unary in enumerate((["exp"], ["exp", "log", "sqrt"], [])):
    search(D[:, :2], D[:, 2], D[:, 3], ["x", "w"], 1, unary, 17, k + 1)
