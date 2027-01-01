"""analyze.py : measures the dips of EPIC 246037733 in three light curves; needs only numpy. Writes results.json, dips.csv, folded_light_curve.csv and graph.csv.
light_published.csv = average of the two public light curves K2SFF and EVEREST 2 (slow changes taken out); light_own_A.csv, light_own_B.csv = made by own_light.py from NASA's pixels."""
import json
import numpy as np
P, T0, H = 10.21029, 2457768.6745, 2.66                       # period (days), middle of a dip (BJD_TDB), length (hours) from fit.py
half = H / 48
# One exposure is left out. In our first light curve it is 2.1% too faint; it was taken right after a correction of the telescope's pointing and lies in none of the dips.
# We left it out after we had seen what it does, so results.json gives the numbers with it as well.
LEFT_OUT = 2457785.411
def load(f, everything=False): v = np.genfromtxt(f, delimiter=',', names=True); v = v[everything | (abs(v['bjd_tdb'] - LEFT_OUT) > .005)]; return v['bjd_tdb'], v['flux'] / np.median(v['flux'])
def dips(t, y, c, p=P):
    """depth of every dip against a straight line through the light beside it: (number, ppm, exposures)"""
    x = (t - c + p / 2) % p - p / 2; i = abs(x) < .85 * half; o = (abs(x) > 1.2 * half) & (abs(x) < 1.2 * half + .45); n = np.round((t - c) / p); D = []
    for k in np.unique(n[i]):
        a, b = i & (n == k), o & (n == k)
        if a.sum() >= 2 and b.sum() > 6: q = np.polyfit(x[b], y[b], 1); D.append((int(k), 1e6 * (np.polyval(q, x[a]) - y[a]).mean(), int(a.sum())))
    return D
mean = lambda D: sum(d * n for _, d, n in D) / sum(n for _, _, n in D)
R, table = {}, []
for name in ('published', 'own_A', 'own_B', 'own_A_with_the_bad_exposure', 'own_B_with_the_bad_exposure'):
    t, y = load(f"light_{name.split('_with')[0]}.csv", 'with' in name); D = dips(t, y, T0); others = T0 + P * (.05 + .9 * (np.arange(300) + .5) / 300); O = np.array([mean(dips(t, y, c)) for c in others]); single = np.array([d for c in others[::7] for _, d, _ in dips(t, y, c)])
    err = max(O.std(), 1.4826 * np.median(abs(O - np.median(O)))); e1 = 1.4826 * np.median(abs(single - np.median(single))); w = np.array([d for _, d, _ in D]); k = np.array([n for n, _, _ in D])
    R[name] = dict(mean_depth_ppm=round(mean(D)), error_ppm=round(err), sigma=round(mean(D) / err, 1), strongest_of_300_other_phases_ppm=round(O.max()), error_of_one_dip_ppm=round(e1), chi2_equal_depth=round(((w - w.mean()) ** 2).sum() / e1 ** 2, 1), dips=len(D),
                   odd_ppm=round(w[k % 2 != 0].mean()), even_ppm=round(w[k % 2 == 0].mean()), error_odd_even_ppm=round(e1 / (len(w) / 2) ** .5), half_an_orbit_later_ppm=round(mean(dips(t, y, T0 + P / 2))))
    if 'with' not in name: table += [(name, n, round(T0 + n * P, 4), round(d), round(e1), m) for n, d, m in D]
    print(name, R[name])
open('dips.csv', 'w').write('light,cycle,mid_time_bjd_tdb,depth_ppm,error_ppm,exposures\n' + ''.join(','.join(map(str, r)) + '\n' for r in table))

def boxes(t, y, width, step=.0204):
    """depth / error and 1 / error^2 of a box of this width at every moment"""
    c = np.arange(t[0], t[-1], step); num = np.zeros(len(c)); den = np.zeros(len(c)); s = 1.4826 * np.median(abs(np.diff(y))) / 2 ** .5
    for k, a in enumerate(c):
        i0, i1, j0, j1 = np.searchsorted(t, (a - width / 2, a + width / 2, a - width / 2 - .4, a + width / 2 + .4)); n = i1 - i0; o = np.r_[y[j0:i0], y[i1:j1]]
        if n >= .6 * width / .0204 and len(o) > 8: den[k] = n / s ** 2 / (1 + n / len(o)); num[k] = (np.median(o) - y[i0:i1].mean()) * den[k]
    z = num[den > 0] / np.sqrt(den[den > 0]); beta = max(1., 1.4826 * np.median(abs(z - np.median(z)))); return c, num / beta ** 2, den / beta ** 2       # beta: the noise of whole boxes is larger than that of single points
def search(B, pmin, pmax):
    """strongest regular dip: strength, period, first middle, width; no single dip may give more than 60% of the strength squared"""
    best = (0, 0, 0, 0)
    for w, (c, num, den) in B.items():
        L = len(c); span = c[-1] - c[0]; p = pmin
        while p < pmax:
            s = p / .0204; k = np.arange(int(np.ceil(L / s))); i = np.round(np.arange(int(s))[:, None] + k * s).astype(int); g = i < L; i = np.where(g, i, 0); a, b = num[i] * g, den[i] * g; A, Q = a.sum(1), b.sum(1); S = np.where((Q > 0) & (A > 0), A / np.sqrt(np.where(Q > 0, Q, 1)), 0)
            one = np.where((b > 0) & (a > 0), a * a / np.where(b > 0, b, 1), 0).max(1); S[(one > .6 * S * S) | ((b > 0).sum(1) < 2)] = 0; j = S.argmax()
            if S[j] > best[0]: best = (float(S[j]), float(p), float(c[0] + j * .0204), w)
            p *= 1 + .25 * w / span
    return best
t, y = load('light_published.csv'); W = (2 / 24, 3 / 24, 4 / 24, 5 / 24); B = {w: boxes(t, y, w) for w in W}; real = search(B, 1, 18); up = search({w: (c, -a, b) for w, (c, a, b) in B.items()}, 1, 18)
near = {w: abs((c - T0 + P / 2) % P - P / 2) < H / 48 + w / 2 + .01 for w, (c, num, den) in B.items()}; C = {w: (c, np.where(near[w], 0, num), np.where(near[w], 0, den)) for w, (c, num, den) in B.items()}      # the same without the six dips
rng = np.random.default_rng(1); S, S0 = [], []
for _ in range(100):                                         # the same light with its pieces of two days in random order: with the dips in it, and with the dips cut out
    Z, Y = {}, {}; o = None
    for w, (c, a, b) in B.items(): n = 98; m = len(c) // n; o = rng.permutation(m) if o is None else o; j = (o[:, None] * n + np.arange(n)).ravel(); Z[w] = (c[:len(j)], a[j], b[j]); Y[w] = (c[:len(j)], C[w][1][j], C[w][2][j])
    S.append(search(Z, 1, 18)[0]); S0.append(search(Y, 1, 18)[0])
R['blind_search'] = dict(periods_days=[1, 18], strength=round(real[0], 1), period_d=round(real[1], 3), upside_down_strength=round(up[0], 1), scrambled=100, scrambled_strongest=round(max(S), 1), scrambled_median=round(float(np.median(S)), 1), scrambled_as_strong_as_the_signal=int(sum(v >= real[0] for v in S)), without_the_dips=round(search(C, 1, 18)[0], 1), scrambled_without_the_dips_strongest=round(max(S0), 1))
# second test: one half of the campaign finds the signal, the other half is looked at only at the moments that follow from it
mid = 2457778.0; A = {h: {w: boxes(t[g], y[g], w) for w in W} for h, g in (('first', t < mid), ('second', t >= mid))}
for h, other in (('second', 'first'), ('first', 'second')):
    s, p, c0, w = search(A[h], 1, 12); c, num, den = A[other][w]; play = np.arange(-.08, .081, .0204)
    def at(c1): return max(sum(num[i] for i in I) / max(sum(den[i] for i in I), 1e-9) ** .5 if len(I := [int(round(z)) for z in (np.arange(np.ceil((c[0] - c1 - q) / p), (c[-1] - c1 - q) / p + 1) * p + c1 + q - c[0]) / .0204 if 0 <= round(z) < len(c)]) else -9 for q in play)
    R[h + '_half_alone'] = dict(strength=round(s, 1), period_d=round(p, 3), other_half_at_the_predicted_times=round(float(at(c0)), 1), strongest_of_400_other_phases=round(float(max(at(c0 + p * f) for f in np.linspace(.06, .94, 400))), 1))
print(json.dumps({k: R[k] for k in list(R)[5:]}, indent=1)); json.dump(R, open('results.json', 'w'), indent=1)
