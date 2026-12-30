"""Measures the dips of TIC 187312084 (EPIC 212604941) in the two light curves of this folder. Needs only numpy.
light_c06.csv and light_c17.csv: time (BJD_TDB), the star's own light, and the same light after the slow changes of star and telescope were taken out by a noise model.
Every dip is compared with a straight line through the light just before and after it. Writes dips.csv and results.json."""
import json, numpy as np
P, T0, LEN = 13.472259, 2457646.4869, 2.56 / 24          # days; LEN = first to last contact
def dip(t, y, c, inner=.40, near=.60, far=.65):
    a = abs(t - c); i = a < inner * LEN; o = (a > near * LEN) & (a < far)
    if i.sum() < 2 or min(((t < c) & o).sum(), ((t > c) & o).sum()) < 6: return None
    p = np.polyfit(t[o] - c, y[o], 1); r = y[o] - np.polyval(p, t[o] - c); s = 1.4826 * np.median(abs(r)); g = abs(r) < 4 * s; p = np.polyfit(t[o][g] - c, y[o][g], 1); r = y[o][g] - np.polyval(p, t[o][g] - c)
    return float(np.mean(np.polyval(p, t[i] - c) - y[i])), float(r.std() * np.sqrt(1 / i.sum() + 1 / g.sum())), int(i.sum())
def mean(L): d, e = np.array([x[0] for x in L]), np.array([x[1] for x in L]); w = 1 / e**2; return (d * w).sum() / w.sum(), 1 / np.sqrt(w.sum()), float((((d - (d * w).sum() / w.sum()) / e)**2).sum())
D = {c: np.loadtxt(f'light_c{c:02d}.csv', delimiter=',', skiprows=1) for c in (6, 17)}; out = {}; rows = []
for c, a in D.items():
    t, y = a[:, 0], a[:, 2]
    for n in range(int(np.ceil((t[0] - T0) / P)), int((t[-1] - T0) / P) + 1):
        q = dip(t, y, T0 + n * P)
        if q: rows.append((c, n, T0 + n * P) + q)
f = lambda L: dict(dips=len(L), depth_ppm=round(1e6 * mean(L)[0]), error_ppm=round(1e6 * mean(L)[1]), chi2=round(mean(L)[2], 1))
R = lambda k: [r[3:5] for r in rows if k(r)]
out['all'] = f(R(lambda r: 1)); out['campaign_6'] = f(R(lambda r: r[0] == 6)); out['campaign_17'] = f(R(lambda r: r[0] == 17)); out['even'] = f(R(lambda r: r[1] % 2 == 0)); out['odd'] = f(R(lambda r: r[1] % 2))
half = [q[:2] for c, a in D.items() for n in range(-60, 60) for q in [dip(a[:, 0], a[:, 2], T0 + (n + .5) * P)] if q]; out['half_way_between'] = f(half)
other = []
for x in np.arange(.02, .98, .01):                       # the same period, started at every other moment
    L = [q[:2] for c, a in D.items() for n in range(-60, 60) for q in [dip(a[:, 0], a[:, 2], T0 + (n + x) * P)] if q]; m = mean(L); other.append(m[0] / m[1])
m = mean(R(lambda r: 1)); out['strength_here'] = round(m[0] / m[1], 1); out['strongest_other_moment'] = round(max(other), 1); out['strongest_brightening'] = round(-min(other), 1)
with open('dips.csv', 'w') as g: g.write('campaign,number,middle_bjd_tdb,depth_ppm,error_ppm,exposures\n'); [g.write('%d,%d,%.4f,%.0f,%.0f,%d\n' % (r[0], r[1], r[2], 1e6 * r[3], 1e6 * r[4], r[5])) for r in rows]
json.dump(out, open('results.json', 'w'), indent=1); print(json.dumps(out, indent=1))
