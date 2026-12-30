"""Numbers for 2MASS J08350126+1229083 (TIC 21184647) from the light_curve_sNNN.csv files (TESS).
Writes results.json and folded_light_curve.csv. Runs in under a minute.
usage: python3 analyze.py [official]      with "official" it reads the TESS-SPOC light curves (official_sNNN.csv) and writes results_official.json and folded_official.csv"""
import sys, json, glob, numpy as np, pandas as pd
from scipy.optimize import minimize
OFF = "official" in sys.argv; L = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("official_s*.csv" if OFF else "light_curve_s*.csv"))], ignore_index=True); t, Y, s, S = L.bjd_tdb.values, L.flux.values - 1, L.error.values, L.sector.values; c = L.minutes.values / 60; W = 1 / s**2; SUB = np.linspace(-.5, .5, 7)[:, None]; R = {}
P0, T0 = .1937561, 2459466.2027       # from search.py
RS, MS = .1293, .1043                 # radius and mass of the dwarf in suns (see size.py)
def hours(x, P, T): return ((x - T + P / 2) % P - P / 2) * 24
def shape(h, c, w1, w2): return np.clip((w2 - np.abs(h + SUB * c)) / max(w2 - w1, .02), 0, 1).mean(0)      # 1 in the deepest part, 0 outside the dip, averaged over each exposure
def level(q): return (W[q] * Y[q]).sum() / W[q].sum()
def depth(q, P, T, w1, w2, shift=0):
    h = hours(t - shift / 24, P, T); m = shape(h, c, w1, w2) * q; o = q & (np.abs(h) > .5); y = Y - level(o); a = (W * m * m).sum(); return (-(W * m * y).sum() / a, a**-.5) if a > 0 else (np.nan, np.nan)
def gain(p, tt, cc, w, wy, SW, SY):          # chi2 gained by the best depth for this shape (negative); only readings near the dip are needed, the others enter through their sums
    P, T, w1, w2 = p
    if not (0 <= w1 < w2 < 1): return 1e9
    m = shape(hours(tt, P, T), cc, w1, w2); wm = (w * m).sum(); a = (w * m * m).sum() - wm**2 / SW; b = min((m * wy).sum() - wm * SY / SW, 0); return -b * b / a if a > 0 else 0
def fit(q, y, starts=((.05, .2), (.1, .16), (.02, .28)), n=600):
    k = q & (np.abs(hours(t, P0, T0)) < 1.2); g = (t[k], c[k], W[k], W[k] * y[k], W[q].sum(), (W[q] * y[q]).sum()); f = []
    for w in starts: p = np.array([P0, T0, *w]); f.append(minimize(gain, p, args=g, method="Nelder-Mead", options=dict(initial_simplex=np.array([p] + [p + v for v in np.diag([5e-7, .002, .03, .05])]), maxiter=n, xatol=1e-8, fatol=1e-3)))
    return min(f, key=lambda f: f.fun)
rng = np.random.default_rng(1); every = np.ones(len(t), bool); early = S < 60
b = fit(every, Y); P, T, w1, w2 = b.x; D, e = depth(every, P, T, w1, w2); model = -D * shape(hours(t, P, T), c, w1, w2); res = Y - model; B = []
for _ in range(80):
    y = model.copy()
    for k in np.unique(S): i = np.where(S == k)[0]; y[i] += np.roll(res[i], rng.integers(60, len(i) - 60))
    B.append(fit(every, y, starts=((w1, w2),), n=260).x)
B = np.array(B); E = 1.4826 * np.median(np.abs(B - np.median(B, 0)), 0)
R["fit"] = dict(period_days=round(P, 7), period_error=round(E[0], 7), period_hours=round(P * 24, 5), mid_dip_bjd_tdb=round(T, 4), mid_dip_error=round(E[1], 4), deepest_part_hours=round(2 * w1, 2), whole_hours=round(2 * w2, 2), whole_error=round(2 * E[3], 2), strength_sigma=round(np.sqrt(-b.fun), 1))
by = {int(k): depth(S == k, P, T, w1, w2) for k in np.unique(S)}; d, ed = np.array(list(by.values())).T
R["depth"] = dict(mean=round(D, 4), error=round(e, 4), by_sector={k: [round(v[0], 4), round(v[1], 4)] for k, v in by.items()}, chi2_one_depth=round((((d - D) / ed)**2).sum(), 1), degrees_of_freedom=len(d) - 1)
# the same with the shape fixed to that of a small planet crossing the middle of the dwarf (orbit 5.13 dwarf radii, planet 0.09 of the dwarf's width): this can be compared between light curves
v1, v2 = .132, .158; k = np.abs(hours(t, P0, T0)) < 1.2; g = (t[k], c[k], W[k], W[k] * Y[k], W.sum(), (W * Y).sum()); o = min((minimize(lambda p: gain((p[0], p[1], v1, v2), *g), p0, method="Nelder-Mead", options=dict(initial_simplex=np.array([p0, [p0[0] + 5e-7, p0[1]], [p0[0], p0[1] + .002]]), xatol=1e-8, fatol=1e-3)) for p0 in ([P, T], [P0, T0])), key=lambda f: f.fun); Pp, Tp = o.x
pn = np.round((t - Tp) / Pp).astype(int); a = depth(every, Pp, Tp, v1, v2); R["planet_shaped_dip"] = dict(whole_hours=2 * v2, deepest_part_hours=2 * v1, depth=round(a[0], 4), error=round(a[1], 4), strength_sigma=round(np.sqrt(-o.fun), 1), chi2_worse_than_free_shape=round(o.fun - b.fun, 1), period_days=round(Pp, 7), mid_dip_bjd_tdb=round(Tp, 4), by_sector={int(k): [round(v, 4) for v in depth(S == k, Pp, Tp, v1, v2)] for k in np.unique(S)}, even_dips=[round(v, 4) for v in depth(pn % 2 == 0, Pp, Tp, v1, v2)], odd_dips=[round(v, 4) for v in depth(pn % 2 == 1, Pp, Tp, v1, v2)])
n = np.round((t - T) / P).astype(int); R["even_dips"], R["odd_dips"] = [[round(v, 4) for v in depth(n % 2 == k, P, T, w1, w2)] for k in (0, 1)]; R["even_minus_odd_sigma"] = round(abs(R["even_dips"][0] - R["odd_dips"][0]) / np.hypot(R["even_dips"][1], R["odd_dips"][1]), 1); R["half_an_orbit_later"] = [round(v, 4) for v in depth(every, P, T, w1, w2, P * 12)]
x = np.array([np.arange(-900, 901) * 2e-5 + P]).ravel(); sh = np.arange(.45, P * 24 - .45, .05); o = np.array([depth(every, P, T, w1, w2, v) for v in sh]); z = o[:, 0] / o[:, 1]; R["same_test_at_other_times"] = dict(tried=len(sh), strongest_sigma=round(z.max(), 1), scatter_sigma=round(z.std(), 2))
oth = np.array([depth(every, p, T + rng.uniform(0, p), w1, w2) for p in P * np.exp(rng.uniform(-.4, .4, 400))]); z = oth[:, 0] / oth[:, 1]; R["same_test_at_400_other_periods"] = dict(strongest_sigma=round(z.max(), 1), scatter_sigma=round(z.std(), 2))
f = fit(early, Y); A = depth(~early, *f.x); R["2019_to_2021_predicts_2023"] = dict(period_days=round(f.x[0], 7), strength_sigma=round(np.sqrt(-f.fun), 1), later_depth=round(A[0], 4), later_error=round(A[1], 4), later_sigma=round(A[0] / A[1], 1))
# light at the period and at half of it, outside the dip: a heavy companion would stretch the dwarf into an egg (cosine at half the period) 
h = hours(t, P, T); q = np.abs(h) > .3; ph = 2 * np.pi * h[q] / (24 * P); M = np.stack([np.ones(q.sum()), np.cos(ph), np.sin(ph), np.cos(2 * ph), np.sin(2 * ph)], 1); C = np.linalg.inv((M * W[q][:, None]).T @ M); k = C @ ((M * W[q][:, None]).T @ Y[q]); sk = np.sqrt(np.diag(C))
aR = (MS * (P / 365.25)**2)**(1 / 3) * 215.03 / RS; per_mass = 1.2 * aR**-3 / MS      # size of the half-period wave for a companion of one solar mass, edge-on, with typical limb and gravity darkening (Morris & Naftilan 1993, factor about 1.2)
top = max(-k[3], 0) + 3 * sk[3]; R["waves_outside_the_dip"] = dict(cos_1=[round(k[1], 5), round(sk[1], 5)], sin_1=[round(k[2], 5), round(sk[2], 5)], cos_2=[round(k[3], 5), round(sk[3], 5)], sin_2=[round(k[4], 5), round(sk[4], 5)], orbit_in_dwarf_radii=round(aR, 2), companion_mass_limit_3_sigma_jupiter=round(top / per_mass * 1047.6, 0))
F = []; h = hours(t, P, T)
for a in np.arange(-2.3, 2.3, .1): q = (h >= a) & (h < a + .1); m = a + .05; F.append(dict(hours=round(m, 3), flux=round(1 + (W * Y)[q].sum() / W[q].sum(), 5), error=round(W[q].sum()**-.5, 5), model=round(1 - D * float(shape(np.array([m]), 1 / 6, w1, w2)[0]), 5)))
pd.DataFrame(F).to_csv("folded_official.csv" if OFF else "folded_light_curve.csv", index=False); json.dump(R, open("results_official.json" if OFF else "results.json", "w"), indent=1, default=float); print(json.dumps(R, indent=1, default=float))
