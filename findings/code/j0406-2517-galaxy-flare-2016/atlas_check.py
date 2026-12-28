"""ATLAS forced photometry of the 2016 flare, against the level before it and against Gaia.
Run: uv run --with numpy,scipy python atlas_check.py"""
import csv, json
import numpy as np
from scipy.optimize import curve_fit

A = {f: [] for f in 'co'}
for r in csv.DictReader(open('atlas.csv')):
    A[r['filter']].append((float(r['mjd']), float(r['ujy']), float(r['err']), float(r['chi_n'])))
N = {}                                   # one value per night (the UT date; Hawaii observes at 5 to 16 h UT), 3-sigma clip inside nights of 4 or more images
for f in A:
    a = np.array(A[f]); a = a[a[:, 3] < 5]; out = []
    for n in np.unique(np.floor(a[:, 0])):
        t, u, e = a[np.floor(a[:, 0]) == n, :3].T
        if len(u) >= 4:
            md = np.median(u); k = abs(u - md) < 3 * np.maximum(e, 1.48 * np.median(abs(u - md))); t, u, e = t[k], u[k], e[k]
        w = 1 / e**2; out.append((t.mean(), (u * w).sum() / w.sum(), w.sum()**-.5))
    N[f] = np.array(out)
res, sub = {}, {}
for f in N:
    n = N[f]; q = n[n[:, 0] < 57490]; w = 1 / q[:, 2]**2; lev = (q[:, 1] * w).sum() / w.sum()
    chi = ((q[:, 1] - lev)**2 * w).sum() / (len(q) - 1); s = max(1, chi**.5)
    sub[f] = np.c_[n[:, 0], n[:, 1] - lev, n[:, 2] * s]
    res[f + '_nights_before'] = len(q); res[f + '_level_before'] = round(lev, 1); res[f + '_chi2_before'] = round(chi, 2)
    p = sub[f][sub[f][:, 0] < 57490]; res[f + '_highest_night_before_sigma'] = round(float((p[:, 1] / p[:, 2]).max()), 1)
    late = sub[f][(sub[f][:, 0] > 57950) & (sub[f][:, 0] < 58180)]; w = 1 / late[:, 2]**2
    res[f + '_aug2017_mar2018'] = [round((late[:, 1] * w).sum() / w.sum(), 1), round(w.sum()**-.5 * max(1, (((late[:, 1] - (late[:, 1] * w).sum() / w.sum())**2 * w).sum() / (len(late) - 1))**.5), 1), len(late)]
# one exponential fade, the same time scale in both colours: gives the colour of the added light
c, o = [sub[f][(sub[f][:, 0] > 57600) & (sub[f][:, 0] < 57840)] for f in 'co']
t = np.r_[c[:, 0], o[:, 0]]; y = np.r_[c[:, 1], o[:, 1]]; e = np.r_[c[:, 2], o[:, 2]]; isc = np.r_[np.ones(len(c)), np.zeros(len(o))] > 0
m = lambda t, a, tau, r: a * np.exp(-(t - 57700) / tau) * np.where(isc, 1, 1 / r)
p, cov = curve_fit(m, t, y, (180, 120, 1.3), sigma=e, absolute_sigma=True)
chi = (((y - m(t, *p)) / e)**2).sum() / (len(y) - 3); s = np.sqrt(np.diag(cov)) * max(1, chi**.5)
res.update(nights_c=len(c), nights_o=len(o), c_flux_2016_11_08=[round(p[0], 1), round(s[0], 1)], efold_days=[round(p[1]), round(s[1])], c_over_o=[round(p[2], 3), round(s[2], 3)], fit_chi2=round(chi, 2))
res['sigma_first_60_days'] = {f: round(float((lambda a: ((a[:, 1] / a[:, 2]**2).sum() / (1 / a[:, 2]**2).sum()**.5))(sub[f][(sub[f][:, 0] > 57600) & (sub[f][:, 0] < 57700)])), 1) for f in 'co'}
# black body: AB flux ratio at 533 and 679 nm, Galactic dust E(B-V) 0.039 (A_c - A_o = 0.03 mag), as seen from Earth
bb = lambda T: (679 / 533)**3 * (np.exp(14.388e6 / (679 * T)) - 1) / (np.exp(14.388e6 / (533 * T)) - 1)
T = np.linspace(4000, 200000, 40000); R = bb(T); tr = lambda r: float(np.interp(r * 10**(0.4 * 0.031), R, T))
res['black_body_kK_seen_from_earth'] = [round(tr(p[2] + k * s[2]) / 1000, 1) for k in (-1, 0, 1)]
# the same ratio when whole nights are drawn again, those before the flare included
rng = np.random.default_rng(1); Rb = []
for _ in range(2000):
    tt, yy, ee, cc = [], [], [], []
    for f in 'co':
        n = N[f]; q = n[n[:, 0] < 57490]; q = q[rng.integers(0, len(q), len(q))]; w = 1 / q[:, 2]**2; b = (q[:, 1] * w).sum() / w.sum()
        k = n[(n[:, 0] > 57600) & (n[:, 0] < 57840)]; k = k[rng.integers(0, len(k), len(k))]; tt += list(k[:, 0]); yy += list(k[:, 1] - b); ee += list(k[:, 2]); cc += [f == 'c'] * len(k)
    tt, yy, ee, cc = map(np.array, (tt, yy, ee, cc))
    try: Rb.append(curve_fit(lambda t, a, tau, r: a * np.exp(-(t - 57700) / tau) * np.where(cc, 1, 1 / r), tt, yy, p, sigma=ee)[0][2])
    except RuntimeError: pass
Rb = np.percentile(Rb, [2.5, 16, 50, 84, 97.5]); res['c_over_o_redrawn_nights_2.5_16_50_84_97.5'] = [round(float(x), 2) for x in Rb]
res['black_body_kK_redrawn_16_84'] = [round(tr(x) / 1000, 1) for x in (Rb[1], Rb[3])]; res['black_body_kK_redrawn_2.5'] = round(tr(Rb[0]) / 1000, 1)
# Gaia's added light in G per visit, AB microjansky (DR4 zero point 25.7189, as in measure.py), beside the ATLAS curve
g = np.array([(float(r['mjd']), float(r['g_flux'])) for r in csv.DictReader(open('gaia_epochs.csv')) if r['g_flux']]); lev = np.median(g[g[:, 0] < 57492, 1]); f = 3631e6 * 10**(-0.4 * 25.7189)
g = g[(g[:, 0] > 57600) & (g[:, 0] < 57860)]; v = np.r_[0, np.cumsum(np.diff(g[:, 0]) > 10)]
res['date_gaia_G_atlas_c_atlas_o'] = [[round(float(g[v == k, 0].mean()), 1), round(float((np.median(g[v == k, 1]) - lev) * f), 1)] + [round(float(p[0] * np.exp(-(g[v == k, 0].mean() - 57700) / p[1]) / q), 1) for q in (1, p[2])] for k in np.unique(v)]
json.dump(res, open('atlas_numbers.json', 'w'), indent=1); print(json.dumps(res, indent=1))
