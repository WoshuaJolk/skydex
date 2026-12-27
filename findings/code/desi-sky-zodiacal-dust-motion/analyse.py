"""The numbers on the page, from the tables in this folder (README.md names the two that are not here).   uv run --with numpy python analyse.py
Speeds in km/s, positive = moving away. Sun angle = ecliptic longitude of the field minus that of the Sun: positive on the evening side, negative on the morning side."""
import csv, numpy as np
C = 299792.458
GRID = np.arange(3800., 5720., .4)
PLANE = [(90, 120, 0, 10), (120, 140, 0, 10), (140, 160, 0, 10)]
HIGH = [(90, 140, 0, 10), (90, 140, 10, 20), (90, 140, 20, 30), (90, 140, 30, 45)]
CELLS = PLANE + HIGH
# strong night-sky lines, left out (vacuum Angstrom)
BAD = [(5185, 5215), (5452, 5472), (5566, 5592), (4344, 4375), (4040, 4054), (5672, 5698), (4852, 4872), (4951, 4969), (4999, 5017), (4332, 4346), (4095, 4109), (3905, 3922), (3961, 3976)]
OK = (GRID > 3830) & (GRID < 5680)
for a, b in BAD: OK &= (GRID < a - 2) | (GRID > b + 2)

def fine(y, width=5., smooth=0.):
    """take off a running mean (Gaussian, sigma 'width' in Angstrom), which removes the broad bands of the night glow and leaves narrow lines; optional extra smoothing"""
    def mean(y, s): j = np.arange(-int(4*s/.4), int(4*s/.4) + 1); k = np.exp(-.5*(j*.4/s)**2); return np.convolve(np.where(OK, y, 0), k, 'same')/np.maximum(np.convolve(OK*1., k, 'same'), 1e-9)
    if smooth: y = mean(y, smooth)
    return y - mean(y, width) if width else y

def half_shift(evening, morning, sun, dsun, use=OK, width=5., smooth=0.):
    """half the Doppler shift between two average spectra: their difference compared with the change that 1 km/s makes in the solar spectrum"""
    evening, morning, sun, dsun = (fine(y, width, smooth) for y in (evening, morning, sun, dsun))
    x = (GRID - 4750)/1000; one = np.ones(len(GRID))
    f = np.linalg.lstsq(np.c_[sun, dsun, one, x][use], ((evening + morning)/2)[use], rcond=None)[0][0]          # share of sunlight in the sky
    return np.linalg.lstsq(np.c_[f*dsun, sun, one, x][use], (evening - morning)[use], rcond=None)[0][0]/2

def table(name):
    with open(name) as f: r = list(csv.reader(f))
    return {k: np.array([float(x) if x else np.nan for x in c]) for k, c in zip(r[0], zip(*r[1:]))}

def fit(A, y, night, n=200, clip=4):
    """least squares with outliers beyond 4 sigma left out; errors from drawing whole nights again"""
    k = np.isfinite(y)
    for _ in range(6): c = np.linalg.lstsq(A[k], y[k], rcond=None)[0]; q = y - A@c; k = np.isfinite(q) & (abs(q) < clip*1.4826*np.median(abs(q[k])))
    J = np.where(k)[0]; u, inv = np.unique(night[J], return_inverse=True); by = [J[inv == i] for i in range(len(u))]; g = np.random.default_rng(1)
    return c, np.std([np.linalg.lstsq(A[j], y[j], rcond=None)[0] for j in (np.concatenate([by[i] for i in g.integers(0, len(u), len(u))]) for _ in range(n))], 0), k.sum()

if __name__ == '__main__':
    d, S, S2, E, W, P, M, D, F = (table(f + '.csv') for f in ('exposures', 'stacks_plane', 'stacks_high', 'stack_errors', 'wham', 'spectrographs', 'moonlit', 'disc_models', 'planted')); S.update(S2)
    dl, be, night = d['dlon'], d['beta'], d['night']; ad, ab = abs(dl), abs(be); ev = dl > 0; r = np.radians; fits = ('fit1', 'fit2', 'fit3')
    use = np.isfinite(d['fit1']); assert np.allclose(S['wavelength'], GRID)
    print(f"Exposures: {use.sum()} on {len(np.unique(night[use]))} nights, {int(night[use].min())} to {int(night[use].max())}, {d['exptime'][use].sum()/3600:.0f} hours; fit3 uses {np.isfinite(d['fit3'][use]).sum()}")
    print('\nEVENING MINUS MORNING (km/s)   averages | three fitting programs | source at rest | WHAM 2004 | disc models thin, medium, thick')
    err = {tuple(int(E[k][i]) for k in ('sun_angle_from', 'sun_angle_to', 'height_from', 'height_to')): (E['error_kms'][i], int(E['n_evening'][i]), int(E['n_morning'][i])) for i in range(len(E['error_kms']))}
    for c in CELLS:
        a, b, lo, hi = c; q = use & (ad >= a) & (ad < b) & (ab >= lo) & (ab < hi); e, m = q & ev, q & ~ev; key = '%d_%d_%d_%d' % c
        v = 2*half_shift(S['evening_' + key], S['morning_' + key], S['sun'], S['sun_change_per_1000kms']/1000); diff = lambda y, f=np.nanmedian: f(y[e]) - f(y[m]); assert (e.sum(), m.sum()) == err[c][1:]
        w = (abs(W['dlon']) >= a) & (abs(W['dlon']) < b) & (W['beta'] < 5); we, wm = W['V'][w & (W['dlon'] > 0)], W['V'][w & (W['dlon'] < 0)]
        rest = diff(d['at_rest'], np.mean); f = [diff(d[k]) for k in fits]
        mod = [float(D[k][(D['sun_angle_from'] == a) & (D['sun_angle_to'] == b) & (D['height_from'] == lo)][0]) for k in ('thin', 'medium', 'thick')]
        print(f'  Sun angle {a}-{b}, {lo}-{hi} deg from the plane ({e.sum()}+{m.sum()}): {v:.1f} +- {err[c][0]:.1f} | ' + ' '.join('%.1f' % x for x in f) + f' | {rest:.0f} | ' + (f'{we.mean() - wm.mean():.1f} ({len(we)}+{len(wm)})' if lo == 0 else '-') + ' | ' + ' '.join('%.0f' % x for x in mod) + f'   shift over rest: {min(f + [v])/rest:.2f}-{max(f + [v])/rest:.2f}')
    q = use & (ad >= 90) & (ad < 120) & (ab < 10); rest = np.mean(d['at_rest'][q & ev]) - np.mean(d['at_rest'][q & ~ev]); print('\nSun angle 90-120, near the plane, with the starlight share found by starlight.py taken out:')
    for k, shares in (('fit1', (.07, .17)), ('fit2', (.06, .16)), ('fit3', (.04, .09))): v = np.nanmedian(d[k][q & ev]) - np.nanmedian(d[k][q & ~ev]); print(f'  {k}: ' + ', '.join(f'{100*s:.0f} % leaves {(v - s*rest)/(1 - s):.0f}' for s in shares))
    gx, gy, gz = np.cos(r(d['gal_b']))*np.cos(r(d['gal_l'])), np.cos(r(d['gal_b']))*np.sin(r(d['gal_l'])), np.sin(r(d['gal_b']))
    print('\nStars, evening minus morning, when the Sun\'s own motion among them is added (lag 0, 12, 35 km/s):')
    for a, b, lo, hi in CELLS:
        q = use & (ad >= a) & (ad < b) & (ab >= lo) & (ab < hi); o = [np.mean(x[q & ev]) - np.mean(x[q & ~ev]) for x in (d['at_rest'], d['at_rest'] - 11*gx - 12*gy - 7*gz, d['at_rest'] - 11*gx - 35*gy - 7*gz)]; print(f'  Sun angle {a}-{b}, height {lo}-{hi}: ' + ' '.join('%.0f' % x for x in o))
    print('\nThe averages in four wavelength parts, within 10 deg of the plane, evening minus morning:')
    for a, b, lo, hi in PLANE:
        key = '%d_%d_%d_%d' % (a, b, lo, hi); parts = [OK] + [OK & (GRID >= x) & (GRID < y) for x, y in ((3830, 4300), (4300, 4750), (4750, 5200), (5200, 5680))]
        o = [[2*half_shift(S['evening_' + key], S['morning_' + key], S['sun'], S['sun_change_per_1000kms']/1000, w, width) for w in parts] for width in (5., 0.)]
        print(f'  Sun angle {a}-{b}, blue to red: ' + ' '.join('%.1f' % x for x in o[0][1:]) + f'   with the broad bands of the night glow left in: all {o[1][0]:.1f}, parts ' + ' '.join('%.1f' % x for x in o[1][1:]))
    e, m, x = (fine(y) for y in (S['evening_90_120_0_10'], S['morning_90_120_0_10'], S['sun_change_per_1000kms'])); w = OK & (GRID > 4438) & (GRID < 4562)
    print(f'\nTop panel of the figure: correlation of evening minus morning with the pattern of a shift {np.corrcoef((e - m)[w], x[w])[0, 1]:.2f} in the part drawn, {np.corrcoef((e - m)[OK], x[OK])[0, 1]:.2f} over the whole range')
    print('\nAll versions of the averages: running mean of 5 (used above), 3, 8, 15 Angstrom taken off, or none; each without and with 0.8 and 1.2 Angstrom of extra smoothing')
    for c in CELLS:
        key = '%d_%d_%d_%d' % c; o = [2*half_shift(S['evening_' + key], S['morning_' + key], S['sun'], S['sun_change_per_1000kms']/1000, OK, w, x) for w in (5., 3., 8., 15., 0.) for x in (0., .8, 1.2)]
        print('  Sun angle %d-%d, height %d-%d: ' % c + ' '.join('%.1f' % x for x in o) + f'   lowest {min(o):.1f}, highest {max(o):.1f}')
    print('\nMade-up spectra with a known evening-minus-morning shift through the same averaging, within 10 deg of the plane:')
    for a, p, v in zip(F['sun_angle_from'], F['planted'], F['returned']): print(f'  Sun angle from {a:.0f}: planted {p:.0f}, returned {v:.1f}')
    print('\nTen spectrographs one by one (fit3), evening minus morning within 10 deg of the plane:')
    for a, b in ((90, 120), (120, 140), (140, 160)): x = P['evening_minus_morning'][P['sun_angle_from'] == a]; print(f'  Sun angle {a}-{b}: {x.min():.1f} to {x.max():.1f}')
    s = np.sin(r(dl))*np.cos(r(be)); one = np.ones(len(s)); print('\nHeight of the sine curve over the whole sky, and the largest of 1,000 trials in which nights swap their pointings')
    J = [np.where(night == n)[0] for n in np.unique(night)]; g = np.random.default_rng(5)
    for k in fits:
        c, e, n = fit(np.c_[one, s], d[k], night); ok = np.isfinite(d[k]); top = 0
        for _ in range(1000):
            p = g.permutation(len(J)); x = np.empty(len(s))
            for i, j in enumerate(p): x[J[i]] = s[np.resize(J[j], len(J[i]))]
            top = max(top, abs(np.linalg.lstsq(np.c_[one, x][ok], d[k][ok], rcond=None)[0][1]))
        print(f'  {k}: {c[1]:.1f} +- {e[1]:.1f}; trials at most {top:.1f}')
    x = np.sin(r(M['dlon']))*np.cos(r(M['beta'])); c, e, n = fit(np.c_[np.ones(len(x)), x], M['v_minus_moon'], M['night']); print(f"  moonlit control, {len(x)} exposures on {len(np.unique(M['night']))} nights, Moon's own speed taken off: {c[1]:.1f} +- {e[1]:.1f}")
    L = r(d['sunlon'] - 180); q = (ad > 150) & (ab < 30); print('\nOpposite the Sun: change through the year')
    for k in fits: c, e, n = fit(np.c_[one, s, np.sin(r(be)), np.cos(L), np.sin(L)][q], d[k][q], night[q]); print(f'  {k}: {np.hypot(c[3], c[4]):.1f} km/s, most red at Earth longitude {np.degrees(np.arctan2(c[4], c[3])) % 360:.0f} deg ({n} exposures)')
    for V in (12., 35.): c, e, n = fit(np.c_[one, s, np.sin(r(be)), np.cos(L), np.sin(L)][q], (d['at_rest'] - 11*gx - V*gy - 7*gz)[q], night[q], 20); print(f'  starlight alone would give {np.hypot(c[3], c[4]):.0f} km/s, most red at {np.degrees(np.arctan2(c[4], c[3])) % 360:.0f} deg, if the stars lag the Sun by {V:.0f} km/s')
