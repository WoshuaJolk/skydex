#!/usr/bin/env python3
"""TIC 377153067: how signal c was found, and how easily chance does the same.
Two clear dips that do not belong to signal b lie D days apart. Their period can only be D/n. For every n with a period above 20 days the strength of all OTHER dips it predicts is added up
(at least three of them must have light). Each of the two times may shift by up to 40 minutes, about twice its error, because the predictions follow from them. The same is done, with the same freedom,
for 3,000 pairs of random moments about as far apart in the same light. The dips of b are left out everywhere. The false pairs are counted twice: with and without the dips of c in the light
(if c is real, they are not noise). For comparison the test is also done without any freedom in the times, for dips of 3.0 and of 3.3 hours: that was its first form.
usage: python3 second_signal.py   (a few minutes; writes second_signal.json; needs numpy and scipy)"""
import json, os
from multiprocessing import Pool
import numpy as np
import analyze
from analyze import DT, HERE, SIGNALS, filtered, sectors

analyze.OTHER = []; analyze.LENGTHS = (18, 20); FIRST, SECOND, FREE = 1798.39, 2908.07, 4            # the two dips (BTJD); freedom of each time in steps of 10 minutes

def others(N, D, good, a, b, free):
    """Largest summed strength of the other predicted dips over all n (and all allowed shifts of the two times); its period, number of dips and n."""
    s = np.arange(-free, free + 1); s1, s2 = (v.ravel()[:, None] for v in np.meshgrid(s, s, indexing='ij')); size = len(N); best = (0., 0., 0, 0)
    for k in range(1, int((b - a) * DT / 20) + 1):
        p = (b - a) / k; c = np.arange(np.ceil(-a / p), np.floor((size - 1 - a) / p) + 1); c = c[(c != 0) & (c != k)]
        if len(c) < 3: continue
        j = np.round(a + s1 + c * (b + s2 - a - s1) / k).astype(int); ok = (j >= 0) & (j < size); j = np.clip(j, 0, size - 1); ok &= good[j]; n = ok.sum(1); d = (D[j] * ok).sum(1); z = np.where((n >= 3) & (d > 0), (N[j] * ok).sum(1) / np.sqrt(np.maximum(d, 1e-30)), 0); q = int(z.argmax())
        if z[q] > best[0]: best = (float(z[q]), float((b + s2[q, 0] - a - s1[q, 0]) / k * DT), int(n[q]), k)
    return best

def test(light, a, b, free, cut=None, pairs=3000):
    """The real pair against false pairs."""
    N, D, good, t = light; r = others(N, D, good, a, b, free); g = good if cut is None else good & cut; rng = np.random.default_rng(3); ok = np.where(g)[0]; F = []
    while len(F) < pairs:
        i = int(rng.choice(ok)); j = i + b - a + int(rng.integers(-2000, 2001))
        if 0 <= j < len(N) and g[j]: F.append(others(N, D, g, i, j, free)[0])
    F = np.sort(F); return dict(sigma=round(r[0], 2), period_d=round(r[1], 3), dips=r[2], n=r[3], false_pairs=len(F), false_pairs_median=round(float(np.median(F)), 2), false_pairs_99_percent=round(float(np.quantile(F, .99)), 2), false_pairs_strongest=round(float(F[-1]), 2), false_pairs_as_strong=int((F >= r[0]).sum()))

if __name__ == '__main__':
    with Pool(int(os.environ.get('JOBS', min(8, os.cpu_count() or 4)))) as pool: S = pool.map(filtered, [('light_curve.csv', s) for s in sectors('light_curve.csv')], chunksize=1)
    lo = min(s['first'] for s in S); n = max(s['first'] + s['size'] for s in S) - lo; t = (np.arange(n) + lo) * DT; (P, T), (Pc, Tc) = SIGNALS['b'], SIGNALS['c']; away = lambda P, T: np.abs((t - T + P / 2) % P - P / 2); R = {}; J = []; names = []
    for m in (18, 20):
        N, D = np.zeros(n), np.zeros(n)
        for s in S: a, d = s['stat'][m]; j = s['first'] - lo; N[j:j + len(a)] = a; D[j:j + len(d)] = d
        good = (D > .25 * np.median(D[D > 0])) & (away(P, T) > .35); z = np.where(good, N / np.sqrt(np.maximum(D, 1e-30)), 0); near = lambda x: (lambda i: i - 6 + int(np.argmax(z[i - 6:i + 7])))(int(np.argmin(np.abs(t - x)))); a, b = near(FIRST), near(SECOND); h = '%.1f_hours' % (m / 6)
        R[h] = dict(two_dips_btjd=[round(float(t[a]), 2), round(float(t[b]), 2)], two_dips_sigma=[round(float(z[a]), 1), round(float(z[b]), 1)], days_apart=round((b - a) * DT, 2))
        for name, free, cut in (('with_freedom', FREE, None), ('with_freedom_false_pairs_without_the_dips_of_c', FREE, away(Pc, Tc) > .15), ('without_freedom', 0, None)): J.append(((N, D, good, t), a, b, free, cut)); names.append((h, name))
    with Pool(min(6, int(os.environ.get('JOBS', 6)))) as pool:
        for (h, name), r in zip(names, pool.starmap(test, J, chunksize=1)): R[h][name] = r; print(h, name, r, flush=True)
    json.dump(R, open(os.path.join(HERE, 'second_signal.json'), 'w'), indent=1)
