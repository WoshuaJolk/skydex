"""KIC 5111964: the 10.10-day dip measured from the light curves light_curve_qNN.csv (IRIS light curves of Colman et al. 2022, image subtraction on Kepler pixels).
Own cleaning, independent of the scripts that found the signal. Writes results.json, folded_light_curve.csv and transits.csv. Takes about a minute and a half."""
import glob, json, numpy as np, pandas as pd
P, T0, P2, T2 = 10.10360, 2455657.704, 4.88685, 2455664.727                    # new signal; signal of the Kepler Bonus Survey (4.887 d)
def ph(t, P, T): return (t - T + P / 2) % P - P / 2                             # days from the nearest mid-dip
out = []
for f in sorted(glob.glob("light_curve_q*.csv")):                              # cleaning: straight line through the light within 0.6 d, both signals left out of that line
    d = pd.read_csv(f); t, y = d.bjd_tdb.values, d.flux.values / np.median(d.flux.values); free = (np.abs(ph(t, P, T0)) > .12) & (np.abs(ph(t, P2, T2)) > .10)
    s = np.r_[0, np.where(np.diff(t) > .4)[0] + 1, len(t)]; b = np.full(len(t), np.nan)
    for a, z in zip(s[:-1], s[1:]):
        x, v, k = t[a:z], y[a:z], free[a:z]
        for i in range(z - a):
            w = k & (np.abs(x - x[i]) < .6)
            if w.sum() >= 20:
                c = np.polyfit(x[w] - x[i], v[w], 1); r = v[w] - np.polyval(c, x[w] - x[i]); g = np.abs(r) < 4 * 1.48 * np.median(np.abs(r)); b[a + i] = np.polyfit(x[w][g] - x[i], v[w][g], 1)[1]
        b[a:a + 6] = np.nan; b[z - 3:z] = np.nan                                # first three and last one and a half hours of each stretch left out
    r = y / b - 1; sg = 1.48 * np.nanmedian(np.abs(r)); g = np.isfinite(r) & (r < 4 * sg) & (r > -8 * sg); out.append(pd.DataFrame(dict(q=d.quarter.values[g], t=t[g], r=r[g], e=sg)))
L = pd.concat(out); q, t, r, e = (L[c].values for c in "qtre"); W = 1 / e**2; ok = np.abs(ph(t, P2, T2)) > .09; h = ph(t, P, T0) * 24; N = np.round((t - T0) / P); half = 1.35
def dip(s): return [round(-1e6 * (W[s] * r[s]).sum() / W[s].sum()), round(1e6 * W[s].sum()**-.5)]        # mean loss of light and formal error, ppm
I = ok & (np.abs(h) < half); other = np.array([dip(ok & (np.abs(ph(t, P, T0 + x)) * 24 < half))[0] for x in np.linspace(.25, P - .25, 600)])
R = dict(points=len(t), quarters=sorted(int(x) for x in set(q)), mean_dip_ppm=dip(I), scatter_at_600_other_phases_ppm=round(other.std(), 1), deepest_at_other_phases_ppm=int(other.max()), strength_sigma=round(dip(I)[0] / other.std(), 1),
    odd=dip(I & (N % 2 == 1)), even=dip(I & (N % 2 == 0)), quarters_1_to_8=dip(I & (q <= 8)), quarters_9_to_17=dip(I & (q > 8)), half_an_orbit_later=dip(ok & (np.abs(ph(t, P, T0 + P / 2)) * 24 < half)), known_signal_ppm=dip(np.abs(ph(t, P2, T2)) * 24 < 1))
ev = pd.DataFrame([(int(n), round(T0 + n * P, 4), int(q[I & (N == n)][0]), *dip(I & (N == n))) for n in np.unique(N[I]) if (I & (N == n)).sum() >= 3], columns="cycle bjd_tdb quarter loss_ppm error_ppm".split()); ev.to_csv("transits.csv", index=False)
w = 1 / ev.error_ppm**2; k = (w * ev.loss_ppm).sort_values().index[:-5]; R["transits_measured"] = len(ev); R["without_the_five_strongest_ppm"] = round((w * ev.loss_ppm)[k].sum() / w[k].sum())
# blind search: 0.8 to 30 d, dips of 2, 3 and 4 h, known signal left out; the same on the light curve turned upside down
u = np.floor(t[ok] * 24).astype(int); i0 = u - u.min(); sw = np.bincount(i0, W[ok]); sr = np.bincount(i0, (W * r)[ok]); g = sw > 0; th = (np.arange(len(sw))[g] + .5) / 24; sw, sr = sw[g], sr[g]; best = {1: [], -1: []}; F = np.arange(1 / 30, 1 / .8, .02 / (th.max() - th.min()))
for f in F:
    n = max(int(np.ceil(24 / f)), 1); i = ((th * f) % 1 * n).astype(int); A = np.bincount(i, sr, n); B = np.bincount(i, sw, n); m = 0; M = 0
    for k in (2, 3, 4):
        a = np.convolve(np.r_[A, A[:k - 1]], np.ones(k), "valid"); b = np.convolve(np.r_[B, B[:k - 1]], np.ones(k), "valid"); z = a / np.sqrt(np.maximum(b, 1e-9)) * (b > 0); m = min(m, z.min()); M = max(M, z.max())
    best[1].append(-m); best[-1].append(M)
D, U = np.array(best[1]), np.array(best[-1]); far = np.ones(len(F), bool)
for a in range(1, 7):
    for b in range(1, 7): far &= np.abs(F * P * a / b - 1) > .003                # same signal at simple fractions of the period
R["blind_search"] = dict(periods_tested=len(F), best_period_days=round(1 / F[D.argmax()], 4), strength=round(D.max(), 1), next_unrelated_period_days=round(1 / F[far][D[far].argmax()], 4), next_strength=round(D[far].max(), 1), strongest_upside_down=round(U.max(), 1))
rows = [(round(c, 2), *dip(ok & (np.abs(h - c) < .25))) for c in np.arange(-6, 6.01, .5)]; pd.DataFrame([(a, -b, c) for a, b, c in rows], columns=["hours", "flux_change_ppm", "error_ppm"]).to_csv("folded_light_curve.csv", index=False)
json.dump(R, open("results.json", "w"), indent=1); print(json.dumps(R, indent=1))
