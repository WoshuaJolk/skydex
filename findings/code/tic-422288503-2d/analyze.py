"""Measures the dips of TIC 422288503 in the light curve of this folder. Needs only numpy.
light_c17.csv: time (BJD_TDB), the star's own light, and the same light after the slow changes of star and telescope were taken out by a noise model.
Every dip is compared with a straight line through the light just before and after it. Writes dips.csv and results.json."""
import json, numpy as np
P, T0, LEN = 2.427677, 2458218.20145, 1.31 / 24          # days; LEN = first to last contact
a = np.loadtxt('light_c17.csv', delimiter=',', skiprows=1); t, y = a[:, 0], a[:, 2]
def dip(c, inner=.42, near=.75, far=.40):
    b = abs(t - c); i = b < inner * LEN; o = (b > near * LEN) & (b < far)
    if i.sum() < 1 or min(((t < c) & o).sum(), ((t > c) & o).sum()) < 6: return None
    p = np.polyfit(t[o] - c, y[o], 1); r = y[o] - np.polyval(p, t[o] - c); s = 1.4826 * np.median(abs(r)); g = abs(r) < 4 * s; p = np.polyfit(t[o][g] - c, y[o][g], 1); r = y[o][g] - np.polyval(p, t[o][g] - c)
    return float(np.mean(np.polyval(p, t[i] - c) - y[i])), float(r.std() * np.sqrt(1 / i.sum() + 1 / g.sum())), int(i.sum())
def mean(L): d, e = np.array([x[0] for x in L]), np.array([x[1] for x in L]); w = 1 / e**2; return (d * w).sum() / w.sum(), 1 / np.sqrt(w.sum()), float((((d - (d * w).sum() / w.sum()) / e)**2).sum())
f = lambda L: dict(dips=len(L), depth_ppm=round(1e6 * mean(L)[0]), error_ppm=round(1e6 * mean(L)[1]), chi2=round(mean(L)[2], 1))
N = range(int(np.ceil((t[0] - T0) / P)), int((t[-1] - T0) / P) + 1); run = lambda x: [q for n in N for q in [dip(T0 + (n + x) * P)] if q]
rows = [(n, T0 + n * P) + q for n in N for q in [dip(T0 + n * P)] if q]; mid = rows[len(rows) // 2][0]; R = lambda k: [r[2:4] for r in rows if k(r[0])]
out = dict(all=f(R(lambda n: 1)), first_half=f(R(lambda n: n < mid)), second_half=f(R(lambda n: n >= mid)), even=f(R(lambda n: n % 2 == 0)), odd=f(R(lambda n: n % 2)), half_way_between=f([q[:2] for q in run(.5)]))
other = [m[0] / m[1] for x in np.arange(.04, .965, .01) for m in [mean(run(x))]]; m = mean(R(lambda n: 1))      # the same period, started at every other moment
out.update(strength_here=round(m[0] / m[1], 1), strongest_other_moment=round(max(other), 1), strongest_brightening=round(-min(other), 1))
with open('dips.csv', 'w') as g: g.write('number,middle_bjd_tdb,depth_ppm,error_ppm,exposures\n'); [g.write('%d,%.4f,%.0f,%.0f,%d\n' % (r[0], r[1], 1e6 * r[2], 1e6 * r[3], r[4])) for r in rows]
json.dump(out, open('results.json', 'w'), indent=1); print(json.dumps(out, indent=1))
