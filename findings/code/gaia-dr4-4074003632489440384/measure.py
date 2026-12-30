"""Prints every number of the page from the attached tables and writes results.json and epochs.csv.

Method. For each survey season, plate or catalogue the comparison stars give a smooth relation between the survey's magnitude and Gaia's brightness and
colour in 2015-2016 (straight line in colour and place, curve in brightness, outliers dropped). The target's distance from that relation is how much
fainter it was than in 2015-2016. Error = the distance that 68% of the comparison stars of the target's brightness in that same survey stay within."""
import json
import numpy as np, pandas as pd
from scipy.interpolate import PchipInterpolator
from scipy.optimize import least_squares
T = 4074003632489440384; R = {}
old, ps, zt = (pd.read_csv(f, index_col=0) for f in ('stars_old.csv', 'stars_panstarrs.csv', 'stars_ztf.csv')); gv = pd.read_csv('gaia_visits.csv')
P = old[['x', 'y', 'G', 'BP', 'RP']]; t = P.loc[T]; col = P.BP - P.RP
pct = lambda dm: 100 * (1 - 10 ** (-.4 * dm))


def change(m, curve=True):
    """fainter than in 2015-16 by (mag), error, number of like stars, share of them that lie as far or farther on the same side, all stars' own values"""
    m = m.reindex(P.index).values; dG = (P.G - t.G).values
    A = np.c_[np.ones(len(P)), dG, (col - col[T]).values, P.x / 600, P.y / 600]; A = np.c_[A, dG ** 2] if curve else A
    w = np.isfinite(m) & (np.hypot(P.x, P.y).values < 900) & (P.index.values != T); k = w.copy()
    for _ in range(15):
        p = np.linalg.lstsq(A[k], m[k], rcond=None)[0]; r = m - A @ p; s = 1.4826 * np.median(abs(r[k] - np.median(r[k]))); k2 = w & (abs(r) < 3.5 * s)
        if (k2 == k).all(): break
        k = k2
    d = r / p[1]; n = w & (abs(m - m[0]) < .4 * abs(p[1])); return d[0], np.percentile(abs(d[n]), 68), int(n.sum()), float(np.mean(d[n] * np.sign(d[0]) >= abs(d[0]))), pd.Series(np.where(w, d, np.nan), index=P.index)


# 1. every survey
rows = []; DEV = {}
for name, d, curve in (('old', old[old.columns[list(old.columns).index('O_1950.53'):]], True), ('Pan-STARRS', ps, True), ('ZTF', zt, False)):
    for c in d.columns:
        a = change(d[c], curve); DEV[c if name == 'old' else f'{name} {c}'] = a[4]
        b, y = (c.split('_')[0], c.split('_')[-1]) if name != 'old' else ('', c.split('_')[-1]); rows.append((name, c, b, float(y) if y[0].isdigit() else np.nan, *a[:4]))
E = pd.DataFrame(rows, columns=['survey', 'column', 'band', 'year', 'fainter_by', 'error', 'like_stars', 'share_as_far']); E.round(4).to_csv('epochs.csv', index=False)
print(E.round(3).to_string())
g = lambda s, b: E[(E.survey == s) & (E.band == b)].sort_values('year')

# 2. the last cycle: Gaia, then ZTF
G0 = t.G; gd = gv.G - gv.neighbours_G - G0; flat = gd[gv.year < 2016.95]; R['gaia_flat'] = dict(first=gv.year.min(), last=float(gv.year[flat.index[-1]]), visits=len(flat), std=round(flat.std(), 4), largest=round(abs(flat).max(), 4))
R['gaia_last'] = dict(year=gv.year.iloc[-1], fainter_by=round(float(gd.iloc[-1]), 3)); Y = [c for c in old.columns if c.startswith('G_')]; n = np.ptp(old[Y].dropna().drop(T).values, axis=1); me = float(np.ptp(old.loc[T, Y].values.astype(float)))
R['gaia_yearly_range'] = dict(target=round(me, 3), other_stars=len(n), median=round(float(np.median(n)), 4), as_large=int((n >= me).sum()))
r, gg = g('ZTF', 'r'), g('ZTF', 'g'); i = r.fainter_by.idxmax(); j = gg.fainter_by.idxmax()
R['deepest_ZTF'] = {b: dict(year=float(q.year[k]), mag=round(float(q.fainter_by[k]), 3), err=round(float(q.error[k]), 3), percent=round(float(pct(q.fainter_by[k])), 1)) for b, q, k in (('r', r, i), ('g', gg, j))}
R['last_ZTF'] = {b: dict(year=float(q.year.iloc[-1]), mag=round(float(q.fainter_by.iloc[-1]), 3), err=round(float(q.error.iloc[-1]), 3)) for b, q in (('r', r), ('g', gg))}
R['Pan-STARRS_r'] = [(float(a), round(float(b), 3), round(float(c), 3), round(float(pct(b)), 1)) for a, b, c in zip(*[g('Pan-STARRS', 'r')[k] for k in ('year', 'fainter_by', 'error')])]
w = r.fainter_by.values > .2; ratio_g = float(np.median(np.interp(r.year[w], gg.year, gg.fainter_by) / r.fainter_by[w])); pi, pr = g('Pan-STARRS', 'i'), g('Pan-STARRS', 'r'); ratio_i = float(np.mean([pi.fainter_by.iloc[k] / pr.fainter_by.iloc[k + 1] for k in (0, 1)]))
o = gv.year.values > 2018.3; ratio_G = float(np.median(gd[o] / np.interp(gv.year[o], r.year, r.fainter_by))); R['depth_ratio_to_r'] = dict(g=round(ratio_g, 2), i=round(ratio_i, 2), G=round(ratio_G, 2))
# one smooth curve in r through all points of 2014.7 to 2025.7
yy = np.r_[gv.year, r.year, gg.year]; mm = np.r_[gd / ratio_G, r.fainter_by, gg.fainter_by / ratio_g]; ee = np.r_[np.full(len(gv), .008), r.error, gg.error / ratio_g]
kn = np.array([2014.7, 2015.8, 2016.9, 2017.8, 2018.5, 2019.2, 2019.8, 2020.5, 2021.4, 2022., 2022.6, 2023.5, 2024.5, 2025.2, 2025.7]); fit = least_squares(lambda p: (PchipInterpolator(kn, p)(yy) - mm) / ee, np.interp(kn, yy[np.argsort(yy)], mm[np.argsort(yy)]), loss='soft_l1').x
F = PchipInterpolator(kn, fit); R['curve'] = dict(year=kn.tolist(), r_mag=[round(float(v), 3) for v in fit], scatter=round(float(np.std(F(yy) - mm)), 4)); u = np.arange(2014.7, 2025.7, .005); v = F(u)
span = lambda lim: (round(float(u[v > lim][0]), 2), round(float(u[v > lim][-1]), 2), round(float(u[v > lim][-1] - u[v > lim][0]), 1)); R['longer_than'] = {'0.05 mag': span(.05), '0.10 mag': span(.1), 'half depth': span(v.max() / 2)}; R['curve_deepest'] = (round(float(u[v.argmax()]), 1), round(float(v.max()), 3))


def cycle(per):                                # the measured cycle, repeated; the unobserved years between its end and the next start joined smoothly
    f = PchipInterpolator(np.r_[kn, 2014.7 + per], np.r_[fit, fit[0]]); return lambda y: f(2014.7 + (np.asarray(y, float) - 2014.7) % per)


# 3. time between the two recoveries: Pan-STARRS g and r (nothing adjusted) against this curve
q = pd.concat([g('Pan-STARRS', 'g').assign(k=ratio_g), g('Pan-STARRS', 'r').assign(k=1.)]); S = np.arange(11.1, 13.2, .01)
c2 = lambda q: np.array([(((q.fainter_by - q.k * cycle(p)(q.year)) / np.hypot(q.error, .012)) ** 2).sum() for p in S]); c = c2(q); ok = S[c < c.min() * (1 + 4 / (len(q) - 1))]
R['repeat_two_recoveries'] = dict(years=round(float(S[c.argmin()]), 2), low=round(float(ok.min()), 2), high=round(float(ok.max()), 2), chi2=round(float(c.min()), 1), points=len(q), leaving_one_out=sorted(round(float(S[c2(q.drop(k)).argmin()]), 2) for k in q.index))
same = []
for _, a in q.iterrows():                      # when was the star back at the same brightness, same filter
    z = (r if a.band == 'r' else gg); z = z[z.year > 2022.]
    if z.fainter_by.min() < a.fainter_by < z.fainter_by.max(): same.append((a.band, a.year, round(float(np.interp(-a.fainter_by, -z.fainter_by, z.year) - a.year), 2)))
R['same_brightness_again_after'] = same; per0 = 12.

# 4. the old measurements against the repeat; nothing adjusted to them
use = {'O_1950.53': ratio_g, 'E_1950.53': 1, 'J_1974.55': ratio_g, 'J_1976.40': ratio_g, 'I_1980.52': ratio_i, 'R_1984.66': 1, 'I_1987.74': ratio_i, 'R_1991.61': 1, 'R_1992.42': 1, 'F_1997.33': 1, 'UCAC_1999.48': 1, 'DENIS_I_1999.61': ratio_i}
x = E[E.survey == 'old'].set_index('column').loc[list(use)]; k = np.array(list(use.values())); y, d, e = x.year.values, x.fainter_by.values, x.error.values
chi = lambda per, off=0.: float((((d - k * cycle(per)(y - off)) / e) ** 2).sum())
R['old_epochs'] = dict(points=len(x), chi2_repeat_12yr=round(chi(per0), 1), chi2_always_bright=round(float(((d / e) ** 2).sum()), 1), chi2_best_constant=round(min(float((((d - k * a) / e) ** 2).sum()) for a in np.arange(0, .6, .005)), 1))
print('old epochs, mag fainter than in 2015-16: measured, error, expected with a 12.0-year repeat'); [print(f'   {n:18s}{a:+.2f} +- {b:.2f}   {q_ * float(cycle(per0)(yr)):.2f}') for n, yr, a, b, q_ in zip(use, y, d, e, k)]
PP = np.arange(11.1, 60, .01); c = np.array([chi(p) for p in PP]); near = PP < 13; b = c[near].argmin(); ok = PP[near][c[near] < c[near].min() + 4]; far = PP > 13; R['period_from_old_epochs_alone'] = dict(years=round(float(PP[b]), 2), low=round(float(ok.min()), 2), high=round(float(ok.max()), 2), chi2=round(float(c[b]), 1), next_best=(round(float(PP[far][c[far].argmin()]), 1), round(float(c[far].min()), 1)))
q_ = [np.array([(((np.delete(d, i) - np.delete(k, i) * cycle(p)(np.delete(y, i))) / np.delete(e, i)) ** 2).sum() for p in np.arange(11.1, 13., .02)]).argmin() for i in range(len(y))]; R['period_from_old_epochs_alone']['leaving_one_out'] = [round(11.1 + .02 * v_, 2) for v_ in (min(q_), max(q_))]
# would old fades at unrelated times agree as well? Points of one fade or one bright spell move together; three ways of grouping them
h = cycle(per0); rng = np.random.default_rng(1); N = 200000; R['unrelated_fades'] = {}
for name, grp in (('4 groups', [0, 0, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3]), ('6 groups', [0, 0, 1, 1, 2, 3, 3, 4, 4, 5, 5, 5]), ('7 groups', [0, 0, 1, 1, 2, 3, 4, 5, 5, 6, 6, 6])):
    grp = np.array(grp); n = grp.max() + 1; first = np.array([y[grp == a][0] for a in range(n)])[grp]; ph = rng.random((N, n)) * per0
    pred = np.stack([k[a] * h(2014.7 + ph[:, grp[a]] + y[a] - first[a]) for a in range(len(y))], 1); R['unrelated_fades'][name] = f'{int(((((d - pred) / e) ** 2).sum(1) <= chi(per0)).sum())} of {N} trials as good'
# how far each old fade may lie from its expected date
R['each_fade_shift_years'] = {}; off0 = np.arange(-6, 6, .02)
for name, i in (('1950', slice(0, 2)), ('1974-1980', slice(2, 5)), ('1984-1992', slice(5, 9)), ('1997-1999', slice(9, 12))):
    c_ = np.array([(((d - k * h(y - a)) / e)[i] ** 2).sum() for a in off0]); ok = off0[c_ < c_.min() + 4]; R['each_fade_shift_years'][name] = (round(float(off0[c_.argmin()]), 1), round(float(ok.min()), 1), round(float(ok.max()), 1))
# a clock, or a cycle whose fades come early or late at random? Mean likelihood against the strict 12.0-year repeat (1 = equally good)
cyc_no = np.floor((y - (2010 - per0 / 2)) / per0).astype(int); un, ix = np.unique(cyc_no, return_inverse=True); R['random_early_or_late'] = {}
for sg in (.5, 1., 1.5, 2., 3., 4.):
    sh = rng.normal(0, sg, (20000, len(un)))[:, ix]; cc = (((d - k * h(y - sh)) / e) ** 2).sum(1); R['random_early_or_late'][f'{sg} yr'] = round(float(np.mean(np.exp(-.5 * (cc - chi(per0))))), 2)
off = np.arange(-6, 6, .01); co = np.array([chi(per0, a) for a in off]); R['dates_shifted'] = dict(best=round(float(off[co.argmin()]), 2), share_as_good=round(float((co <= chi(per0)).mean()), 3))
# the same curve fitted to every comparison star with at least 10 of the 12 measurements: amplitude (1 = like the last fade) with a free level
m = k * h(y); D = pd.DataFrame({n: DEV[n] for n in use}); D.loc[T] = d


def amp(v):
    w = np.isfinite(v); A = np.c_[np.ones(w.sum()), m[w]] / e[w, None]; return np.linalg.lstsq(A, v[w] / e[w], rcond=None)[0][1]


D = D[D.notna().sum(axis=1) >= 10]; a = pd.Series({s: amp(v.values) for s, v in D.iterrows()}); o = a.drop(T); R['same_curve_in_other_stars'] = dict(target=round(a[T], 2), stars=len(o), scatter=round(1.4826 * float(np.median(abs(o - o.median()))), 2), largest=[round(v_, 2) for v_ in o.sort_values()[-3:]])
fits = lambda v, w: (float((((v - m) / e)[w] ** 2).sum()), min(float((((v - k * c_) / e)[w] ** 2).sum()) for c_ in np.arange(-1, 1.5, .02)))
z = [fits(v.values, np.isfinite(v.values)) for s_, v in D.drop(T).iterrows()]; R['same_curve_in_other_stars']['stars_that_fit_the_12yr_curve_better_than_any_constant'] = int(sum(a_ < b_ for a_, b_ in z))

# 5. like with like: two dates in the same or nearly the same band, difference of the star minus that of its comparison stars
pairs = {}
for a, b in (('2MASS_J_1998.53', 'VHS_J_2015.54'), ('DENIS_J_1999.61', 'VHS_J_2015.54'), ('R_1984.66', 'R_1992.42'), ('R_1984.66', 'R_1991.61'), ('F_1997.33', 'R_1991.61'), ('F_1997.33', 'R_1992.42'), ('I_1987.74', 'I_1980.52'), ('DENIS_I_1999.61', 'I_1980.52'), ('E_1950.53', 'R_1992.42')):
    f = lambda s: DEV[s].where(DEV[s].index != T, E[E['column'] == s].fainter_by.iloc[0]); z = (f(a) - f(b)); raw = old[a]; near = z.notna() & (z.index != T) & (abs(raw - raw[T]) < .4); pairs[f'{a} minus {b}'] = (round(z[T], 2), round(float(np.percentile(abs(z[near] - z[near].median()), 68)), 2), int(near.sum()), int((z[near] >= z[T]).sum()))
z = old['2MASS_J_1998.53'] - old['VHS_J_2015.54']; near = z.notna() & (z.index != T) & (abs(old['2MASS_J_1998.53'] - old.loc[T, '2MASS_J_1998.53']) < .4); pairs['2MASS J minus VHS J, plain difference'] = (round(z[T] - z[near].median(), 2), round(float(np.percentile(abs(z[near] - z[near].median()), 68)), 2), int(near.sum()), int((z[near] - z[near].median() >= z[T] - z[near].median()).sum())); R['pairs (difference, error, stars, stars as far)'] = pairs

# 6. the undated SPM4 value: which dates in 2004-2008 would agree with the repeat (green light, between g and r)
s4 = E[E['column'] == 'SPM4_V'].iloc[0]; yr = np.arange(2004, 2009, .01); z = (s4.fainter_by - (1 + ratio_g) / 2 * h(yr)) / s4.error; R['SPM4_V'] = dict(fainter_by=round(s4.fainter_by, 2), error=round(s4.error, 2), agrees_from=round(float(yr[abs(z) < 2].min()), 1), expected={str(a): round(float((1 + ratio_g) / 2 * h(a)), 2) for a in (2005, 2006, 2007, 2008, 2008.7)})
# the SPM4 blue value, left out above (plates of several years, poor photometry): the mismatch if it counted at its mean date
s5 = E[E['column'] == 'SPM4_B'].iloc[0]; z = lambda p: ((s5.fainter_by - ratio_g * p) / s5.error) ** 2; R['SPM4_B'] = dict(fainter_by=round(s5.fainter_by, 2), error=round(s5.error, 2), expected_1969=round(ratio_g * float(h(1969.43)), 2), chi2_repeat_12yr_with_it=round(chi(per0) + z(float(h(1969.43))), 1), chi2_best_constant_with_it=round(min(float((((d - k * a) / e) ** 2).sum()) + z(a) for a in np.arange(0, .6, .005)), 1))
# 7. what comes next
R['next'] = {}
for p in (11.75, 12., 12.25):
    f = cycle(p); u2 = np.arange(2026.5, 2026.5 + p, .01); v2 = f(u2); lim = v2 > v.max() / 2; R['next'][str(p)] = dict(down_0_05=round(float(u2[v2 > .05][0]), 1), half_depth=round(float(u2[lim][0]), 1), deepest=round(float(u2[v2.argmax()]), 1))
R['bright_level_r_mag_now'] = round(float(zt.loc[T, r.column.iloc[-1]]), 3); json.dump(R, open('results.json', 'w'), indent=1, default=float); print(json.dumps(R, indent=1, default=float))
