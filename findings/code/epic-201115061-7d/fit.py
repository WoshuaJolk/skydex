"""fit.py LIGHT | fit.py all : planet model for the dips of EPIC 201115061; needs only numpy.
LIGHT = published (average of K2SFF and EVEREST 2), own_A or own_B (own_light.py): fits one light curve, writes chain_LIGHT.npy and fit_LIGHT.json. With the word free behind it the star's density is left free.
all: puts the three chains together with equal weight, so that the errors also cover the differences between the light curves; writes fit.json, folded_light_curve.csv and graph.csv.
Star: TIC, with the distance of Gaia DR4: 0.796 +- 0.040 solar radii, 0.86 solar masses; its density is used with an uncertainty of 22%. Half-hour exposures are in the model.
KEPT: cleaning takes away a little of every dip. This is the share of an artificial dip that is left; the model is made shallower by it. BETA: whole dips scatter this much more than single exposures say."""
import sys, json
import numpy as np
WHICH = sys.argv[1]; ALL = {'published': (.950, 1.10), 'own_A': (.91, 1.35), 'own_B': (.94, 1.20)}; KEPT, beta = ALL.get(WHICH, (1., 1.)); U1, U2, M, RS, ES = .5344, .1591, .86, .796, .040; RHO = M / RS ** 3; FREE = 'free' in sys.argv; rng = np.random.default_rng(7)
v = np.genfromtxt('light_%s.csv' % (WHICH if WHICH in ALL else 'published'), delimiter=',', names=True); t, y = v['bjd_tdb'] - 2457626.8233, v['flux']; P0, W = 7.438, .36
x = (t + P0 / 2) % P0 - P0 / 2; n = np.round(t / P0).astype(int); near = abs(x) < W; out = near & (abs(x) > .075); s0 = 1.4826 * np.median(abs(np.diff(y[~near]))) / 2 ** .5; z = y.copy()
for k in np.unique(n[near]):                                  # straight line through the light beside each dip = 1; lone wild points do not count
    o = out & (n == k); w = n == k
    if o.sum() < 8: near &= ~w; continue
    q = np.polyfit(x[o], y[o], 1); d = y[o] - np.polyval(q, x[o]); g = abs(d) < 4 * s0; q = np.polyfit(x[o][g], y[o][g], 1); z[w] += 1 - np.polyval(q, x[w])
tt, yy = t[near], z[near]
def model(t, P, c, k, b, rho):
    ar = 4.2083 * (P * P * rho) ** (1 / 3); s = (np.arange(7) - 3) / 7 * .0204335; f = 2 * np.pi * (t[:, None] + s - c) / P; q = np.where(np.cos(f) > 0, np.hypot(ar * np.sin(f), b * np.cos(f)), 9.); mu = np.sqrt(np.clip(1 - np.minimum(q, .9999) ** 2, 0, 1)); I = (1 - U1 * (1 - mu) - U2 * (1 - mu) ** 2) / (1 - U1 / 3 - U2 / 6)
    a = np.where(q <= 1 - k, k * k, 0.); e = (q > 1 - k) & (q < 1 + k); d = q[e]; u = np.clip((d * d + k * k - 1) / (2 * d * k), -1, 1); w = np.clip((d * d + 1 - k * k) / (2 * d), -1, 1); a[e] = (k * k * np.arccos(u) + np.arccos(w) - .5 * np.sqrt(np.clip((1 + k - d) * (d + k - 1) * (d - k + 1) * (d + k + 1), 0, None))) / np.pi
    return 1 - KEPT * (a * I).mean(1)
def logp(q):
    P, c, k, b, lr = q
    if not (abs(P - P0) < .05 and abs(c) < .1 and .005 < k < .1 and 0 <= b < 1 + k and -5 < lr < 5): return -np.inf
    r = (yy - model(tt, P, c, k, b, np.exp(lr))) / (s0 * beta); r = np.clip(r, -4, 4); return -.5 * (r @ r) - (0 if FREE else .5 * ((np.exp(lr) / RHO - 1) / .22) ** 2)
if WHICH in ALL:
    N = 24; Q = np.array([P0, 0, .030, .3, np.log(RHO)]) + rng.normal(0, 1, (N, 5)) * [.0005, .002, .001, .1, .1]; Q[:, 3] = abs(Q[:, 3]); L = np.array([logp(q) for q in Q]); C = []
    for step in range(5000):                                     # sampler with stretch moves (Goodman & Weare 2010)
        for h in (0, 1):
            for i in range(h, N, 2):
                j = (rng.integers(N // 2) * 2 + 1 - h); g = (1 + rng.random()) ** 2 / 2; q = Q[j] + g * (Q[i] - Q[j]); l = logp(q)
                if np.log(rng.random()) < 4 * np.log(g) + l - L[i]: Q[i], L[i] = q, l
        if step >= 1500 and step % 5 == 0: C.append(Q.copy())
    C = np.concatenate(C); np.save('chain_%s%s.npy' % (WHICH, '_free' if FREE else ''), C)
else: C = np.concatenate([np.load('chain_%s.npy' % k) for k in ALL])
P, c, k, b, rho = *C[:, :4].T, np.exp(C[:, 4]); ar = 4.2083 * (P * P * rho) ** (1 / 3); g = np.clip((1 + k) ** 2 - b * b, 0, None); T14 = 24 * P / np.pi * np.arcsin(np.clip(np.sqrt(g) / ar / np.sqrt(np.clip(1 - (b / ar) ** 2, 1e-9, None)), 0, 1)); R = k * rng.normal(RS, ES, len(k)) * 109.076; a = (M * (P / 365.25) ** 2) ** (1 / 3)
pc = lambda v, d: [round(float(z), d) for z in np.percentile(v, [50, 15.87, 84.13])]; r = (yy - model(tt, *np.median(C[:, :4], 0), np.exp(np.median(C[:, 4])))) / (s0 * beta)
J = dict(period_d=pc(P, 5), mid_time_bjd_tdb=pc(c + 2457626.8233, 4), radius_ratio=pc(k, 4), impact=pc(b, 2), density_solar=pc(rho, 2), density_expected=round(RHO, 2), length_h=pc(T14, 2), radius_earth=pc(R, 2), radius_95=round(float(np.percentile(R, 95)), 2), distance_au=round(float(np.median(a)), 4), chi2_per_point=round(float((r * r).mean()), 2), points=len(tt), noise_ppm=round(1e6 * s0))
json.dump(J, open('fit%s%s.json' % ('_' + WHICH if WHICH in ALL else '', '_free' if FREE else ''), 'w'), indent=1); print(json.dumps(J))
if WHICH not in ALL:
    KEPT = ALL['published'][0]; pm = np.median(C[:, :4], 0); pr = float(np.exp(np.median(C[:, 4]))); p, c0 = pm[0], pm[1]; import os
    def fold(t, y, width=.5 / 24, W=8 / 24):
        x = (t - c0 + p / 2) % p - p / 2; n = np.round((t - c0) / p); q = y.copy()
        for m in np.unique(n): o = (n == m) & (abs(x) > .075) & (abs(x) < W + .05); q[n == m] += (1 - np.median(y[o])) if o.sum() > 6 else np.nan
        e = np.arange(-W, W + width / 2, width); s = 1.4826 * np.median(abs(np.diff(y))) / 2 ** .5; g = [np.flatnonzero((x >= a_) & (x < a_ + width) & np.isfinite(q)) for a_ in e[:-1]]; return [(24 * (a_ + width / 2), q[i].mean(), s / len(i) ** .5, len(i)) for a_, i in zip(e[:-1], g) if len(i) > 1]
    F = fold(t, y); u = np.genfromtxt('light_own_B.csv', delimiter=',', names=True); G = {round(a_[0], 2): a_ for a_ in fold(u['bjd_tdb'] - 2457626.8233, u['flux'])}
    open('folded_light_curve.csv', 'w').write('hours_from_mid_transit,published_average,error,exposures,own_light_B,own_error\n' + ''.join('%.2f,%.6f,%.6f,%d,%.6f,%.6f\n' % (a_, b_, e_, n_, *G[round(a_, 2)][1:3]) for a_, b_, e_, n_ in F))
    h = np.r_[-8, np.arange(-2.4, 2.41, .1), 8]; mo = 1 - (1 - model(h / 24 + c0, p, c0, pm[2], pm[3], pr)); rows = ['%.2f,%.6f,%.6f,' % (a_, b_, e_) for a_, b_, e_, _ in F] + ['%.2f,,,%.6f' % z_ for z_ in zip(h, mo)]
    open('graph.csv', 'w').write('hours_from_mid_transit,k2_average,k2_error,planet_model\n' + '\n'.join(rows) + '\n')
