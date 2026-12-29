"""Do the dips of every TESS sector come on time, and is the depth constant? Reads the light_curve_sNNN.csv files, results.json and flux_scale.json, writes timing.json. Takes a few seconds."""
import json, glob, numpy as np, pandas as pd
L = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("light_curve_s*.csv"))], ignore_index=True); R = json.load(open("results.json"))["fit"]; P, T, w1, w2 = R["period_days"], R["mid_dip_bjd_tdb"], R["flat_hours"] / 2, R["whole_hours"] / 2; A = {x["sector"]: x["scale"] for x in json.load(open("flux_scale.json"))["sectors"]}
y, S, c = L.flux.values - 1, L.sector.values, L.minutes.values / 60; W = 1 / L.error.values**2; SUB = np.linspace(-.5, .5, 7)[:, None]; h0 = ((L.bjd_tdb.values - T + P / 2) % P - P / 2) * 24
def depth(q, shift):                    # depth and error in the exposures q, for dips that come 'shift' hours late
    h = (h0 - shift + P * 12) % (P * 24) - P * 12; m = np.clip((w2 - np.abs(h + SUB * c)) / (w2 - w1), 0, 1).mean(0) * q; a = (W * m * m).sum(); return (-(W * m * y).sum() / a, a**-.5) if a > 0 else (np.nan, np.nan)
def mean(v, e, q): w = 1 / e[q]**2; return (w * v[q]).sum() / w.sum(), w.sum()**-.5
X = np.arange(-.8, .81, .02); rows = []; raw = []
for k in np.unique(S):
    q = S == k; d = np.array([depth(q, x) for x in X]); g = np.where(d[:, 0] > 0, (d[:, 0] / d[:, 1])**2, 0); i = g.argmax(); ok = X[g > g[i] - 1]; v, e = depth(q, 0); raw.append((v / A[k], e / A[k], d[i, 0] / A[k])); rows.append(dict(sector=int(k), hours_late=round(float(X[i]), 2), error=round(max(.03, float(ok.max() - ok.min()) / 2), 2), depth=round(v / A[k], 3), depth_error=round(e / A[k], 3), depth_if_time_is_free=round(d[i, 0] / A[k], 3)))
r = pd.DataFrame(rows); m, em = mean(r.hours_late.values, r.error.values, np.ones(9, bool)); v, e, f = np.array(raw).T; late = r.sector.values >= 75; rng = np.random.default_rng(0)
def split(v, e): return max(abs(np.subtract(*[mean(v, e, q)[0] for q in (i < k, i >= k)])) / np.hypot(*[mean(v, e, q)[1] for q in (i < k, i >= k)]) for i in [np.arange(9)] for k in range(1, 9))        # strongest difference before / after any moment
def two(v): a, b = mean(v, e, ~late), mean(v, e, late); return dict(before_2024=[round(x, 3) for x in a], in_2024=[round(x, 3) for x in b], sigma=round((b[0] - a[0]) / np.hypot(a[1], b[1]), 1))
s = split(v, e); out = dict(sectors=rows, mean_hours_late=[round(m, 3), round(em, 3)], timing_chi2=round((((r.hours_late - m) / r.error)**2).sum(), 1), degrees_of_freedom=8, depth_on_time=two(v), depth_with_free_time=two(f), strongest_split_sigma=round(s, 1),
    chance_of_such_a_split_with_a_constant_dip={f"{int(x * 100)}% scatter of the brightness scale": round(float(np.mean([split(.51 * (1 + x * rng.standard_normal(9)) + e * rng.standard_normal(9), e) >= s for _ in range(4000)])), 3) for x in (0, .05, .1)})
json.dump(out, open("timing.json", "w"), indent=1); print(r.to_string(index=False)); print({k: x for k, x in out.items() if k != "sectors"})
