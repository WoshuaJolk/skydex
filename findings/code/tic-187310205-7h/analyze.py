"""Measures the dips of TIC 187310205 again from the two finished light curves. Needs only numpy.

It is a check of the numbers, not independent evidence: the light curves were cleaned beforehand.
The cleaning took out the slow changes (slower than 0.77 days) and the telescope's pointing. It did not use
the dips or their period; it leaves 97% of a dip of this kind.
"""
import csv, json
import numpy as np

P, T0, LENGTH = 0.2928272, 2457749.00160, 0.70 / 24      # days, BJD_TDB, days (simple box)

def load(name):
    r = np.array([[float(x) for x in row] for row in list(csv.reader(open(name)))[1:]])
    return r[:, 0], r[:, 1], r[:, 2]

def box(t, f, e, p, t0, length=LENGTH):
    """depth (ppm), its error, number of points in the dip; compared with the light within 3 lengths"""
    d = (t - t0 + p / 2) % p - p / 2
    # a point counts as inside when the middle of its 29.4-minute exposure lies in the dip
    i, o = np.abs(d) < length / 2, (np.abs(d) > length) & (np.abs(d) < 3 * length)
    w = 1 / e ** 2
    a, b = np.sum(f[i] * w[i]) / w[i].sum(), np.sum(f[o] * w[o]) / w[o].sum()
    return 1e6 * (b - a), 1e6 * np.sqrt(1 / w[i].sum() + 1 / w[o].sum()), int(i.sum())

def scan(t, f, e, fmin=2.0, fmax=7.0, step=0.0005, length=LENGTH):
    """strongest dip at any period between 3.4 and 12 hours, without using the known period"""
    t = t - t.mean(); w = 1 / e ** 2; f = f - np.sum(f * w) / w.sum()
    out = []
    for nu in np.arange(fmin, fmax, step):
        n = int(round(1 / (nu * length) * 4)); ph = ((t * nu) % 1 * n).astype(int) % n
        a, b = np.bincount(ph, f * w, n), np.bincount(ph, w, n)
        a, b = [sum(np.roll(x, -k) for k in range(4)) for x in (a, b)]
        s = np.where(b > 0, -a / np.sqrt(np.maximum(b, 1e-9)), 0) / np.sqrt(np.maximum(1 - b / w.sum(), 1e-9))
        out.append((s.max(), nu))
    return np.array(out)

C = {'campaign 6 (2015)': load('light_c06.csv'), 'campaign 17 (2018)': load('light_c17.csv')}
R = {}
for name, (t, f, e) in C.items():
    d, s, n = box(t, f, e, P, T0)
    sc = scan(t, f, e); k = sc[:, 0].argmax(); far = np.abs(sc[:, 1] - sc[k, 1]) > 0.02
    R[name] = dict(depth_ppm=round(d, 1), error_ppm=round(s, 1), strength=round(d / s, 1), points_in_dip=n,
                   strongest_period_d=round(1 / sc[k, 1], 5), its_strength=round(float(sc[k, 0]), 1),
                   strongest_elsewhere=round(float(sc[far, 0].max()), 1))
t, f, e = [np.concatenate([c[i] for c in C.values()]) for i in range(3)]
d, s, n = box(t, f, e, P, T0)
other = []
for x in np.arange(0.15, 0.86, 0.01):
    a = box(t, f, e, P, T0 + x * P); other.append(a[0] / a[1])
odd = np.round((t - T0) / P).astype(int) % 2 == 1
near = {}
for q in (-2, -1, 1, 2):                                   # period wrong by q/1000 of itself
    a = box(t, f, e, P * (1 + q / 1000), T0); near[f'{q / 10:+.1f}%'] = round(a[0] / a[1], 1)
R['both'] = dict(depth_ppm=round(d, 1), error_ppm=round(s, 1), strength=round(d / s, 1), points_in_dip=n,
                 cycles_with_data=len(set(np.round((t - T0) / P)[np.abs((t - T0 + P / 2) % P - P / 2) < LENGTH / 2])),
                 odd_ppm=[round(x, 1) for x in box(t[odd], f[odd], e[odd], P, T0)[:2]],
                 even_ppm=[round(x, 1) for x in box(t[~odd], f[~odd], e[~odd], P, T0)[:2]],
                 strongest_at_other_phases=round(max(other), 1), strength_with_wrong_period=near)
# Between the campaigns lie more than 3,300 orbits. Could it be one or two more or fewer?
def shape(d, length=0.78 / 24, exp=0.0204):                # dip seen through the 29.4-minute exposure, 1 = full depth
    u = np.abs(d[:, None] + np.linspace(-.5, .5, 9) * exp); return np.clip((length / 2 - u) / (.12 * length) + .5, 0, 1).mean(1)
def fit(p, t0):
    g = np.zeros(len(t)); gain = 0; num = den = 0
    m = shape((t - t0 + p / 2) % p - p / 2)
    for a in (t < 2457700, t > 2457700):                   # each campaign has its own zero level
        w = 1 / e[a] ** 2; q = m[a] - np.sum(m[a] * w) / w.sum(); num += -np.sum(q * f[a] * w); den += np.sum(q * q * w)
    return num / den ** .5, 1e6 * num / den                # strength, depth in ppm
gap, best = 2458215.0 - 2457257.0, {}
for k in range(-3, 4):
    p0 = 1 / (1 / P + k / gap)
    best[k] = max((fit(p, x)[0], p, x) for p in p0 + np.arange(-12, 13) * 1e-6 for x in T0 + np.arange(-.146, .147, .004))
s0, p1, x1 = best[0]
R['number_of_orbits_between'] = {f'{k:+d}': dict(period_d=round(b[1], 6), strength=round(float(b[0]), 1),
                                 chi2_worse_by=round(float(s0 ** 2 - b[0] ** 2), 1)) for k, b in best.items()}
R['both']['depth_with_exposure_time_ppm'] = round(float(fit(p1, x1)[1]), 1)
json.dump(R, open('results.json', 'w'), indent=1, default=float)
print(open('results.json').read())
