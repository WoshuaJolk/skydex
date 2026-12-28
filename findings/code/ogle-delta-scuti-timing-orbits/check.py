"""Recounts every number of the page from the attached tables, and repeats the Gaia test from the attached Gaia visits (about a minute)."""
import csv, os, numpy as np
from timing import orbit_delay, solve, YEAR
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(1)
def table(name):
    r = list(csv.DictReader(open(os.path.join(HERE, name)))); out = {}
    for k in r[0]:
        try: out[k] = np.array([float(x[k]) if x[k] != '' else np.nan for x in r]) if k not in ('star', 'gaia_dr4') else np.array([x[k] for x in r])
        except ValueError: out[k] = np.array([x[k] for x in r])
    return out
def mean(x, e):
    """weighted mean; the error comes from drawing the stars again, so it includes real scatter"""
    w = 1 / e**2; n = len(x); return np.average(x, weights=w), np.std([np.average(x[i], weights=w[i]) for i in (rng.integers(0, n, n) for _ in range(1000))])
def show(a): return f'{a[0]:.2f} +- {a[1]:.2f}'

def rule(p):
    r = np.maximum(p['s1'], p['s2']) / np.maximum(np.minimum(p['s1'], p['s2']), 0.01)
    return (p['P'] < 2000) & (p['P'] > 20.05) & (p['Z'] >= 40) & (p['Z'] >= 2*p['Znext']) & (p['Zother'] <= 0.2*p['Z']) & (((r < 1.5) & (p['ang'] < 20)) | ((p['dv1'] < 3) & (p['dv2'] < 3))) & (p['Zleft'] <= 2*p['nleft'] + 0.15*p['Z'])

# 1. the rule, on the real light curves and on the controls
p = table('search_peaks.csv'); s = table('stars.csv'); l = table('stars_long.csv'); n = len(table('searched.csv')['star'])
ok = rule(p)
real = ok & (p['kind'] == 'real'); P = p['P']; have = set(p['star'][real | (ok & (p['kind'] == 'second'))])
print(f'{n} stars searched; {real.sum()} pass: {(real & (P < 480)).sum()} below 480 d, {(real & (P >= 480) & (P < 1000)).sum()} at 480-1,000 d, {(real & (P < 1000)).sum()} below 1,000 d, {(real & (P >= 1000)).sum()} at 1,000-2,000 d')
print('left out: found only after a longer wave was removed:', (ok & (p['kind'] == 'second')).sum())
none = np.array([x not in have for x in p['star']])
for k, name in (('shuffled1', 'seasons moved to other years, 1'), ('shuffled2', '2'), ('shuffled3', '3'), ('size', 'change of size instead of delay')):
    q = ok & (p['kind'] == k); print(f'  control, {name}: {q.sum()} pass, of these in stars without a candidate {(q & none).sum()}: {(q & none & (P < 480)).sum()} below 480 d, {(q & none & (P >= 480) & (P < 1000)).sum()} at 480-1,000 d, {(q & none & (P < 1000)).sum()} below 1,000 d')
weak = ok & none & (P < 1000) & np.isin(p['kind'], ['shuffled1', 'shuffled2', 'shuffled3']); print(f'  strength below 100: {(weak & (p["Z"] < 100)).sum()} of the {weak.sum()} shuffled passes below 1,000 d, and {(s["strength"] < 100).sum()} of the {len(s["strength"])} stars')
d = s['delay_s']; print(f'stars.csv: {len(d)} stars; delay {d.min():.0f} to {d.max():.0f} s, median {np.median(d):.0f}; period {s["delay_period_d"].min():.0f} to {s["delay_period_d"].max():.0f} d, median {np.median(s["delay_period_d"]):.0f}; within 1/2800 per day of one year {int(s["near_year"].sum())}, of half a year {int(s["near_half_year"].sum())}; one-year alias above 0.7 of the strength {(s["year_alias_strength"] > 0.7*s["strength"]).sum()}')

# 2. does another data set show the same delay (same period, size and phase)?
def same(t, a, b, e): return ((t[a] - t['delay_s'])**2 + t[b]**2) / (t[e]**2 + t['e_delay_s']**2) < 11.83      # 3 sigma for two numbers
def repeat(t, a, b, e, name, least):
    k = (t['delay_s'] / t[e] >= least); g = same(t, a, b, e) & (np.hypot(t[a], t[b]) > 3 * t[e]); R = []
    for _ in range(300):
        h = rng.uniform(0, 2*np.pi, len(k)); u = dict(t); u[a] = t[a]*np.cos(h) - t[b]*np.sin(h); u[b] = t[a]*np.sin(h) + t[b]*np.cos(h); R.append((same(u, a, b, e) & (np.hypot(u[a], u[b]) > 3*u[e]))[k].mean())
    q = t[e] > 0; print(f'  {name}: expected at {least}+ sigma in {k.sum()} stars, same period, size and phase in {(g & k).sum()} (random phase, period held fixed: {100*np.mean(R):.0f}%); all {q.sum()} stars with data together: {show(mean((t[a]/t["delay_s"])[q], (t[e]/t["delay_s"])[q]))} of the size')
for t, name in ((s, 'below 1,000 d'), (l, 'above 1,000 d')): print(name); repeat(t, 'ogle3_in_step_s', 'ogle3_quarter_s', 'e_ogle3_s', 'OGLE-III', 5); repeat(t, 'v_in_step_s', 'v_quarter_s', 'e_v_s', 'V band', 5)
print('first overtone of the same star (ratio of the two periods 0.755 to 0.790)')
for t, name in ((s, 'below 1,000 d'), (l, 'above 1,000 d')):
    k = t['e_overtone_s'] < t['delay_s'] / 3; g = same(t, 'overtone_in_step_s', 'overtone_quarter_s', 'e_overtone_s'); x = t['overtone_in_step_s'][k]; e = t['e_overtone_s'][k]; z = t['delay_s'][k]; print(f'  {name}: {k.sum()} stars can be tested, same delay in seconds in {(g & k).sum()}; delay above 3 sigma on its own in {(x > 3*e).sum()}; together {show(mean(x/z, e/z))} of the delay of the main pulsation')

# 3. Gaia DR4: frequency, drift and the whole orbit fixed from OGLE-IV; free: level, wave, and how much of the orbit's delay is there
def gaia(t, y, e, f, fd, orbit):
    t1 = orbit_delay(t, *orbit); t2 = orbit_delay(t - orbit[0]/4, *orbit); nh = 1 if len(t) < 25 else 2; h = np.arange(1, nh + 1); r = np.zeros(2); good = np.ones(len(t), bool)
    for it in range(12):
        u = t - (r[0]*t1 + r[1]*t2) / 86400; x = 2*np.pi*((f*u + 0.5*fd*u*u) % 1); C, S = np.cos(np.outer(x, h)), np.sin(np.outer(x, h)); W = good / e; X = np.column_stack([np.ones(len(t)), C, S]); c = solve(X * W[:, None], y * W)
        q = (h * 2*np.pi*f/86400 * (c[1:1+nh] * S - c[1+nh:] * C)).sum(1); A = np.column_stack([X, q*t1, q*t2]); z = solve(A * W[:, None], y * W); left = y - A @ z; r += np.clip(z[-2:], -1, 1); s2 = np.sum((left*W)**2) / max(good.sum() - A.shape[1], 1); ng = np.abs(left) < 4*np.sqrt(s2)*e
        if it < 6 and ng.sum() > 0.8*len(t): good = ng
    K = np.linalg.pinv((A * W[:, None]).T @ (A * W[:, None])) * max(s2, 1); return r[0], np.sqrt(K[-2, -2]), r[1], np.sqrt(K[-1, -1])
G = {}
for name in ('gaia_visits_1.csv', 'gaia_visits_2.csv'):
    v = table(name)
    for a in np.unique(v['star']): k = v['star'] == a; G['OGLE-BLG-DSCT-%05d' % int(a)] = (v['bjd_tdb_2457000'][k], v['g_mag_1e-4'][k] / 1e4, np.hypot(v['error_1e-4'][k] / 1e4, 0.003))
orbit = lambda i: [s[c][i] for c in ('fit_period_d', 'fit_size_s', 'fit_h', 'fit_k', 'fit_M0')]; I = [i for i in range(len(d)) if s['star'][i] in G]
res = np.array([gaia(*G[s['star'][i]], s['fit_freq'][i], s['fit_drift'][i], orbit(i)) for i in I]); year = s['near_year'][I] == 1; print(f'Gaia DR4, {len(I)} stars below 1,000 d: {show(mean(res[:, 0], res[:, 1]))} of the OGLE delay; near one year ({year.sum()} stars) {show(mean(res[year, 0], res[year, 1]))}, the others {show(mean(res[~year, 0], res[~year, 1]))}; part a quarter turn late {show(mean(res[:, 2], res[:, 3]))}')
w = []
for _ in range(3): J = rng.permutation(I); c = np.array([gaia(*G[s['star'][i]], s['fit_freq'][i], s['fit_drift'][i], orbit(j)) for i, j in zip(I, J) if i != j]); c = c[c[:, 1] < 2]; w.append(mean(c[:, 0], c[:, 1]))
print('  control, orbits dealt to other stars:', ', '.join(show(x) for x in w)); k = l['e_gaia_ratio'] < 2; print(f'  {k.sum()} stars above 1,000 d (from the table): {show(mean(l["gaia_ratio"][k], l["e_gaia_ratio"][k]))}')

# 4. planted orbits
q = table('planted.csv'); right = np.abs(1/q['strongest_period_d'] - 1/q['planted_period_d']) < 1/3500; f = q['found'] == 1; k = q['planted_s'] / q['e_delay_s'] > 8; print(f'planted orbits: {len(f)}; found with a wrong period {(f & ~right).sum()}; found when above 8 sigma {(f & right & k).sum()} of {k.sum()}, their size {np.median((q["strongest_s"]/q["planted_s"])[f & right & k]):.2f} of the planted one')
g = q['planted_period_d'] < 1000; print('  found below 1,000 d by size of the delay:', ', '.join(f'{a:.0f} s {(f & g & (q["planted_s"] == a)).sum()} of {(g & (q["planted_s"] == a)).sum()}' for a in np.unique(q['planted_s'])))
w = table('planted_walks.csv'); seen = w['Zfree'] > 3*w['nfree']; g = rule(w) & seen; print(f'planted random walks: {len(g)}, clearly visible {seen.sum()}, of these pass {g.sum()}: {(g & (w["P"] < 480)).sum()} below 480 d, {(g & (w["P"] >= 480) & (w["P"] < 1000)).sum()} at 480-1,000 d')
