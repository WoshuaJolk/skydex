"""Numbers for 2MASS J20352057+4940276 from the light_curve_sNNN.csv files (TESS), gaia_passages.csv (Gaia DR4) and neowise.csv.
Writes results.json, dips.csv and folded_light_curve.csv. Runs in about half a minute."""
import json, glob, numpy as np, pandas as pd
from scipy.optimize import minimize
L = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("light_curve_s*.csv"))], ignore_index=True); t, Y, s, S = L.bjd_tdb.values, L.flux.values - 1, L.error.values, L.sector.values; c = L.minutes.values / 60; W = 1 / s**2; SUB = np.linspace(-.5, .5, 7)[:, None]; R = {}
P0, T0 = 6.75976, 2460353.8886        # written down on 29 December 2026 from sectors 56, 75, 76, 82 and 83 alone, before sectors 15, 16, 41 and 55 were opened
def hours(x, P, T): return ((x - T + P / 2) % P - P / 2) * 24
def shape(h, c, w1, w2): return np.clip((w2 - np.abs(h + SUB * c)) / max(w2 - w1, .02), 0, 1).mean(0)      # 1 in the flat part, 0 outside the dip, averaged over each exposure
def gain(p, q, y):                    # chi2 gained by the dips, with one free depth per sector
    P, T, w1, w2 = p
    if not (0 <= w1 < w2 < 2): return 1e9
    m = shape(hours(t[q], P, T), c[q], w1, w2); a = np.bincount(S[q], W[q] * m * m, 100); b = np.minimum(np.bincount(S[q], W[q] * m * y[q], 100), 0); ok = a > 0; return -(b[ok]**2 / a[ok]).sum()
def fit(q, y, starts=((.2, .5), (.05, .6), (.35, .5)), n=700):
    f = []
    for w in starts:
        p = np.array([P0, T0, *w]); f.append(minimize(gain, p, args=(q, y), method="Nelder-Mead", options=dict(initial_simplex=np.array([p] + [p + v for v in np.diag([6e-5, .006, .08, .12])]), maxiter=n, xatol=1e-7, fatol=1e-3)))
    return min(f, key=lambda f: f.fun)
def depth(q, P, T, w1, w2, shift=0): h = hours(t - shift / 24, P, T); m = shape(h, c, w1, w2) * q; a = (W * m * m).sum(); return (-(W * m * Y).sum() / a, a**-.5) if a > 0 else (np.nan, np.nan)
near = np.abs(hours(t, P0, T0)) < 4; late = S >= 56; rng = np.random.default_rng(1)
# 1. blind test: shape from the five sectors, times as written down, measured in the four others
w1, w2 = fit(near & late, Y).x[2:]; A, e = depth(~late, P0, T0, w1, w2); other = np.array([depth(~late, P0, T0, w1, w2, x)[0] for x in np.arange(1.5, P0 * 24 - 1.5, .5)]); sc = 1.4826 * np.median(np.abs(other - np.median(other)))
R["blind_test"] = dict(sectors=[15, 16, 41, 55], loss=round(A, 3), error=round(e, 3), sigma=round(A / e, 1), scatter_at_other_times=round(sc, 3), sigma_from_scatter=round(A / sc, 1), other_times_as_deep=int((other >= A).sum()), other_times=len(other))
# 2. all nine sectors
b = fit(near, Y); P, T, w1, w2 = b.x; D = {int(k): depth(S == k, P, T, w1, w2) for k in np.unique(S)}; model = -np.array([D[int(k)][0] for k in S]) * shape(hours(t, P, T), c, w1, w2); res = Y - model; B = []
for _ in range(60):
    y = model.copy()
    for k in np.unique(S): i = np.where(S == k)[0]; y[i] += np.roll(res[i], rng.integers(60, len(i) - 60))
    B.append(fit(near, y, starts=((w1, w2),), n=260).x)
B = np.array(B); E = 1.4826 * np.median(np.abs(B - np.median(B, 0)), 0); d, ed = np.array(list(D.values())).T; w = 1 / ed**2; mean = (d * w).sum() / w.sum()
R["fit"] = dict(period_days=round(P, 6), period_error=round(E[0], 6), mid_dip_bjd_tdb=round(T, 4), mid_dip_error=round(E[1], 4), flat_hours=round(2 * w1, 2), flat_error=round(2 * E[2], 2), whole_hours=round(2 * w2, 2), whole_error=round(2 * E[3], 2), strength_sigma=round(np.sqrt(-b.fun), 1))
R["depth"] = dict(mean=round(mean, 3), error=round(w.sum()**-.5, 3), by_sector={k: [round(v[0], 3), round(v[1], 3)] for k, v in D.items()}, chi2_one_depth=round((w * (d - mean)**2).sum(), 1), degrees_of_freedom=len(d) - 1, scatter_beyond_errors=round(np.sqrt(max(0, np.var(d, ddof=1) - np.mean(ed**2))), 3))
n = np.round((t - T) / P).astype(int); R["even_dips"], R["odd_dips"] = [[round(v, 3) for v in depth(n % 2 == k, P, T, w1, w2)] for k in (0, 1)]; R["half_an_orbit_later"] = [round(v, 3) for v in depth(np.ones(len(t), bool), P, T, w1, w2, P * 12)]
sh = np.arange(1.5, P * 24 - 1.5, .2); o = np.array([depth(np.ones(len(t), bool), P, T, w1, w2, x) for x in sh]); z = o[:, 0] / o[:, 1]; j = z.argmax(); R["second_eclipse_anywhere"] = dict(largest_loss=round(o[j, 0], 3), error=round(o[j, 1], 3), sigma=round(z[j], 1), phase=round(sh[j] / (P * 24), 3), largest_brightening_sigma=round(-z.min(), 1), scatter=round(o[:, 0].std(), 3))
rows = []
for k in np.unique(n):
    q = n == k; h = np.abs(hours(t[q], P, T))
    if (h < w2).sum() >= max(1, .5 * 2 * w2 / c[q][0]): v = depth(q, P, T, w1, w2); rows.append(dict(cycle=int(k), bjd_tdb=round(T + k * P, 4), sector=int(S[q][h.argmin()]), loss=round(v[0], 3), error=round(v[1], 3), points=int((h < w2).sum())))
rows = pd.DataFrame(rows); rows.to_csv("dips.csv", index=False); v = (rows.loss - (rows.loss / rows.error**2).sum() / (1 / rows.error**2).sum()) / rows.error; R["single_dips"] = dict(covered=len(rows), above_2_sigma=int((rows.loss > 2 * rows.error).sum()), weakest=[float(x) for x in rows.loc[(rows.loss / rows.error).idxmin(), ["bjd_tdb", "loss", "error"]]], chi2_one_depth=round((v**2).sum(), 1))
# 3. Gaia and NEOWISE at the TESS times
def look(f, col, near_h):
    d = pd.read_csv(f); k = np.round((d.bjd_tdb if "bjd_tdb" in d else d.bjd) - T) / P; x = (d.bjd_tdb if "bjd_tdb" in d else d.bjd).values; h = hours(x, P, T); q = np.abs(h) < near_h; out = []
    for i in np.where(q)[0]: k = np.round((x[i] - T) / P); u = 1.4826 * np.median(np.abs((B[:, 1] + k * B[:, 0]) - np.median(B[:, 1] + k * B[:, 0]))) * 24; out.append({"bjd": round(float(x[i]), 5), "hours_from_mid_dip": round(float(h[i]), 2), "uncertainty_hours": round(float(u), 2), **{a: float(d[a].iloc[i]) for a in col}})
    return len(d), out
for name, f, col in (("gaia", "gaia_passages.csv", ["g_flux", "g_error", "rp_flux", "rp_error"]), ("neowise", "neowise.csv", ["w1_flux", "w1_error", "w2_flux", "w2_error"])): m, out = look(f, col, 1.0); R[name] = dict(readings=m, within_one_hour_of_a_dip=out)
v = pd.read_csv("neowise.csv"); x = hours(v.bjd_tdb.values - P / 2, P, T); q = np.abs(x) < .6; R["neowise"]["half_an_orbit_after_a_dip"] = [dict(hours=round(float(a), 2), **{k: float(b[k]) for k in ("w1_flux", "w1_error", "w2_flux", "w2_error")}) for a, (_, b) in zip(x[q], v[q].iterrows())]; R["neowise"]["usual_scatter_w1"] = round(1.4826 * float((v.w1_flux - 1).abs().median()), 3)
g = pd.read_csv("gaia_passages.csv"); R["gaia"]["faintest_others"] = sorted(g.g_flux.dropna())[1:4]
h = hours(t, P, T); E_ = np.arange(-5, 5.01, 1 / 3); F = []
for a, z_ in zip(E_[:-1], E_[1:]): q = (h >= a) & (h < z_); x = (a + z_) / 2; F.append(dict(hours=round(x, 3), flux=round(1 + (W * Y)[q].sum() / W[q].sum(), 4), error=round(W[q].sum()**-.5, 4), model=round(1 - mean * float(shape(np.array([x]), 1 / 6, w1, w2)[0]), 4)))
pd.DataFrame(F).to_csv("folded_light_curve.csv", index=False); k0 = int(np.ceil((2461404.5 - T) / P)); R["next_dips_utc"] = [str((pd.Timestamp("2000-01-01 12:00") + pd.Timedelta(days=T + k * P - 2451545.0) - pd.Timedelta(seconds=69)).round("min")) for k in range(k0, k0 + 5)]; R["next_dip_error_minutes"] = round(float(np.std(B[:, 1] + k0 * B[:, 0])) * 1440, 1)
json.dump(R, open("results.json", "w"), indent=1, default=float); print(json.dumps(R, indent=1, default=float))
