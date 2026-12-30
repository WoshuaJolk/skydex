"""Numbers for TIC 308208919 (SSSPM J0030-3427) from the light_curve_sNNN.csv files (TESS) gaia_passages.csv (Gaia DR4 epoch photometry) and wise_exposures.csv (WISE, made by get_wise.py).
Writes results.json, dips.csv and folded_light_curve.csv. Runs in under a minute."""
import json, glob, numpy as np, pandas as pd
from scipy.optimize import minimize
L = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("light_curve_s*.csv"))], ignore_index=True); t, Y, s, S = L.bjd_tdb.values, L.flux.values - 1, L.error.values, L.sector.values; c = L.minutes.values / 60; W = 1 / s**2; SUB = np.linspace(-.5, .5, 7)[:, None]; R = {}
P0, T0 = 4.277478, 2460054.0916       # from the search of all six sectors
def hours(x, P, T): return ((x - T + P / 2) % P - P / 2) * 24
def shape(h, c, w1, w2): return np.clip((w2 - np.abs(h + SUB * c)) / max(w2 - w1, .02), 0, 1).mean(0)      # 1 in the deepest part, 0 outside the dip, averaged over each exposure
def depth(q, P, T, w1, w2, shift=0): h = hours(t - shift / 24, P, T); m = shape(h, c, w1, w2) * q; a = (W * m * m).sum(); return (-(W * m * Y).sum() / a, a**-.5) if a > 0 else (np.nan, np.nan)
def gain(p, q, y):
    P, T, w1, w2 = p
    if not (0 <= w1 < w2 < 1): return 1e9
    m = shape(hours(t[q], P, T), c[q], w1, w2); a = (W[q] * m * m).sum(); b = min((W[q] * m * y[q]).sum(), 0); return -b * b / a
def fit(q, y, starts=((.05, .35), (.15, .3), (.02, .45)), n=600):
    f = []
    for w in starts: p = np.array([P0, T0, *w]); f.append(minimize(gain, p, args=(q, y), method="Nelder-Mead", options=dict(initial_simplex=np.array([p] + [p + v for v in np.diag([1.5e-5, .004, .06, .1])]), maxiter=n, xatol=1e-7, fatol=1e-3)))
    return min(f, key=lambda f: f.fun)
near = np.abs(hours(t, P0, T0)) < 4; rng = np.random.default_rng(1); every = np.ones(len(t), bool); early = S < 90
b = fit(near, Y); P, T, w1, w2 = b.x; D, e = depth(every, P, T, w1, w2); model = -D * shape(hours(t, P, T), c, w1, w2); res = Y - model; B = []
for _ in range(80):
    y = model.copy()
    for k in np.unique(S): i = np.where(S == k)[0]; y[i] += np.roll(res[i], rng.integers(60, len(i) - 60))
    B.append(fit(near, y, starts=((w1, w2),), n=260).x)
B = np.array(B); E = 1.4826 * np.median(np.abs(B - np.median(B, 0)), 0)
R["fit"] = dict(period_days=round(P, 6), period_error=round(E[0], 6), mid_dip_bjd_tdb=round(T, 4), mid_dip_error=round(E[1], 4), deepest_part_hours=round(2 * w1, 2), whole_hours=round(2 * w2, 2), whole_error=round(2 * E[3], 2), strength_sigma=round(np.sqrt(-b.fun), 1))
by = {int(k): depth(S == k, P, T, w1, w2) for k in np.unique(S)}; d, ed = np.array(list(by.values())).T
R["depth"] = dict(mean=round(D, 4), error=round(e, 4), by_sector={k: [round(v[0], 4), round(v[1], 4)] for k, v in by.items()}, chi2_one_depth=round((((d - D) / ed)**2).sum(), 1), degrees_of_freedom=len(d) - 1)
n = np.round((t - T) / P).astype(int); R["even_dips"], R["odd_dips"] = [[round(v, 4) for v in depth(n % 2 == k, P, T, w1, w2)] for k in (0, 1)]; R["half_an_orbit_later"] = [round(v, 4) for v in depth(every, P, T, w1, w2, P * 12)]
sh = np.arange(1.2, P * 24 - 1.2, .1); o = np.array([depth(every, P, T, w1, w2, x) for x in sh]); z = o[:, 0] / o[:, 1]; R["same_test_at_other_times"] = dict(tried=len(sh), strongest_sigma=round(z.max(), 1), scatter_sigma=round(z.std(), 2), strength_against_that_scatter=round(D / o[:, 0].std(), 1))
f = fit(near & early, Y); A = depth(~early, *f.x); R["2018_to_2023_predicts_2025_to_2026"] = dict(period_days=round(f.x[0], 6), strength_sigma=round(np.sqrt(-f.fun), 1), later_depth=round(A[0], 4), later_error=round(A[1], 4), later_sigma=round(A[0] / A[1], 1))
rows = []
for k in np.unique(n):
    q = n == k; h = np.abs(hours(t[q], P, T))
    if (h < w2).sum() >= max(1, .5 * 2 * w2 / c[q][0]): v = depth(q, P, T, w1, w2); rows.append(dict(cycle=int(k), bjd_tdb=round(T + k * P, 4), sector=int(S[q][h.argmin()]), loss=round(v[0], 4), error=round(v[1], 4), points=int((h < w2).sum())))
rows = pd.DataFrame(rows); rows.to_csv("dips.csv", index=False); R["single_dips"] = dict(covered=len(rows), above_zero=int((rows.loss > 0).sum()), chi2_one_depth=round((((rows.loss - D) / rows.error)**2).sum(), 1))
# Gaia at the times that TESS predicts
g = pd.read_csv("gaia_passages.csv"); h = hours(g.bjd_tdb.values, P, T); y = g.g_flux.values - 1; sc = 1.4826 * np.median(np.abs(y - np.median(y))); i = np.where(np.abs(h) < .6)[0]
u = lambda x: float(np.std(B[:, 1] + np.round((x - T) / P) * B[:, 0]) * 24)
ph = np.arange(0, P, .001); hit = np.array([((np.abs(hours(g.bjd_tdb.values - a, P, T)) < .2) & (y <= y[i].min())).any() for a in ph]); R["gaia"] = dict(passages=len(g), usual_scatter=round(sc, 4), within_0p6_hours_of_a_dip=[dict(bjd_tdb=float(g.bjd_tdb[k]), hours_from_mid_dip=round(float(h[k]), 2), timing_error_hours=round(u(g.bjd_tdb[k]), 2), g_flux=float(g.g_flux[k]), g_error=float(g.g_error[k]), rp_flux=float(g.rp_flux[k]), rp_error=float(g.rp_error[k])) for k in i], rank_of_that_passage_among_all=int((y <= y[i].min()).sum()), chance_of_such_a_match_at_a_random_phase=round(float(hit.mean()), 4))
# WISE at the times that TESS predicts: all exposures within 0.25 h of a mid-dip (0.8 of the half length), and the same with the dip's shape from TESS; then the same at 4000 random phases
k = pd.read_csv("wise_exposures.csv"); tw, yw, ww = k.bjd_tdb.values, k.flux.values - 1, 1 / k.error.values**2
def wise(T, form):
    h = hours(tw, P, T); m = np.where(np.abs(h) < .25, 1., 0) if form == "window" else shape(h, 0, w1, w2); o = np.abs(h) > .6; b = (ww * yw)[o].sum() / ww[o].sum(); a = (ww * m * m).sum(); return ((ww * m * (b - yw)).sum() / a, a**-.5, int((m > 0).sum())) if a > 0 else (0., 9., 0)
W2 = {}; ph = np.random.default_rng(2).uniform(.6 / 24, P - .6 / 24, 4000)
for form in ("window", "shape"): v = wise(T, form); z = np.array([(lambda r: r[0] / r[1])(wise(T + a, form)) for a in ph]); W2[form] = dict(exposures_in_dips=v[2], loss=round(v[0], 4), error=round(v[1], 4), share_of_random_phases_as_strong=round(float(np.mean(z >= v[0] / v[1])), 4))
h = hours(tw, P, T); i = np.where(np.abs(h) < .31)[0]; R["wise"] = dict(exposures=len(k), one_exposure_error=round(float(k.error.median()), 4), **W2, in_dips=[dict(bjd_tdb=float(tw[j]), hours_from_mid_dip=round(float(h[j]), 2), timing_error_hours=round(u(tw[j]), 2), flux=float(k.flux[j]), error=float(k.error[j]), w1_flux=float(k.w1_flux[j]), w1_error=float(k.w1_error[j]), w2_flux=float(k.w2_flux[j]), w2_error=float(k.w2_error[j])) for j in i])
x = hours(t, P, T); F = []
for a in np.arange(-5, 5, .25): q = (x >= a) & (x < a + .25); m = a + .125; F.append(dict(hours=round(m, 3), flux=round(1 + (W * Y)[q].sum() / W[q].sum(), 4), error=round(W[q].sum()**-.5, 4), model=round(1 - D * float(shape(np.array([m]), 1 / 6, w1, w2)[0]), 4)))
pd.DataFrame(F).to_csv("folded_light_curve.csv", index=False); json.dump(R, open("results.json", "w"), indent=1, default=float); print(json.dumps(R, indent=1, default=float))
