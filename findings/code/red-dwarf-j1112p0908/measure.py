"""Every number on the page, from the tables in this folder. Run: uv run --with numpy,scipy python measure.py   (about two minutes)
Star A = Gaia DR4 3867046926772461312, the red dwarf. Star B = Gaia DR4 3867046926772461440, the K star 3.3 arcseconds away."""
import csv, json
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import nnls
rng = np.random.default_rng(12); N = {}; C = 299792.458; VB, EVB = 53.08, 1.52   # Gaia DR4 velocity of star B
def out(k, v, note=''): N[k] = v if not isinstance(v, (np.floating, np.integer)) else float(v); print(f'{k}: {v}   {note}')
r3 = lambda x, n=3: [round(float(v), n) for v in np.atleast_1d(x)]
# ---------- 1. the light
vis = list(csv.DictReader(open('gaia_visits.csv'))); FAINT = 10**(.4 * (25.6273 - 17.66))   # Gaia DR4 zero point; the darkest level is G 17.66
def star(n): d = [r for r in vis if r['star'] == n and r['clean'] == '1']; return [r['transit_id'] for r in d], np.array([[float(r[k]) for k in ('time_tcb', 'g_flux', 'g_flux_error')] for r in d]).T
def tdb(t): return t - 1.550519768e-8 * (t + 2455197.5 - 2443144.5003725)
ia, (ta, fa, ea) = star('A'); ib, (tb, fb, eb) = star('B'); t = tdb(ta); mag = lambda f: 25.6273 - 2.5 * np.log10(f); m = mag(fa)
def fit(P, k=4, t=t, m=m):
    a = 2 * np.pi * t / P; X = np.column_stack([np.ones(len(t))] + [f(j * a) for j in range(1, k + 1) for f in (np.cos, np.sin)]); r = m - X @ np.linalg.lstsq(X, m, rcond=None)[0]; return (r**2).sum() / ((m - m.mean())**2).sum()
TS = np.genfromtxt('tess.csv', delimiter=',', skip_header=1); tz = TS[:, 1] + 2457000 - 2455197.5; ty = TS[:, 2]
fr = np.arange(6.0, 6.25, 2e-5); P0 = 1 / fr[int(np.argmin([fit(1 / f) for f in fr]))]
def refine(g, *sets):   # sets: times, light, harmonics; each keeps its own shape, only the period is shared
    v = np.array([sum(np.log(fit(p, k, x, y)) * len(x) for x, y, k in sets) for p in g]); i = int(v.argmin()); c = np.polyfit(g[max(i - 3, 0):i + 4] - g[i], v[max(i - 3, 0):i + 4], 2); return g[i] - c[1] / 2 / c[0], 1 / np.sqrt(c[0])
g = P0 + np.linspace(-5e-6, 5e-6, 201); PG, eG = refine(g, (t, m, 4)); PT, eT = refine(g, (tz, ty, 6)); P, eP = refine(P0 + np.linspace(-1.5e-6, 1.5e-6, 121), (t, m, 4), (tz, ty, 6))
out('period_Gaia_days', round(PG, 7), f'+- {eG:.1e}'); out('period_TESS_days', round(PT, 7), f'+- {eT:.1e}'); out('period_days', round(P, 7), f'+- {eP:.1e}'); out('period_hours', round(P * 24, 5)); out('visits', [len(t), len(tb)]); out('years', r3(2010 + np.array([t.min(), t.max()]) / 365.25, 2))
for s in (45, 46, 72):
    k = TS[:, 0] == s; f = np.arange(2, 60, .005); p = abs(np.exp(-2j * np.pi * np.outer(f, tz[k] - tz[k].mean())) @ (ty[k] - ty[k].mean())); f2 = f[p.argmax()]; j = (abs(f - f2 / 2) < .3); out(f'TESS_sector_{s}_strongest_and_half', r3([f2, f[j][p[j].argmax()]], 2), 'cycles a day; half our period and our period')
out('scatter_left_full_and_half_period', r3([fit(P), fit(P / 2)]), 'share of the variance'); s = np.sort(m); out('G_brightest_and_faintest_tenth', r3([s[:9].mean(), s[-9:].mean()])); out('G_extremes', r3([s[0], s[-1]]))
out('star_B_rms_mag', round(float(np.std(mag(fb))), 4))
# ---------- 2. colour of the extra light: each sample of the per-visit spectra against the G flux of the same visit
wl = np.genfromtxt('wavelengths.csv', delimiter=',', skip_header=1); W = np.r_[wl[:, 1], wl[:, 2]]; BP = np.r_[np.ones(61, bool), np.zeros(61, bool)]
use = (BP & (W > 430) & (W < 645)) | (~BP & (W > 640) & (W < 1015)); gA = dict(zip(ia, fa / FAINT))
for i, x in zip(ib, tb):   # visits of star B get the light of star A seconds earlier or later
    j = abs(ta - x).argmin(); gA.update({i: fa[j] / FAINT} if abs(ta[j] - x) < 1e-3 else {})
S = {}
for r in csv.reader(open('gaia_spectra.csv')):
    if r[0] != 'star': S.setdefault((r[0], r[1]), {})[r[2], r[3]] = np.array([float(x) if x else np.nan for x in r[4:]])
def cube(n):
    k = [i for (q, i) in S if q == n and i in gA and len(S[n, i]) == 4]; return np.array([gA[i] for i in k]), *(np.array([np.r_[S[n, i]['bp', w], S[n, i]['rp', w]] for i in k]) for w in ('flux', 'error'))
gx, FA, EA = cube('A'); gy, FB, EB = cube('B')
def line(F, E, x):   # robust straight line for every sample: value at the faint level, rise per doubling of G, errors
    o = np.full((122, 4), np.nan)
    for q in np.where(use)[0]:
        u = np.isfinite(F[:, q]) & np.isfinite(E[:, q]); X = np.column_stack([np.ones(u.sum()), x[u] - 1]); y, s = F[u, q], E[u, q]; w = 1 / s**2
        for _ in range(10): V = np.linalg.inv((X * w[:, None]).T @ X); c = V @ (X.T @ (w * y)); d = (y - X @ c) / s; sc = max(1., 1.4826 * np.median(abs(d - np.median(d)))); w = np.where(abs(d) < 2.5 * sc, 1, 2.5 * sc / np.maximum(abs(d), 1e-9)) / s**2; w[abs(d) > 6 * sc] = 0
        o[q] = [*c, *(np.sqrt(np.diag(V)) * sc)]
    return o
o = line(FA, EA, gx); ratio, eratio = o[:, 1] / o[:, 0], o[:, 3] / o[:, 0]; out('visits_with_spectra', [len(gx), len(gy)])
at = lambda l: int(np.where(use & ~BP if l > 645 else use & BP, abs(W - l), 1e9).argmin())
for l in (450, 550, 586, 610, 681, 697, 760, 860, 950, 1010): i = at(l); out(f'ratio_{l}nm', r3([W[i], ratio[i], eratio[i]], 2), 'wavelength, extra/faint per doubling of G, error')
b = line(FB, EB, gy); rb, erb = b[:, 1] / b[:, 0], b[:, 3] / b[:, 0]; out('star_B_change_per_doubling_of_A', r3([np.nanmedian(rb[use]), np.nanmedian(erb[use]), np.nanmax(abs(rb[use]))]), 'median, typical error, largest')
def misfit(o, extra=None):   # chi2 of extra light = k x faint spectrum (+ anything in extra), best sizes of any sign
    X = np.column_stack([o[use, 0]] + ([] if extra is None else [extra[use]])) / o[use, 3][:, None]; y = o[use, 1] / o[use, 3]; c = np.linalg.lstsq(X, y, rcond=None)[0]; return float(((y - X @ c)**2).sum())
R = FA - (o[:, 0] + o[:, 1] * (gx - 1)[:, None]); fk = []
for _ in range(100): i = rng.permutation(len(gx)); fk.append(misfit(line(o[:, 0] * gx[:, None] + R[i], EA[i], gx)))
out('copy_test_chi2_and_samples', [round(misfit(o), 0), int(use.sum())]); out('copy_test_fakes_median_and_largest', r3([np.median(fk), max(fk)], 0), '100 stand-ins whose extra light is a copy')
planck = lambda T: 1 / (W**4 * (np.exp(1.4388e7 / W / T) - 1)); resp = np.nanmedian(FB, 0) / planck(4900.)   # response: star B taken as a 4,900 K body
hot = min((misfit(o, resp * planck(float(T)) / np.nanmax((resp * planck(float(T)))[use])), T) for T in (2500, 3000, 4000, 5000, 6500, 8000, 10000, 15000, 30000, 60000)); out('copy_plus_black_body_chi2_and_temperature', [round(hot[0], 0), hot[1]])
CC = np.array([[float(x) for x in r[3:]] for r in csv.reader(l for l in open('comparison_curves.csv') if l[0] != '#') if r[0] != 'band']); others = np.full((122, 19), np.nan); others[use] = CC[:, 1::2]; rc = np.full((122, 19), np.nan); rc[use] = CC[:, 0::2]
hump = lambda T: resp * planck(float(T)) / np.nanmax((resp * planck(float(T)))[use]); mix = min((misfit(o, np.column_stack([others[:, j], hump(T)])), j, T) for j in range(19) for T in (2500, 3000, 4000, 5000, 6500, 8000, 10000, 15000, 30000, 60000)); out('copy_plus_other_red_dwarf_plus_black_body_chi2', [round(mix[0], 0), mix[1] + 1, mix[2]], 'best of 190 mixes, sizes of any sign')
red = use & ~BP & (W > 650) & (W < 1000); spread = lambda r, e: np.ptp(np.percentile(r[red], [10, 90])) / np.average(r[red], weights=1 / e[red]**2); out('spread_of_ratio_650_1000nm', round(float(spread(ratio, eratio)), 2)); cs = [float(l.split(',')[5]) for l in open('comparison_stars.csv') if l[0].isdigit()]; out('spread_comparison_stars', [len(cs), min(cs), max(cs)])
def bands(B, wd):   # copy + bands at harmonics 1 to 12 of one field B (million gauss), no negative sizes
    nu = 1e7 / W[use]; X = [o[use, 0]]
    for k in range(1, 13):
        c = k * B * 1e7 / 107100
        if 9400 < c < 24500: X.append(np.exp(-.5 * ((nu - c) / (wd * c))**2) * resp[use])
    X = np.array(X).T / o[use, 3][:, None]; X /= np.abs(X).max(0); return nnls(X, o[use, 1] / o[use, 3])[1]**2
sc_ = {float(B): min(bands(B, wd) for wd in (.03, .04, .05, .06, .08, .1)) for B in np.arange(15, 101, .5)}; k = sorted(sc_); lo = sorted([(round(sc_[b], 0), b) for a_, b, c_ in zip(k[:-2], k[1:-1], k[2:]) if sc_[b] <= min(sc_[a_], sc_[c_])])[:6]; out('copy_plus_bands_of_one_field_chi2_and_MG', [[float(a_), b_] for a_, b_ in lo], 'best fields')
def peaks(o):   # place of the highest (lowest) smoothed sample in each window, sharpened with a parabola through it and its two neighbours
    y = o[:, 1] / resp / W; res = []
    for lo, hi, band, sg in ((560, 610, BP, 1), (660, 738, ~BP, 1), (735, 790, ~BP, -1), (795, 920, ~BP, 1)):
        i = np.where(band & use)[0]; i = i[np.argsort(W[i])]; w, z = W[i], sg * gaussian_filter1d(y[i], .8); k = np.where((w > lo) & (w < hi))[0]; j = k[z[k].argmax()]
        if 0 < j < len(w) - 1 and z[j] > max(z[j - 1], z[j + 1]): c = np.polyfit(w[j - 1:j + 2] - w[j], z[j - 1:j + 2], 2); res.append(w[j] - c[1] / 2 / c[0])
        else: res.append(np.nan)
    return res
pk = peaks(o); bp = np.array([peaks(line(FA[i], EA[i], gx[i])) for i in (rng.integers(0, len(gx), len(gx)) for _ in range(200))]); out('peaks_and_dip_nm', r3(pk, 0), 'two peaks, the dip, the third peak'); out('peaks_and_dip_scatter_nm', r3(1.48 * np.nanmedian(abs(bp - np.nanmedian(bp, 0)), 0), 0)); out('peaks_and_dip_median_and_found_of_200', [r3(np.nanmedian(bp, 0), 0), [int(x) for x in np.isfinite(bp).sum(0)]])
lam = np.array([pk[3], pk[1], pk[0]]); out('field_MG_if_harmonics_4_5_6', r3(107100 / lam / np.array([4, 5, 6]), 1)); out('field_MG_if_harmonics_5_6_7', r3(107100 / lam / np.array([5, 6, 7]), 1))
rg = np.random.default_rng(5); lev = lambda o, lo, hi, b: np.average((o[:, 1] / resp / W)[(k := use & (W > lo) & (W < hi) & (BP == b))], weights=(resp * W / o[:, 3])[k]**2); WN = ((835, 880, 0), (745, 775, 0), (685, 708, 0), (643, 662, 0), (600, 630, 1), (565, 590, 1), (505, 553, 1))
lv = np.array([lev(o, *z) for z in WN]); lb = np.array([[lev(q, *z) for z in WN] for q in (line(FA[i], EA[i], gx[i]) for i in (rg.integers(0, len(gx), len(gx)) for _ in range(400)))]); sig = lambda i, j: (lv[i] - lv[j]) / (lb[:, i] - lb[:, j]).std()
out('added_light_level_855_760_695_652_615_578_530nm', r3(lv / lv[0], 2), '855 nm = 1'); out('steps_in_errors_695_over_760__695_over_652__578_over_530__578_over_615', r3([sig(2, 1), sig(2, 3), sig(5, 6), sig(5, 4)], 1))
# each hump on its own
def top_of_curve():
    a = 2 * np.pi * t / P; X = lambda a: np.column_stack([np.ones(len(a))] + [f(j * a) for j in range(1, 5) for f in (np.cos, np.sin)]); c = np.linalg.lstsq(X(a), m, rcond=None)[0]; g = t.mean() + np.linspace(0, P, 2001); return g[int((X(2 * np.pi * g / P) @ c).argmin())]
idx = {i: k for k, i in enumerate(ia)}; keys = [i for (q, i) in S if q == 'A' and i in gA and len(S['A', i]) == 4]; T0 = top_of_curve(); ph = ((t - T0) / P) % 1; pq = np.array([ph[idx[i]] for i in keys])
out('main_maximum_BJD_TDB', round(T0 + 2455197.5, 4))
for n, h in (('first', (pq < .2) | (pq > .72)), ('second', (pq > .2) & (pq < .72))): k = h | (gx < 1.06); q = line(FA[k], EA[k], gx[k]); out(f'peaks_{n}_hump_nm', r3(peaks(q), 0)); out(f'ratio_{n}_hump_681_760_860', r3([q[at(l), 1] / q[at(l), 0] for l in (681, 760, 860)], 2))
al = np.array([min(((tb - ta[idx[i]]) * 86400 * 59.96), key=abs) for i in keys]); near = np.abs(al) < 5; cut = np.median(np.abs(al[near]))   # offset of B from A along the scan, arcseconds
for n, k in (('B_along_the_scan', near & (np.abs(al) > cut)), ('B_across_the_scan', near & (np.abs(al) <= cut))): q = line(FA[k], EA[k], gx[k]); out(f'peaks_{n}_nm', [int(k.sum()), *r3(peaks(q), 0)]); out(f'ratio_{n}_681_760_860', r3([q[at(l), 1] / q[at(l), 0] for l in (681, 760, 860)] + [q[at(l), 3] / q[at(l), 0] for l in (681, 760, 860)], 2))
with open('colour.csv', 'w') as f:
    f.write('wavelength_nm,faint_spectrum,extra_per_doubling,ratio,ratio_error,star_B_ratio,star_B_error\n')
    for i in sorted(np.where(use)[0], key=lambda i: (not BP[i], W[i])): f.write(f'{W[i]:.1f},{o[i, 0]:.2f},{o[i, 1]:.2f},{ratio[i]:.3f},{eratio[i]:.3f},{rb[i]:.4f},{erb[i]:.4f}\n')
# ---------- 3. velocities of the red dwarf in the two SDSS exposures
D = np.genfromtxt('sdss_exposures.csv', delimiter=',', names=True); w = D['wavelength']; lw = np.log(w); step = np.median(np.diff(lw)); T = {n: D[n] for n in D.dtype.names if n[0] == 'm'}
def spin(y, v):   # turn the star at v km/s
    n = int(np.ceil(v / (step * C))); x = np.arange(-n, n + 1) * step * C / v; k = 1.2 * .667 * np.sqrt(np.clip(1 - x * x, 0, 1)) + .3 * np.pi * np.clip(1 - x * x, 0, 1) * .8; e = np.r_[np.full(n, y[0]), y, np.full(n, y[-1])]; return np.convolve(e, k / k.sum(), 'valid')
REG = [(5900, 6530), (6590, 6860), (6970, 7155), (7345, 7585), (7720, 8125), (8150, 8250), (8350, 8900)]; V = np.arange(-420, 321, 5.)
def scan(f, e, y, lo, hi, kstar=True):   # chi2 against velocity in one region: moved red dwarf with a smooth slope + smooth extra light + light of star B
    k = (w > lo) & (w < hi) & (e > 0); x = 2 * (w[k] - lo) / (hi - lo) - 1; q = []; B = [np.ones(k.sum()), x, x * x] + ([np.interp(lw[k] - VB / C, lw, D['kstar'])] if kstar else [])
    for v in V: z = np.interp(lw[k] - v / C, lw, y); X = np.array([z, z * x, z * x * x] + B).T / e[k][:, None]; q.append((((f[k] / e[k]) - X @ np.linalg.lstsq(X, f[k] / e[k], rcond=None)[0])**2).sum())
    return np.array(q), k.sum() - 6 - kstar
def best(q, n): i = min(max(int(q.argmin()), 1), len(V) - 2); p = np.polyfit(V[i - 1:i + 2], q[i - 1:i + 2], 2); return -p[1] / 2 / p[0], np.sqrt(max(1, q[i] / n) / p[0]), q[i]
res = {}
for v0 in (0, 108):
    for n in T:
        y = T[n] if v0 == 0 else spin(T[n], v0); res[v0, n] = [[scan(D[f'flux{j}'], D[f'error{j}'], y, *r) for r in REG] for j in (1, 2)]
def total(rr, skip=None): u = [r for i, r in enumerate(rr) if i != skip]; return best(sum(r[0] for r in u), sum(r[1] for r in u))
A = np.array([[total(res[108, n][j]) for j in (0, 1)] for n in T]); order = A[:, :, 2].sum(1).argsort(); top = [list(T)[i] for i in order[:3]]
out('velocity_by_template_kms', [r3(A[:, 0, 0], 0), r3(A[:, 1, 0], 0)], 'seven red dwarfs as templates'); v1, v2 = np.median(A[:, 0, 0]), np.median(A[:, 1, 0]); out('velocities_kms', r3([v1, v2], 0)); out('velocity_fit_errors_kms', r3(np.median(A[:, :, 1], 0), 1)); out('velocity_difference_kms', r3([np.median(A[:, 1, 0] - A[:, 0, 0]), *np.ptp(A[:, 1, 0] - A[:, 0, 0]) * np.array([1])], 0), 'median, range over templates')
A0 = np.array([[total(res[0, n][j]) for j in (0, 1)] for n in T]); out('velocities_without_spin_kms', r3(np.median(A0[:, :, 0], 0), 0))
jk = np.array([[np.median([total(res[108, n][j], skip=i)[0] for n in top]) for j in (0, 1)] for i in range(7)]); out('velocities_leaving_one_region_out', [r3([jk[:, j].min(), jk[:, j].max()], 0) for j in (0, 1)]); out('jackknife_error_kms', r3(np.sqrt(6 / 7 * ((jk - jk.mean(0))**2).sum(0)), 0)); dj = jk[:, 1] - jk[:, 0]; out('difference_leaving_one_region_out', r3([dj.min(), dj.max()], 0)); out('difference_jackknife_error', round(float(np.sqrt(6 / 7 * ((dj - dj.mean())**2).sum())), 0))
one = np.array([[np.median([best(*res[108, n][j][i])[0] for n in top]) for j in (0, 1)] for i in range(7)]); out('velocity_region_by_region', [r3(one[:, 0], 0), r3(one[:, 1], 0)])
with open('velocity_scan.csv', 'w') as f:   # misfit against velocity, all regions together, middle of the seven templates
    f.write('velocity_kms,misfit_exposure1,misfit_exposure2\n'); Q = [np.median([sum(r[0] for r in res[108, n][j]) for n in T], 0) for j in (0, 1)]
    for a_, b_, c_ in zip(V, *Q): f.write(f'{a_:.0f},{b_:.1f},{c_:.1f}\n')
tt = []   # templates against each other: the method's own error
for n in T:
    for q in list(T)[:2]:
        if q != n: rr = [scan(T[n], np.full(len(w), .01), T[q], *r, kstar=False) for r in REG]; tt.append(total(rr)[0])
out('templates_against_each_other_rms_kms', round(float(np.sqrt(np.mean(np.square(tt)))), 1), 'true answer 0')
sk = []
for l in (8346.9, 8401.9, 8888.3, 7966.7, 7823.3, 7843.4):   # strong night-sky lines: does the wavelength scale move between the exposures?
    c = []
    for j in (1, 2): k = abs(w - l) < 6; y = D[f'sky{j}'][k] - np.median(D[f'sky{j}'][abs(w - l) < 15]); y = np.clip(y, 0, None)**2; c.append((w[k] * y).sum() / y.sum())
    sk.append((c[1] - c[0]) / l * C)
out('night_sky_lines_shift_between_exposures_kms', r3([np.median(sk), max(np.abs(sk))], 1), 'median, largest of six')
# ---------- 4. the orbit: circle with the period of the light; errors of 10 km/s in each velocity on top of the fit error, 5 km/s in common
n = 100000; dt = (5244777457.0 + 5244778357.13 - 5244776195.0 - 5244777095.11) / 2 / 86400; out('minutes_between_exposures', round(dt * 1440, 1)); a = 2 * np.pi * dt / P; blur = np.sinc(900 / 86400 / P); ef = np.median(A[:, :, 1], 0); z = rng.normal(0, 5, n)
u1, u2 = (rng.normal(v, np.hypot(e, 10), n) + z - rng.normal(VB, 2, n) for v, e in ((v1, ef[0]), (v2, ef[1]))); q = lambda x, k=0: r3(np.percentile(x, [50, 2.5, 97.5]), k)
K_d = abs(u2 - u1) / (2 * np.sin(a / 2)) / blur; K_2 = abs(u2) / blur; K_f = np.sqrt(u1**2 + u2**2 - 2 * u1 * u2 * np.cos(a)) / np.sin(a) / blur
def partner(K, m2, P=P):
    f = 1.036149e-7 * np.asarray(K)**3 * P; lo, hi = np.full(f.shape, 1e-3), np.full(f.shape, 50.)
    for _ in range(50): mid = (lo + hi) / 2; s = mid**3 / (mid + m2)**2 < f; lo, hi = np.where(s, mid, lo), np.where(s, hi, mid)
    return lo
for nm, K in (('change_alone', K_d), ('second_exposure_against_B', K_2), ('both_against_B', K_f)): out(f'K_{nm}_kms', q(K), 'median and 95 % range'); out(f'partner_{nm}_for_0.30_0.35_0.42', [q(partner(K[:20000], m2), 2) for m2 in (.30, .35, .42)], 'suns, edge-on orbit')
rw = np.random.default_rng(7); low = lambda a1, a2: float(np.percentile(partner(abs(rw.normal(a2, np.hypot(ef[1], 10), 20000) - rw.normal(a1, np.hypot(ef[0], 10), 20000)) / (2 * np.sin(a / 2)) / blur, .30), 2.5)); out('lowest_partner_change_alone_first_velocity_-46_-56_-61_-68', r3([low(q_, -177.) for q_ in (-46., -56., -61., -68.)], 2), 'suns, 95 % limits of the four analyses, red dwarf 0.30')
eq = 4 * 1.036149e-7 * P; out('equal_masses_needed_by_change_alone', q(eq * K_d**3, 2), 'below this mass of the red dwarf the partner is the heavier one')
MK = 13.864 + 5 * np.log10(2.988 / 100); mann = lambda x: 10**sum(c * (x - 7.5)**i for i, c in enumerate((-.642, -.208, -8.43e-4, 7.87e-3, 1.42e-4, -2.13e-4))); out('absolute_K_and_mass_if_all_light_is_the_red_dwarf', r3([MK, mann(MK)], 2), 'Mann et al. 2019')
x1 = np.arctan2(u1 * np.sin(a), u2 - u1 * np.cos(a)); BM = np.array([3.938311, 3.952919]) + 2460700 - 2455197.5; front = ((BM[0] - T0) / P - x1 / 2 / np.pi) % 1; out('red_dwarf_in_front_at_phase', q(front, 3), 'counted from the main maximum'); s = np.argsort(ph); out('dark_visits_phase_and_G', [[round(float(ph[i]), 3), round(float(m[i]), 2)] for i in s if .14 < ph[i] < .32])
gr = np.linspace(4.5, 9, 2000); mk = lambda M: float(np.interp(-M, -mann(gr), gr)); out('light_of_an_ordinary_partner_over_the_whole_pair', {str(M): round(float(10**(.4 * (MK - mk(M)))), 2) for M in (.45, .5, .55, .7)}, 'near-infrared K band'); out('light_of_two_ordinary_stars_of_0.30_and_0.34_over_the_whole_pair', round(float(sum(10**(.4 * (MK - mk(M))) for M in (.30, .34))), 2), 'the lowest masses that the velocities allow')
MKB = 13.864 + 5 * np.log10(2.853 / 100); out('the_same_with_the_parallax_of_star_B_0.45_and_0.30+0.34_and_0.30+0.43', [round(float(sum(10**(.4 * (MKB - mk(M))) for M in q_)), 2) for q_ in ((.45,), (.30, .34), (.30, .43))])
sep = np.hypot((168.18719375378734 - 168.1862724012339) * np.cos(np.radians(9.135)), 9.135177504796507 - 9.134997507256742) * 3600; out('distance_to_star_B', r3([sep, sep * 1000 / 2.853], 2), 'arcseconds, astronomical units on the sky'); out('proper_motion_difference_mas_per_year', round(float(np.hypot(-32.690 + 32.426, -7.406 + 8.006)), 2))
# ---------- 5. do the two SDSS exposures show the bands? second = grey x first + light of star B + extra light seen by Gaia
Z = np.genfromtxt('sdss_wide.csv', delimiter=',', names=True); X = Z['wavelength'] / 10; i = np.where(use)[0]; i = i[np.argsort(W[i])]; i = i[~((W[i] > 635) & (W[i] < 655))]; extra, faint = (np.interp(X, W[i], (o[:, c] / resp / W)[i]) for c in (1, 0))
hp = lambda lo, hi: np.array([(np.interp(x, np.r_[np.sort(ph) - 1, np.sort(ph), np.sort(ph) + 1], np.tile(fa[np.argsort(ph)] / FAINT, 3)) - 1) for x in np.linspace(lo, hi, 40)]).mean()
e = [[((x + d * 450 / 86400 - T0) / P) % 1 for d in (-1, 1)] for x in BM]   # middle of the exposures, BJD (TDB) - 2460700
g1, g2 = hp(*e[0]), hp(*e[1]); out('SDSS_phases_after_main_maximum', [r3(x) for x in e]); out('extra_G_light_expected', r3([g1, g2], 2), 'in units of the faint level')
mk_ = np.ones(len(X), bool)
for lo, hi in ((650, 663), (480, 492), (554, 562), (684, 696), (758, 770), (930, 975)): mk_ &= ~((X > lo) & (X < hi))
er = np.hypot(.02 * Z['flux2'], np.hypot(Z['error1'], Z['error2'])); sc = np.median(Z['flux1'] / (faint + g1 * extra)); Y = np.column_stack([Z['flux1'], Z['kstar'], extra * sc]) / er[:, None]; y = Z['flux2'] / er
def lsq(X, y): c = np.linalg.lstsq(X, y, rcond=None)[0]; return c, float(((y - X @ c)**2).sum())
c0, q0 = lsq(Y[mk_][:, :2], y[mk_]); c1, q1 = lsq(Y[mk_], y[mk_]); out('SDSS_band_test_chi2_without_and_with', [round(q0), round(q1), int(mk_.sum())]); out('SDSS_band_size_over_expected', round(float(c1[2] / (g2 - c1[0] * g1)), 2)); out('SDSS_grey_factor', round(float(c1[0]), 2))
json.dump(N, open('numbers.json', 'w'), indent=1, default=lambda x: x.item())
