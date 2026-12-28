"""Every number of the page, from candidates.csv and visits.csv. Run: uv run --with numpy python measure.py  (about 2 minutes, one processor)"""
import csv, json, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(20261228)
R = list(csv.DictReader(open(H + '/candidates.csv')))
col = lambda n: np.array([float(r[n]) for r in R])
num = col('number').astype(int); T = col('wobble_h'); P = col('spin_h'); D = col('gaia_diameter_km'); A = col('wobble_mas'); K = (.5, 1., 2.); NAMES = ('half', 'one', 'two')
hit = np.array([abs(T / P / k - 1) <= .05 for k in K])                      # wobble = half the spin, the spin, twice the spin, within 5%
assert all(r['match'] == ''.join(n for n, h in zip(NAMES, hit[:, i]) if h) for i, r in enumerate(R))
size = np.digitize(D, [10, 30]); slow = P >= 7                              # the published wobble periods stop at 7.0 h
out = dict(asteroids=len(R), shortest_wobble_h=T.min())

# 1. Matches against chance, three ways of drawing "wrong" spins
def shuffled(sel, groups, n=10000):
    i = np.where(sel)[0]; o = np.zeros((n, 3)); g = [i[groups[i] == h] for h in np.unique(groups[i])]
    for j in range(n):
        p = P.copy()
        for x in g: p[x] = P[rng.permutation(x)]
        o[j] = [(abs(T[i] / p[i] / k - 1) <= .05).sum() for k in K]
    return o
def report(label, sel):
    n = int(sel.sum()); h = hit[:, sel].sum(1); s = '_slow' if (P[sel] >= 7).all() else ''
    e = np.array([col('chance_' + m + s)[sel].sum() for m in NAMES])        # spins of other catalogued asteroids of the same size
    t = np.digitize(T, np.quantile(T[sel], [1/3, 2/3]))
    a, b = shuffled(sel, size), shuffled(sel, size * 3 + t)                 # spins swapped among the candidates: of similar size; of similar size and similar wobble period
    c = [float(e.sum()), float(a.sum(1).mean()), float(b.sum(1).mean())]
    out[label] = dict(asteroids=n, matches=int(h.sum()), half=int(h[0]), one=int(h[1]), two=int(h[2]), chance_other_asteroids=round(c[0], 1), chance_swapped=round(c[1], 1), chance_swapped_similar_wobble=round(c[2], 1),
        chance_by_ratio={m: [round(float(x), 1) for x in (e[i], a[:, i].mean(), b[:, i].mean())] for i, m in enumerate(NAMES)}, most_in_10000_swaps=int(max(a.sum(1).max(), b.sum(1).max())),
        excess_percent=[round(float(100 * (h.sum() - x) / n), 1) for x in c], counting_error_percent=round(float(100 * np.sqrt(h.sum() * (1 - h.sum() / n)) / n), 1))
    print(label, out[label])
every = np.ones(len(R), bool)
report('all', every); report('spin_7h_or_slower', slow); report('spin_faster_than_7h', ~slow)
report('below_10_km', size == 0); report('10_to_30_km', size == 1); report('above_30_km', size == 2)
report('best_spins_only', np.isin([r['lcdb_quality'] for r in R], ['3-', '3']))

# control: made-up ratios that mean nothing physically
out['made_up_ratios'] = {}
for k in (.7, .8, 1.35, 1.5):
    n = int((abs(T / P / k - 1) <= .05).sum()); t = size * 3 + np.digitize(T, np.quantile(T, [1/3, 2/3])); e = []
    for j in range(2000):
        p = P.copy()
        for h in np.unique(t): x = np.where(t == h)[0]; p[x] = P[rng.permutation(x)]
        e.append((abs(T / p / k - 1) <= .05).sum())
    out['made_up_ratios'][k] = [n, round(float(np.mean(e)), 1)]
print('made-up ratios: matches, chance', out['made_up_ratios'])

# other windows of the same asteroids (other dates): do they match again? (comparison: unmatched asteroids whose spin is slow enough to match)
o = {n: [0, 0] for n in ('half or one', 'no match')}
for i, r in enumerate(R):
    for x in map(float, r['other_wobbles_h'].split()):
        g = 'half or one' if r['match'] in ('half', 'one') else 'no match' if r['match'] == '' and P[i] >= 7 else None
        if g: o[g][0] += any(abs(x / P[i] / k - 1) <= .05 for k in K); o[g][1] += 1
out['other_windows_match_of'] = o; print('other windows that match, of all', o)
known = np.array([r['known_pair'] == 'yes' for r in R]); out['known_pairs'] = [int(known.sum()), [f"({r['number']}) {r['name']} {r['match']}" for r in R if r['known_pair'] and r['match']]]; print('known pairs, those matched', out['known_pairs'])

# 2. Does the pattern of visits turn a wobble at the spin period into one at half of it?
V = {}
for r in csv.DictReader(open(H + '/visits.csv')): V.setdefault(int(r['number']), []).append([float(r[k] or 'nan') for k in ('day', 'residual_mas', 'error_mas', 'scan_angle_deg', 'g_mag')])
def search(t, Y, w, f):                     # least-squares sine plus constant at every trial frequency; returns the best period (h) of each row of Y
    s = np.sqrt(w); u = s / np.linalg.norm(s); a = 2 * np.pi * np.outer(f, t); C = np.cos(a) * s; S = np.sin(a) * s
    C -= np.outer(C @ u, u); S -= np.outer(S @ u, u); C /= np.linalg.norm(C, axis=1, keepdims=True); S -= (S * C).sum(1, keepdims=True) * C; S /= np.linalg.norm(S, axis=1, keepdims=True)
    Z = Y * s; Z = Z - np.outer(Z @ u, u); return 24 / f[((Z @ C.T) ** 2 + (Z @ S.T) ** 2).argmax(1)]
N = 2000; test = []
for i in range(len(R)):
    t, y, err, scan, _ = np.array(V[num[i]]).T; w = 1 / err ** 2; L = t.max() - t.min(); f = np.arange(1 / L, 24 / 7, 1 / (12 * L))
    mine = search(t, y[None], w, f)[0]
    x = 2 * np.pi * 24 / mine * t; M = np.stack([np.ones_like(t), np.cos(x), np.sin(x)], 1); b = np.linalg.lstsq(M / err[:, None], y / err, rcond=None)[0]
    rest = (y - M @ b) * np.sqrt(len(t) / max(len(t) - 4, 1)); noise = np.stack([rng.permutation(rest) for _ in range(N)])
    ph = 2 * np.pi * 24 / P[i] * t + rng.uniform(0, 2 * np.pi, (N, 1))
    sine = A[i] * np.sin(ph)                                                # (a) a plain sine at the spin period
    ci = rng.uniform(-1, 1, (N, 1)); om = rng.uniform(0, 2 * np.pi, (N, 1)); X = np.cos(ph); Yy = np.sin(ph) * ci   # (b) a round orbit with that period, any tilt, seen along Gaia's scans
    z = np.radians(scan); orb = (X * np.cos(om) - Yy * np.sin(om)) * np.sin(z) + (X * np.sin(om) + Yy * np.cos(om)) * np.cos(z)
    orb = A[i] * orb / np.maximum(np.sqrt(2) * (orb - orb.mean(1, keepdims=True)).std(1, keepdims=True), 1e-6)
    ts, to = search(t, sine + noise, w, f), search(t, orb + noise, w, f); q = lambda a, k: float(np.mean(abs(a / P[i] / k - 1) <= .05))
    test.append((mine, q(ts, 1), q(ts, .5), q(to, 1), q(to, .5)))
test = np.array(test); ok = abs(test[:, 0] / T - 1) <= .05
pc = lambda x: round(float(100 * x), 2)
rep = lambda s: dict(asteroids=int(s.sum()), my_search_returns_published_period=int(ok[s].sum()), sine_found_at_spin_percent=pc(test[s, 1].mean()), sine_found_at_half_percent=pc(test[s, 2].mean()), sine_worst_percent=pc(test[s, 2].max()),
    orbit_found_at_spin_percent=pc(test[s, 3].mean()), orbit_found_at_half_percent=pc(test[s, 4].mean()), orbit_worst_percent=pc(test[s, 4].max()), false_half_cases_if_all_wobbled_at_the_spin=round(float(np.maximum(test[s, 2], test[s, 4]).sum()), 1))
out['injection'] = dict(trials_each=N, half_spin_asteroids=rep(hit[0]), spin_asteroids=rep(hit[1]), all=rep(every)); print(out['injection'])
# 3. Would positions that shift with brightness, by the same rule for all asteroids, do it? Mean slope of residual against G
for g, s in (('half', hit[0]), ('one', hit[1])):
    b, e, need = [], [], []
    for i in np.where(s)[0]:
        t, y, err, _, G = np.array(V[num[i]]).T; j = np.isfinite(G); t, y, err, G = t[j], y[j], err[j], G[j]; M = np.stack([np.ones_like(t), t], 1) / err[:, None]; f = lambda x: x / err - M @ np.linalg.lstsq(M, x / err, rcond=None)[0]
        Y, X = f(y), f(G); b.append(X @ Y / (X @ X)); e.append(np.sqrt(max(((Y - b[-1] * X) ** 2).sum() / (len(t) - 3), 1) / (X @ X))); need.append(2 * A[i] / np.ptp(G))
    b, w = np.array(b), 1 / np.array(e) ** 2; mean = (b * w).sum() / w.sum(); chi = ((b - mean) ** 2 * w).sum() / (len(b) - 1)
    out['brightness_slope_' + g] = dict(mean_mas_per_mag=round(mean, 2), error=round(np.sqrt(max(chi, 1) / w.sum()), 2), positive=int((b > 0).sum()), of=len(b), slope_needed_median=round(float(np.median(need)), 1)); print(g, out['brightness_slope_' + g])
# 4. How long are the runs of visits? And does the injection test reproduce the one published halving, (1967) Menzel: 31.9 h here, 63 h from its brightness?
runs = {n: (max(v[0] for v in V[n]) - min(v[0] for v in V[n])) * 24 for n in V}; i = list(num).index(1967); r2 = np.random.default_rng(1967)
t, y, err, scan, _ = np.array(V[1967]).T; w = 1 / err ** 2; L = t.max() - t.min(); f = np.arange(1 / L, 24 / 7, 1 / (12 * L)); x = 2 * np.pi * 24 / search(t, y[None], w, f)[0] * t; M = np.stack([np.ones_like(t), np.cos(x), np.sin(x)], 1)
rest = (y - M @ np.linalg.lstsq(M / err[:, None], y / err, rcond=None)[0]) * np.sqrt(len(t) / (len(t) - 4)); noise = np.stack([r2.permutation(rest) for _ in range(N)])
ph = 2 * np.pi * 24 / 63 * t + r2.uniform(0, 2 * np.pi, (N, 1)); ci = r2.uniform(-1, 1, (N, 1)); om = r2.uniform(0, 2 * np.pi, (N, 1)); X = np.cos(ph); Yy = np.sin(ph) * ci; z = np.radians(scan)
orb = (X * np.cos(om) - Yy * np.sin(om)) * np.sin(z) + (X * np.sin(om) + Yy * np.cos(om)) * np.cos(z); orb = A[i] * orb / np.maximum(np.sqrt(2) * (orb - orb.mean(1, keepdims=True)).std(1, keepdims=True), 1e-6)
near = lambda Y: int((abs(search(t, Y + noise, w, f) / 31.5 - 1) <= .1).sum())   # within 10% of half of 63 h
out['run_length'] = dict(half_spin_asteroids_shortest_run_in_spins=round(min(runs[n] / p for n, p in zip(num[hit[0]], P[hit[0]])), 2), menzel_run_h=round(runs[1967], 1), menzel_trials=N, menzel_63h_sine_found_near_half=near(A[i] * np.sin(ph)), menzel_63h_orbit_found_near_half=near(orb)); print(out['run_length'])
json.dump(out, open(H + '/results.json', 'w'), indent=1, default=float)
