"""Test the eclipse times against the Gaia orbits. Offline, needs only the CSV files next to it.
Writes clock_fits.csv, blind_tests.csv, wrong_orbits.csv, clock_chart.csv, gaia_eclipse.csv, eclipse_chart.csv.
python3 analyze.py   (to rebuild eclipse_times.csv from the raw data: python3 measure.py)"""
import os
import numpy as np, pandas as pd
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: pd.read_csv(os.path.join(HERE, n))
ORB, ECL = rd("orbits.csv").set_index("tic"), rd("eclipse_times.csv")
P0 = {301868495: .754085, 14850215: 1.202942, 63049376: 1.693550, 358318526: 8.36009}   # time between dips (one full period for 358318526)
AU_DAY = 499.005 / 86400
FLOOR = 3e-4                                      # 0.4 min added to every timing error
rng = np.random.default_rng(1)


def delay(T, o, shift=0.):
    """Light delay in days for a 1 AU orbit with the shape and phase Gaia measured (T in BJD - 2457000)."""
    e, w = o.eccentricity, np.radians(o.arg_periastron)
    M = 2 * np.pi * (T + 2457000 - 2457936.875 - o.t_periastron - shift) / o.period      # Gaia DR4 epoch J2017.5
    E = M.copy()
    for _ in range(80):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    return (1 - e * np.cos(E)) * np.sin(nu + w) * np.sin(np.radians(o.inclination)) * AU_DAY


def lsq(X, y, W):
    S = np.sqrt(W)
    c = np.linalg.lstsq(X * S[:, None], y * S, rcond=None)[0]
    return c, float(np.sum(W * (y - X @ c) ** 2))


def fit(T, W, o, P, shift=0.):
    """Best (chi2, coefficients, eclipse numbers): start time, period, orbit size in AU (sign free)."""
    L, best = delay(T, o, shift), None
    for A in (0, -1.5, 1.5):
        for dp in np.linspace(-6e-5, 6e-5, 25):
            y = T - A * L
            n = np.round((y - y[0]) / (P + dp))
            c, q = lsq(np.column_stack([np.ones(len(T)), n, L]), T, W)
            if best is None or q < best[0]:
                best = q, c, n
    return best


def gaia_pair(o, m):
    """Mass of the unseen body, and its orbit size, if the visible star has mass m and gives all the light."""
    a, P = o.semi_major_axis / o.parallax, o.period / 365.25
    s = lambda x: ((m + x) * P * P) ** (1 / 3)
    x = brentq(lambda x: s(x) * x / (m + x) - a, .01, 300)
    return x, s(x) * m / (m + x)


fits, blind, wrong = [], [], []
for tic, P in P0.items():
    o, d = ORB.loc[tic], ECL[ECL.tic == tic].sort_values("time")
    T, W = d.time.values, 1 / (d.error.values ** 2 + FLOOR ** 2)
    q, c, n = fit(T, W, o, P)
    L = delay(T, o)
    X = np.column_stack([np.ones(len(T)), n, L])
    q0 = lsq(X[:, :2], T, W)[1]
    err = np.sqrt(np.linalg.inv(X.T @ (X * W[:, None]))[2, 2] * max(1, q / (len(T) - 3)))
    row = dict(tic=tic, points=len(T), days_between_dips=round(c[1], 6), chi2_steady=round(q0, 1), chi2_gaia_orbit=round(q, 1),
               pair_orbit_au=round(abs(c[2]), 2), pair_orbit_err=round(err, 2), sign=int(np.sign(c[2])))
    lo, hi = gaia_pair(o, 1.), gaia_pair(o, 2.)
    row.update(gaia_pair_mass_if_star_1=round(lo[0], 2), gaia_pair_mass_if_star_2=round(hi[0], 2), gaia_pair_orbit_if_star_1=round(lo[1], 2), gaia_pair_orbit_if_star_2=round(hi[1], 2))
    A = np.abs(rng.normal(c[2], err, 50000))
    a = rng.normal(o.semi_major_axis, o.semi_major_axis_error, 50000) / rng.normal(o.parallax, o.parallax_error, 50000)
    M = (A + a) ** 3 / (o.period / 365.25) ** 2
    for k, v in (("pair", M * a / (A + a)), ("star", M * A / (A + a))):
        row[f"clock_{k}_mass"], row[f"clock_{k}_lo"], row[f"clock_{k}_hi"] = np.round(np.percentile(v, [50, 16, 84]), 2)
    fits.append(row)
    # control: the same orbit started at 35 wrong moments
    for k in range(1, 36):
        z = fit(T, W, o, P, o.period * k / 36)
        wrong.append((tic, 10 * k, round(z[0], 1), round(z[1][2], 2)))
    # blind test: hide one visit (gap > 300 days), predict it from the others
    g = np.r_[0, np.cumsum(np.diff(T) > 300)]
    for v in range(g[-1] + 1):
        out, h = [], g == v
        for cols in (2, 3):
            cc, _ = lsq(X[~h, :cols], T[~h], W[~h])
            out.append(1440 * np.average((T - X[:, :cols] @ cc)[h], weights=W[h]))
        blind.append((tic, round(T[h].mean()), int(h.sum()), round(out[0], 1), round(out[1], 1)))
    if tic == 301868495:
        obs = 1440 * (T - c[0] - c[1] * n)
        e = 1440 / np.sqrt(W)
        x = np.linspace(1400, 3800, 81)
        ch = pd.concat([pd.DataFrame(dict(day=T, measured=obs, error=e)), pd.DataFrame(dict(day=x, orbit=1440 * c[2] * delay(x, o)))]).sort_values("day").round(2)
        ch.to_csv(os.path.join(HERE, "clock_chart.csv"), index=False)
fits = pd.DataFrame(fits); fits.to_csv(os.path.join(HERE, "clock_fits.csv"), index=False)
blind = pd.DataFrame(blind, columns="tic day points miss_steady_min miss_gaia_orbit_min".split()); blind.to_csv(os.path.join(HERE, "blind_tests.csv"), index=False)
wrong = pd.DataFrame(wrong, columns="tic shift_deg chi2 orbit_au".split()); wrong.to_csv(os.path.join(HERE, "wrong_orbits.csv"), index=False)
print(fits.T.to_string(), "\n\n", blind.to_string())
for tic, w in wrong.groupby("tic"):
    ok = w[(w.orbit_au * np.sign(fits.set_index("tic").sign[tic]) > 0)]
    f = fits.set_index("tic").chi2_gaia_orbit[tic]
    print(tic, "wrong orbits fitting within +4 of the true one:", int((w.chi2 < f + 4).sum()), "of 35, at shifts", w.shift_deg[w.chi2 < f + 4].tolist())

# Gaia's own photometry of TIC 358318526 at the eclipse times found by TESS
g, b = rd("gaia_tic358318526.csv"), fits.set_index("tic").days_between_dips[358318526]
d = ECL[ECL.tic == 358318526]
c, _ = lsq(np.column_stack([np.ones(len(d)), np.round((d.time - 1718.573) / b)]), d.time.values, 1 / (d.error.values ** 2 + FLOOR ** 2))
t = g.g_obs_time - 1802.5                       # to BJD - 2457000
g["day"], g["hours_from_eclipse"] = t, (((t - c[0]) / c[1] + .5) % 1 - .5) * c[1] * 24
out = g.hours_from_eclipse.abs() > 12
for k in ("g", "bp", "rp"):
    g[k + "_pct"] = 100 * g[k + "_flux"] / g[k + "_flux"][out].median()
g = g[["day", "hours_from_eclipse", "g_pct", "bp_pct", "rp_pct"]].round(2).sort_values("hours_from_eclipse")
g.to_csv(os.path.join(HERE, "gaia_eclipse.csv"), index=False)
f = rd('tess_folded.csv')
n = g[g.hours_from_eclipse.abs() < 23.5]
pd.concat([f.rename(columns=dict(tess_pct='tess'))[['hours', 'tess']], n.rename(columns=dict(hours_from_eclipse='hours', bp_pct='gaia_blue', rp_pct='gaia_red'))[['hours', 'gaia_blue', 'gaia_red']]]).sort_values('hours').round(2).to_csv(os.path.join(HERE, 'eclipse_chart.csv'), index=False)
print(g[g.hours_from_eclipse.abs() < 7].to_string(), "\nlowest blue value more than 7 h from an eclipse:", g.bp_pct[g.hours_from_eclipse.abs() > 7].min())
