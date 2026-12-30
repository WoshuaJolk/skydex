"""The brightness of AT 2022sfb: fit of a passing star, equality of the colours, brightness on the two nights of the spectra.

Reads ../tables/ztf_nights.csv, writes ../tables/light_curve.json.
Run: python light_curve.py      needs numpy, pandas, scipy (about one minute)

The quasar flickers by itself. The fit therefore allows a random walk that always returns to the average (a "damped random walk"),
one part common to all colours and one part per colour, on top of the measuring errors. How strong and how fast the flicker is
is measured first, in the quiet years alone; the curve of the passing star is then fitted to all nights with that flicker.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
T = HERE.parent / "tables" if (HERE.parent / "tables").is_dir() else HERE      # the tables: ../tables, or beside this program
LIVERPOOL, KECK = 59815.02, 60846.42                           # the two spectra, MJD
CURVE = ("maximum_MJD", "closest_approach", "time_scale_days", "amplitude_r_over_g", "amplitude_i_over_g", "level_g", "level_r", "level_i")
START = np.array([59819.0, .37, 42, 1.05, 1, 1, 1, 1]); STEP = np.array([1, .02, 3, .04, .05, .03, .03, .03])
FLICKER = ("strength", "days", "strength per colour", "error scale"); FSTART = np.log([.08, 230, .03, 1.2]); FSTEP = np.array([.2, .4, .4, .05])


def lens(t, t0, u0, te):
    """Magnification of a point source by a single star."""
    u2 = u0 ** 2 + ((np.asarray(t, float) - t0) / te) ** 2
    return (u2 + 2) / np.sqrt(u2 * (u2 + 4))


def fit(cost, start, step, rounds=3):
    """Lowest cost in units of the expected errors, and errors from the curvature there."""
    p = np.array(start, float)
    for _ in range(rounds):
        p0 = p.copy(); r = minimize(lambda q: cost(p0 + q * step), np.zeros(len(p)), method="L-BFGS-B", options=dict(maxiter=80)); p = p0 + r.x * step
    n, h = len(p), 0.35; g = lambda q: cost(p + q * step); I = np.eye(n) * h; H = np.zeros((n, n)); c0 = g(np.zeros(n)); up = [g(I[i]) for i in range(n)]; dn = [g(-I[i]) for i in range(n)]
    for i in range(n):
        H[i, i] = (up[i] - 2 * c0 + dn[i]) / h ** 2
        for j in range(i):
            H[i, j] = H[j, i] = (g(I[i] + I[j]) - g(I[i] - I[j]) - g(I[j] - I[i]) + g(-I[i] - I[j])) / (4 * h * h)
    return p, np.sqrt(np.diag(np.linalg.inv(H))) * step


def main():
    d = pd.read_csv(T / "ztf_nights.csv").sort_values("mjd").reset_index(drop=True)
    t, f, e, b = d.mjd.values, d.brightness_quiet_is_1.values, d.error.values, d["filter"].map(dict(g=0, r=1, i=2)).values; y = np.log(f)

    def cov(p, k):
        x = np.exp(-np.abs(t[k][:, None] - t[k][None, :]) / np.exp(p[1])); same = b[k][:, None] == b[k][None, :]
        c = np.exp(2 * p[0]) * x + np.exp(2 * p[2]) * x * same; c[np.diag_indices(k.sum())] += (e[k] / f[k]) ** 2 * np.exp(2 * p[3]); return c

    quiet = np.abs(t - START[0]) > 200; G = np.array([b[quiet] == i for i in range(3)], float).T

    def flicker_cost(p):                                       # the average level of each colour is fitted along the way
        if np.any(np.abs(p - FSTART) > 4):
            return 1e9
        L = cho_factor(cov(p, quiet), lower=True, check_finite=False); A = G.T @ cho_solve(L, G); m = np.linalg.solve(A, G.T @ cho_solve(L, y[quiet])); r = y[quiet] - G @ m
        return 0.5 * r @ cho_solve(L, r) + np.log(np.diag(L[0])).sum() + 0.5 * np.linalg.slogdet(A)[1]

    fl, dfl = fit(flicker_cost, FSTART, FSTEP); C = cov(fl, np.ones(len(t), bool)); L = cho_factor(C, lower=True)

    def model(p):
        a = lens(t, *p[:3]) - 1; return np.log(np.array(p[5:8])[b] * (1 + np.array([1, p[3], p[4]])[b] * a))

    def cost(p):
        if not (0 < p[1] < 2 and 5 < p[2] < 300 and min(p[3:8]) > 0.2):
            return 1e9
        r = y - model(p); return 0.5 * r @ cho_solve(L, r, check_finite=False)

    p, err = fit(cost, START, STEP)
    out = {"nights": {k: int((d["filter"] == k).sum()) for k in "gri"},
           "flicker in the quiet years, value and one-sigma range": {k: [float(f"{np.exp(a + i * s):.3g}") for i in (0, -1, 1)] for k, a, s in zip(FLICKER, fl, dfl)},
           "curve of a passing star, value and error": {k: [round(float(a), 3), round(float(s), 3)] for k, a, s in zip(CURVE, p, err)}, "largest magnification": round(float(lens(p[0], *p[:3])), 2)}

    q = np.abs(t - p[0]) > 200; night = {}
    for k, i in (("g", 0), ("r", 1), ("i", 2)):
        s = (b == i) & (np.abs(t - LIVERPOOL) < 6); c, v = np.polyfit(t[s] - LIVERPOOL, f[s], 1, w=1 / e[s], cov="unscaled"); near = (b == i) & (np.abs(t - KECK) < 65)
        night[k] = {"average of the quiet nights": round(float(f[q & (b == i)].mean()), 3), "Liverpool night (straight line through the nights within 6 days)": [round(float(c[1]), 2), round(float(v[1, 1] ** .5), 2)]}
        if near.sum() > 5:
            night[k]["average within 65 days of the Keck night"] = [round(float(f[near].mean()), 2), round(float(f[near].std() / near.sum() ** .5), 2)]
    out["brightness, average of the quiet nights = 1"] = night
    r = y - model(p); late = (t - p[0] > 52) & (t - p[0] < 126)
    # one free factor for the days 52 to 126 after the maximum: how far is it from 1, flicker included
    z = late.astype(float); w = cho_solve(L, z); a = float(w @ r / (w @ z)); s = float((w @ z) ** -.5)
    out["light 52 to 126 days after the maximum / curve"] = {"nights": int(late.sum()), "plain average": round(float(np.exp(r[late].mean())), 3), "with flicker allowed": [round(float(np.exp(a)), 3), round(s, 3)], "sigma": round(abs(a) / s, 1)}
    (T / "light_curve.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
