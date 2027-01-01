"""Recomputes every number of the entry from the attached tables. Needs numpy. Runs offline in a second."""
import csv, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
rd = lambda f: list(csv.DictReader(open(H / f, encoding='utf-8')))
bad = []
def ck(name, got, want, tol):
    ok = abs(got - want) <= tol; bad.append(name) if not ok else None
    print('ok  ' if ok else 'BAD ', name, '%.8g' % got, '(text: %g)' % want)
P0, T0 = 8.964214, 59114.520845          # GBM orbit, used only to count orbits
YR = 365.25 / P0
def fit(R, quad=True, free=None, extra=0., t0=T0):
    """R: (time, error, tag). Returns Pdot/P in 1e-6 per year, error scaled to chi2 = 1, chi2, dof, period at t0, residuals."""
    t = np.array([r[0] for r in R]); s = np.hypot([r[1] for r in R], extra); n = np.round((t - t0) / P0); y = t - t0 - n * P0
    A = [np.ones(len(n)), n / 1e3] + ([.5 * (n / 1e3) ** 2] if quad else []) + ([np.array([float(r[2] == free) for r in R])] if free else [])
    A = np.array(A).T; W = A / s[:, None] ** 2; C = np.linalg.inv(W.T @ A); q = C @ (W.T @ y)
    c = (((y - A @ q) / s) ** 2).sum(); d = len(y) - A.shape[1]; k = max(1, (c / d) ** .5); u = 1e-6 / P0 * YR * 1e6
    return (q[2] * u if quad else 0, C[2, 2] ** .5 * k * u if quad else 0, c, d, P0 + q[1] / 1e3, y - A @ q, q, C[1, 1] ** .5 * k / 1e3)
old = rd('old_epochs.csv'); g = rd('gbm_epochs.csv')
OT = [(float(r['mjd']), float(r['err_d']), 'old') for r in old if r['kind'] == 'T90']
OE = [(float(r['mjd']), float(r['err_d']), 'old') for r in old if r['kind'] == 'eclipse']
GB = [(float(r['used_orbit_t90_mjd']) + float(r['shift_d']), float(r['shift_err_d']), 'gbm') for r in g]
A = OT + GB
# 1. pulse timing
q = fit(A); x = fit(A, extra=.01); f = fit(A, free='gbm'); c = fit(A, quad=False)
ck('pulse: Pdot/P', q[0], -.77, .005); ck('  fitted error', q[1], .05, .005)
ck('  0.01 d added: Pdot/P', x[0], -.79, .005); ck('  adopted error', x[1], .10, .005)
ck('  Pdot (1e-8 d/d)', q[0] * 1e-6 / 365.25 * P0 * 1e8, -1.89, .01); ck('  its error', x[1] * 1e-6 / 365.25 * P0 * 1e8, .24, .01)
ck('  chi2 curved', q[2], 30, .6); ck('  dof', q[3], 13, 0); ck('  chi2 constant', c[2], 493, 1); ck('  dof', c[3], 14, 0)
ck('  sigma with 0.01 d added', abs(x[0] / x[1]), 8.1, .1)
ck('  GBM offset free', f[0], -.79, .005); ck('  that offset (d)', f[6][-1], .012, .001)
d = [fit(A[:i] + A[i + 1:], free=o) for i in range(len(A)) for o in (None, 'gbm')]
ck('  leave one out: lowest sigma', min(abs(a[0] / a[1]) for a in d), 9.5, .1)
ck('  smallest rate', min(abs(a[0]) for a in d), .69, .005); ck('  largest rate', max(abs(a[0]) for a in d), .87, .005)
b = [(a[0], a[1], 'gbm') for a in [(float(r['used_orbit_t90_mjd']) + float(r['shift_old_elements_d']), float(r['shift_err_d'])) for r in g]]
ck('  older orbit shape', fit(OT + b)[0], -.81, .01)
ck('  size of that shift (d)', np.mean([y[0] - z[0] for y, z in zip(b, GB)]), -.020, .001)
s = np.array([.00204 * .41 * (r[0] - T0) / 365.25 for r in GB]); ck('  orbit turning 0.41 deg/yr', fit(OT + [(r[0] + k, r[1], 'gbm') for r, k in zip(GB, s)])[0], -.72, .01)
ck('  old epochs alone', fit(OT)[0], -.32, .01); ck('  error', fit(OT)[1], .21, .01)
ck('  GBM alone', fit(GB)[0], -1.85, .01); ck('  error', fit(GB)[1], .40, .01)
Pa = (48895.2186 - 44278.5466) / 515; ck('period 1980 to 1992', Pa, 8.964412, 1e-6); ck('  error (1e-6 d)', np.hypot(.0036, .0012) / 515 * 1e6, 7, .5)
Pb = (GB[-1][0] - 48895.2186) / round((GB[-1][0] - 48895.2186) / P0); ck('period 1992 to 2025', Pb, 8.964261, 1e-6)
lg = fit(GB, quad=False, t0=58000.0); ck('period 2008 to 2026, GBM', lg[4], 8.964195, 1e-6); ck('  error (1e-6 d)', lg[7] * 1e6, 20, 1)
late = GB[-1][0] - 48895.2186 - Pa * round((GB[-1][0] - 48895.2186) / P0); ck('late 2023-26 (d)', late, -.199, .001); ck('  in hours', late * 24, -4.8, .05)
ck('time scale (million years)', 1 / abs(q[0]), 1.3, .01)
# 2. eclipses
B = [(52974.227 + int(r['cycle_2008_clock']) * 8.964357 + float(r['centre_minus_2008_clock_d']), float(r['err_d']), 'bat') for r in rd('bat_eclipses.csv')]
T = 59114.75; e = fit(OE + B, free='bat', t0=T); ck('eclipses: Pdot/P', e[0], -.81, .01); ck('  error', e[1], .08, .005); ck('  chi2', e[2], 20, .6); ck('  dof', e[3], 18, 0)
e2 = fit([r for r in OE if r[0] != 42449.97] + B, free='bat', t0=T); ck('  without Copernicus', e2[0], -.77, .01); ck('  error', e2[1], .09, .005)
ck('  old eclipses alone', fit(OE, t0=T)[0], .015, .02); ck('  error', fit(OE, t0=T)[1], .37, .01)
def match(curve):
    n = np.array([np.round((r[0] - T) / P0) for r in B]); y = np.array([r[0] - T for r in B]) - curve(n); w = np.array([r[1] for r in B]) ** -2.
    return (w * (y - (w * y).sum() / w.sum()) ** 2).sum()
ck('  BAT against the pulse fit, chi2', match(lambda n: n * (P0 + q[6][1] / 1e3) + .5 * q[6][2] * (n / 1e3) ** 2), 8, .5)
ck('  BAT against the 1980-92 period, chi2', match(lambda n: n * Pa), 185, 3)
o08 = np.array([float(r['centre_minus_2008_clock_d']) for r in rd('bat_eclipses.csv')]); ck('BAT minus 2008 clock, 2024-26 (d)', o08[-1], -.114, .001); ck('  2005-06 (d)', o08[0], -.034, .001)
# 2b. second set of old epochs (each observation used once), RXTE/ASM and BAT eclipses with another method, one change of period, motion of the system
LO = [(float(r['mjd']), float(r['err_d']), 'old') for r in rd('local_epochs.csv')] + OT[-2:]
h = fit(LO + GB); ck('separate old epochs: Pdot/P', h[0], -.77, .005); ck('  error', h[1], .05, .005); ck('  chi2', h[2], 33, .6); ck('  dof', h[3], 16, 0)
X = [(float(r['mid_eclipse_mjd']), float(r['err_d']), r['set']) for r in rd('asm_bat_eclipses.csv')]
h = fit(X, free='BAT', t0=T); ck('ASM and BAT eclipses alone: Pdot/P', h[0], -1.1, .05); ck('  error', h[1], .26, .01); ck('  chi2', h[2], 12, .6); ck('  dof', h[3], 15, 0)
t = np.array([r[0] for r in X]); s = np.array([r[1] for r in X]); n = np.round((t - T) / P0); M = np.c_[np.ones(len(n)), n / 1e3, [r[2] == 'BAT' for r in X]]; y = t - T - n * P0
ck('  chi2 constant', (((y - M @ np.linalg.lstsq(M / s[:, None], y / s, rcond=None)[0]) / s) ** 2).sum(), 29, .6)
t = np.array([r[0] for r in A]); s = np.hypot([r[1] for r in A], .01); n = np.round((t - T0) / P0); y = t - T0 - n * P0
def broken(k):
    M = np.c_[np.ones(len(n)), n / 1e3, np.maximum(0, n - k) / 1e3]; return (((y - M @ np.linalg.lstsq(M / s[:, None], y / s, rcond=None)[0]) / s) ** 2).sum()
ck('one change of period, 0.01 d added: chi2', min(broken(k) for k in range(-1600, 0, 5)), 11, .6); ck('  parabola', x[2], 12, .6)
ac = abs(q[0]) * 1e-6 * 299792.458; ck('acceleration needed (km/s per year)', ac, .23, .005); ck('  over 30 years (km/s)', ac * 30, 7, .2)
ck('  the same across the sky in 12.5 yr at 2.0 kpc (mas/yr)', ac * 12.5 / 4.74 / 2.0, .30, .01); ck('  seen, Gaia minus Hipparcos-Gaia (mas/yr)', np.hypot(-4.822 + 4.855, 9.282 - 9.286), .03, .005)
# 3. controls
F = rd('false_periods.csv'); r = np.array([float(a['shift_d']) / float(a['shift_err_d']) for a in F]); ck('false periods: number', len(F) / 6, 55, 0); ck('  scatter over error', (r ** 2).mean() ** .5, 1.0, .1)
O = rd('control_oao1657.csv'); PO = 10.4472921; n = np.array([float(a['cycle']) for a in O]); y = np.array([float(a['shift_d']) for a in O]); w = np.array([float(a['shift_err_d']) for a in O])
M = np.c_[np.ones(6), (n - 540) / 100, .5 * (n / 100) ** 2]; C = np.linalg.inv((M / w[:, None] ** 2).T @ M); z = C @ ((M / w[:, None] ** 2).T @ y)
ck('control OAO 1657-415: Pdot (1e-8 d/d)', -9.74 + z[2] * 1e-4 / PO * 1e8, -11.0, .1); ck('  error', C[2, 2] ** .5 * 1e-4 / PO * 1e8, 3.8, .1)
# 4. chart
rows = [['year', 'pulses', 'error', 'eclipses', 'curve', 'constant']]; t1 = 48895.2186
base = lambda t: t - t1 - Pa * np.round((t - t1) / P0); yy = lambda t: 2000 + (t - 51544.5) / 365.25
mod = lambda t: (lambda n: T0 + q[6][0] + n * (P0 + q[6][1] / 1e3) + .5 * q[6][2] * (n / 1e3) ** 2)(np.round((t - T0) / P0))
off = np.average([r[0] - mod(r[0] - .22) for r in B], weights=[r[1] ** -2 for r in B])
for r in A:
    if r[1] < .05: rows.append(['%.2f' % yy(r[0]), '%.4f' % base(r[0]), '%.4f' % r[1], '', '%.4f' % base(mod(r[0])), 0])
for r in B: rows.append(['%.2f' % yy(r[0]), '', '', '%.4f' % base(r[0] - off), '%.4f' % base(mod(r[0] - .22)), 0])
for t in np.arange(43000, 61500, 900.): rows.append(['%.2f' % yy(t), '', '', '', '%.4f' % base(mod(t)), 0])
rows[1:] = sorted(rows[1:], key=lambda a: float(a[0]))
ck('offset of BAT centres from T90 (d)', off, .224, .001)
new = '\n'.join(','.join(map(str, a)) for a in rows) + '\n'
if '--write' in sys.argv: (H / 'chart.csv').write_text(new, encoding='utf-8', newline='\n')
if (H / 'chart.csv').read_text(encoding='utf-8') != new: bad.append('chart.csv')
print('FAILED: ' + ', '.join(bad) if bad else 'ALL OK'); sys.exit(bool(bad))
