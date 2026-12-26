"""Recomputes the numbers on the page from the tables in this folder. Run: uv run --with numpy,scipy python check.py"""
import csv, os, numpy as np
from scipy.ndimage import gaussian_filter1d
os.chdir(os.path.dirname(os.path.abspath(__file__))); c = 299792.458
def table(f): r = list(csv.DictReader(open(f))); return {k: np.array([x[k] for x in r]) for k in r[0]}
def num(a): return np.array([float(x) if x else np.nan for x in a])

print('1. LINE STRENGTHS (angstroms) and C2 band (magnitudes)')
LINE = dict(Ba4554=4555.31, Ba4934=4935.45, Ba6142=6143.41, Ba6497=6498.69)      # vacuum wavelengths
def line(w, f, l0, hw=3.5, s=(6, 16)):
    a = (w > l0 - s[1]) & (w < l0 - s[0]); b = (w > l0 + s[0]) & (w < l0 + s[1]); ya, yb = np.percentile(f[a], 70), np.percentile(f[b], 70)
    cont = ya + (yb - ya) * (w - w[a].mean()) / (w[b].mean() - w[a].mean()); g = np.linspace(l0 - hw, l0 + hw, 141); y = 1 - np.interp(g, w, f / cont); return ((y[1:] + y[:-1]) / 2 * np.diff(g)).sum()
def c2(w, f): m = lambda a, b: np.median(f[(w > a) & (w < b)]); return -2.5 * np.log10(m(4680, 4737) / m(4745, 4790))
s = table('spectra.csv'); S = {}
for y in ('2012', '2019'):
    k = s['year'] == y; S[y] = [num(s[q][k]) for q in ('wavelength', 'flux', 'ivar')]; w = S[y][0] / (1 + float(s['shift_kms'][k][0]) / c)
    print(' this star', y, ', '.join('%s %.2f' % (n, line(w, S[y][1], l)) for n, l in LINE.items()), ', C2 %.2f' % c2(w, S[y][1]))
t = table('indices.csv'); X = {k: num(t[k]) for k in ('Ba4554', 'Ba4934', 'Ba6142', 'Ba6497', 'C2_4737', 'snr_g')}; ty = t['type']; me = ty == 'this star'
strong = (ty == 'C-R') & (X['C2_4737'] > .4) & (X['snr_g'] > 50); good = ~me
print(' comparison stars, all with S/N over 20:', good.sum(), '| normal giants', (ty == 'giant').sum(), '| C-R with C2 stronger than this star and S/N over 50:', strong.sum(), X['C2_4737'][strong])
for n in LINE:
    x = X[n]; g = x[ty == 'giant']; r = x[(ty == 'C-R') & good]; print(' %s this star %s | normal giants %.2f to %.2f, median %.2f | C-R median %.2f, largest %.2f | strong-C2 C-R %s | C-H median %.2f, Ba median %.2f' % (n, x[me], g.min(), g.max(), np.median(g), np.median(r), r.max(), x[strong], np.median(x[ty == 'C-H']), np.median(x[ty == 'Ba'])))
for l2 in (.23, .25):
    print(' if only star B (%.0f %% of the blue light) had it, its own Ba 4554 strength would be %.1f; largest among the comparison stars %.2f' % (100 * l2, (X['Ba4554'][me].mean() - (1 - l2) * np.median(X['Ba4554'][ty == 'giant'])) / l2, X['Ba4554'][good].max()))

cj = np.char.startswith(ty, 'C-J'); lo = [X[n][me].min() for n in ('Ba4934', 'Ba6142', 'Ba4554')]
print(' C-J stars (rich in carbon-13): %d; as strong as the weaker of our two spectra in 4934: %d, in 6142: %d, in all three lines: %d' % (cj.sum(), (cj & (X['Ba4934'] >= lo[0])).sum(), (cj & (X['Ba6142'] >= lo[1])).sum(), (cj & (X['Ba4934'] >= lo[0]) & (X['Ba6142'] >= lo[1]) & (X['Ba4554'] >= lo[2])).sum()))
def c13(w, f): m = lambda a, b: np.median(f[(w > a) & (w < b)]); q = m(4760, 4775); return (1 - m(4743.5, 4747) / q) / (1 - m(4734.5, 4738) / q)
r13, r0 = num(t['C13_ratio']), np.random.default_rng(0); near = (X['C2_4737'] > .25) & (X['C2_4737'] < .5)
for y in ('2012', '2019'): w = S[y][0] / (1 + float(s['shift_kms'][s['year'] == y][0]) / c); print(' carbon-13 band head relative to the normal one,', y, ': %.2f +- %.2f' % (c13(w, S[y][1]), np.std([c13(w, S[y][1] + r0.normal(size=len(w)) / np.sqrt(np.maximum(S[y][2], 1e-9))) for _ in range(200)])))
print(' same ratio for stars of similar C2 strength (0.25 to 0.5): C-J', np.sort(r13[near & cj]), '| C-H median %.2f of %d' % (np.median(r13[near & (ty == 'C-H')]), (near & (ty == 'C-H')).sum()), '| all C-J between 0.25 and 1.2:', np.sort(r13[cj & (X['C2_4737'] < 1.2) & np.isfinite(r13)]))
print(' CN band: this star', num(t['CN7900'])[me], '| the C-J(N) star of the same C2 strength, J054005:', num(t['CN7900'])[t['name'] == 'J054005.70+541915.8'])

print('2. ORBIT')
P, T0, e, om = 390.04, 58492.93, .574, np.radians(162.6)      # period, middle of the deep eclipse (MJD), shape: from the eclipse fits
def ecc(M):
    E = M + e * np.sin(M)
    for _ in range(60): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return E
n0 = -np.pi / 2 - om; E0 = 2 * np.arctan(np.sqrt((1 - e) / (1 + e)) * np.tan(n0 / 2)); Tp = T0 - P * (E0 - e * np.sin(E0)) / 2 / np.pi
anom = lambda t: ecc(2 * np.pi * (((t - Tp) / P + .5) % 1 - .5)); nu = lambda t: 2 * np.arctan2(np.sqrt(1 + e) * np.sin(anom(t) / 2), np.sqrt(1 - e) * np.cos(anom(t) / 2))
g = [np.cos(nu(np.array([x]))[0] + om) + e * np.cos(om) for x in (56291.65, 58488.61)]; print(' between the two LAMOST spectra star A moves %.0f to %.0f km/s, star B %+.0f to %+.0f (its own speed 12 to 30 km/s)' % (23.6 * (g[1] - g[0]), 24.5 * (g[1] - g[0]), -12 * (g[1] - g[0]), -30 * (g[1] - g[0])))

print('3. HOW THE BANDS MOVE between 2012 and 2019 (km/s)')
def shift(w1, f1, w2, f2, a, b):
    L = np.arange(np.log(a), np.log(b), 10 / c); nrm = lambda f: f / gaussian_filter1d(f, 60) - 1; A, B = np.interp(L, np.log(w1), nrm(f1)), np.interp(L, np.log(w2), nrm(f2)); A, B = A - A.mean(), B - B.mean(); m = 40
    q = np.array([(A[m:-m] * np.roll(B, -k)[m:-m]).sum() for k in range(-m, m + 1)]); i = min(max(q.argmax(), 1), 2 * m - 1); p = np.polyfit([-1, 0, 1], q[i - 1:i + 2], 2); return (i - m - p[1] / 2 / p[0]) * 10
rng = np.random.default_rng(1); noisy = lambda q: q[1] + rng.normal(size=len(q[1])) / np.sqrt(np.maximum(q[2], 1e-9))
for n, a, b in (('C2 near 4700', 4600, 4740), ('C2 near 5100', 5050, 5168), ('C2 near 5600', 5540, 5640), ('CN near 7950', 7870, 8080), ('CN near 8150', 8085, 8200)):
    A, B = S['2012'], S['2019']; v = [shift(A[0], noisy(A), B[0], noisy(B), a, b) for _ in range(100)]; print(' %-13s %.0f +- %.0f' % (n, shift(A[0], A[1], B[0], B[1], a, b), np.std(v)))
for n, a, b in (('barium 4,554', 4540, 4570), ('barium 4,934', 4924, 4947)):      # narrow windows, so mostly the line itself; 6,142 is too noisy to say (its result changes sign with the window)
    A, B = S['2012'], S['2019']; v = [shift(A[0], noisy(A), B[0], noisy(B), a, b) for _ in range(300)]; print(' %-13s %.0f +- %.0f' % (n, shift(A[0], A[1], B[0], B[1], a, b), np.std(v)))

print('4. ECLIPSES')
b = table('brightness.csv'); src, mjd, y = b['source'], num(b['mjd']), num(b['rel_flux']); T2 = 59208.6
dd, ds = (mjd - T0 + P / 2) % P - P / 2, (mjd - T2 + P / 2) % P - P / 2; off = (abs(dd) > 6) & (abs(ds) > 6)
for n in ('Gaia G', 'Gaia BP', 'Gaia RP'):
    k = src == n; m = np.median(y[k & off]); sd = 1.4826 * np.median(abs(y[k & off] / m - 1)); print(' %s: light lost with star B hidden %s %%, scatter of other visits %.2f %%' % (n, np.round(100 * (1 - y[k & (abs(dd) < 1)] / m), 2), 100 * sd))
k = np.char.startswith(src, 'ASAS'); 
for n, x, T_ in (('deep', dd, T0), ('shallow', ds, T2)):
    i = k & (abs(x) < 2); cy = np.round((mjd[i] - T_) / P); print(' ASAS-SN,', n, 'eclipse seen in', len(set(cy)), 'cycles; light lost per cycle (%):', [int(round(100 * (1 - np.median(y[i][cy == q])))) for q in sorted(set(cy))])
m = table('model.csv'); mt, mg = num(m['mjd']), num(m['g']); o = np.argsort(mt); T3 = T2 - P; near = lambda x, C: np.interp(x + C, mt[o], mg[o])      # the model was fitted to ZTF, Gaia and TESS, not to ASAS-SN
kg = src == 'ASAS-SN g'; r = np.r_[[y[i] - (1 - .937 * (1 - near(dd[i], T0))) for i in np.where(kg & (abs(dd) < 4))[0]], [y[i] - (1 - .937 * (1 - near(ds[i], T3))) for i in np.where(kg & (abs(ds) < 3))[0]]]
print(' ASAS-SN g nights in eclipse minus the model (neighbour light 6.3 %%): %d nights, median %+.1f %%, typical %.1f %%, largest %.1f %%; nights outside eclipse scatter by %.1f %%' % (len(r), 100 * np.median(r), 148.26 * np.median(abs(r)), 100 * abs(r).max(), 148.26 * np.median(abs(y[kg & off] - 1))))
print(' ASAS-SN nights outside both eclipses:', (k & off).sum(), 'of which more than 10 % faint:', (k & off & (y < .9)).sum())
bad = [n for n in range(2, 81) if not any((k & off & (abs((mjd - T0 - j * P / n + P / 2) % P - P / 2) < 1) & (y > .95)).any() for j in range(1, n))]; print(' whole fractions of the period (1/2 to 1/80) that ASAS-SN cannot exclude:', bad or 'none')

print('5. MOVEMENT OF THE LIGHT CENTRE (Gaia, one position per visit)')
d = table('positions.csv'); t, th, pf, pos, err = [num(d[q]) for q in ('mjd', 'scan_angle_deg', 'parallax_factor', 'position_mas', 'error_mas')]; th = np.radians(th); E = anom(t); Xo, Yo = np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E); si, co = np.sin(th), np.cos(th); yr = (t - 57936.375) / 365.25
base = np.c_[pf, si, co, si * yr, co * yr]; full = np.c_[base, si * Yo, co * Yo, si * Xo, co * Xo]
def fit(A, pos):
    j = .02
    for _ in range(60):
        W = 1 / np.hypot(err, j); p = np.linalg.lstsq(A * W[:, None], pos * W, rcond=None)[0]; r = pos - A @ p; q = ((r * W) ** 2).sum() / (len(pos) - A.shape[1]); j = max(j * np.clip(np.sqrt(q), .5, 2), .002)
    return p, r
def size(p): G, F, B, A = p[5:9]; u, v = (A * A + B * B + F * F + G * G) / 2, A * G - B * F; return np.sqrt(u + np.sqrt(max(u * u - v * v, 0)))
p, r = fit(full, pos); q = [fit(full, full @ p + rng.permutation(r)) [0] for _ in range(200)]
print(' %d visits: orbit of the light centre %.3f +- %.3f mas, parallax %.3f +- %.3f mas; scatter %.3f mas (without an orbit %.3f)' % (len(t), size(p), np.std([size(x) for x in q]), p[0], np.std([x[0] for x in q]), r.std(), fit(base, pos)[1].std()))
f = [K * 86400 * P * np.sqrt(1 - e * e) / 2 / np.pi / np.sin(np.radians(88)) / 1.495979e8 * plx for K, plx in ((21.9, .454), (23.6, .454), (24.5, .470))]; a, _ = fit(np.c_[full, si * yr ** 2 / 2, co * yr ** 2 / 2], pos); q = np.array([fit(np.c_[full, si * yr ** 2 / 2, co * yr ** 2 / 2], full @ p + rng.permutation(r))[0][9:11] for _ in range(200)])
print(' extra curve in the path of the pair (pull of a third star): %.3f +- %.3f and %.3f +- %.3f mas per year squared' % (a[9], q[:, 0].std(), a[10], q[:, 1].std()))
print(' a dark partner would give %.2f to %.2f mas (star A at 23.6 to 24.5 km/s, parallax 0.454 to 0.470 mas), or %.2f with the 21.9 km/s found when star B is ignored, which is too low' % (f[1], f[2], f[0]))

print('6. LIGHT OUTPUT')
for plx in (.437, .454, .470, .498): print(' parallax %.3f mas: both stars together %.0f Suns (2MASS Ks 9.10, extinction 0.10, bolometric correction 2.35 assumed)' % (plx, 10 ** (-.4 * (9.10 - .10 - 5 * np.log10(100 / plx) + 2.35 - 4.74))))

print("7. HOW MUCH HANGS ON STAR B'S POORLY KNOWN SPEED (temperature of A 4550 K assumed)")
for kb in (12, 17.3, 20.4, 24, 26, 30):
    k = 23.6 + kb; f_ = np.sqrt(1 - e * e); si_ = np.sin(np.radians(88)); a_ = k * P * 86400 * f_ / 2 / np.pi / si_ / 695700; Mt = 1.0361e-7 * k ** 3 * P * f_ ** 3 / si_ ** 3
    print(' B at %4.1f km/s: masses A %.2f, B %.2f; radii A %.1f, B %.1f; light of A %.0f Suns' % (kb, Mt * kb / k, Mt * 23.6 / k, .052 * a_, .0218 * a_, (.052 * a_) ** 2 * (4550 / 5772) ** 4))

print('8. COULD A WRONG BRIGHTNESS FOR STAR A REMOVE THE PUZZLE?')
rng = np.random.default_rng(3); n = 200000; plx = rng.normal(.470, .028, n) + rng.uniform(0, .045, n)      # Gaia orbit solution; zero point between 0 and 0.045 mas
LA = 10 ** (-.4 * (rng.normal(9.097, .02, n) - rng.uniform(0, .35, n) - 5 * np.log10(100 / plx) + rng.uniform(2.1, 2.7, n) - 4.74)) * rng.uniform(.78, .86, n)      # Ks, extinction 0 to 0.35, bolometric correction 2.1 to 2.7, star A gives 78 to 86 % of the Ks light
print(' from distance and 2MASS Ks, with wide assumptions: star A %.0f Suns, 95 %% between %.0f and %.0f' % (np.median(LA), *np.percentile(LA, [2.5, 97.5])))
for L_ in (1000, 1700):
    print(' at %d Suns it would be %.1f times farther than Gaia measures (parallax %.2f mas, not 0.470 +- 0.028)' % (L_, np.sqrt(L_ / np.median(LA)), .470 * np.sqrt(np.median(LA) / L_)))
    for T in (4000, 4550, 5000):
        r_ = np.sqrt(L_) * (5772 / T) ** 2; a_ = r_ / .052; print('   at %d K: radius %.0f Suns; that is 5.2 %% of the orbit, so the orbit is %.0f Suns wide and Kepler asks for %.0f Suns of mass in the pair' % (T, r_, a_, (a_ / 215.03) ** 3 / (P / 365.25) ** 2))
