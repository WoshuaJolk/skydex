"""Average the evening-side and the morning-side sky spectra in cells of Sun angle and height above the planets' plane; writes stacks_plane.csv, stacks_high.csv, stack_errors.csv and planted.csv.
usage: uv run --with numpy,scipy,h5py python make_stacks.py SOLAR_ATLAS.nc     (after fetch_sky.py)
SOLAR_ATLAS.nc: TSIS-1 Hybrid Solar Reference Spectrum, version 2, 0.005 nm steps (Coddington et al. 2021), from the LISIRD site of LASP, University of Colorado.
Smooth continuum divided out, wavelengths brought to the Earth's centre, cubic interpolation to 0.4 Angstrom, median. (Straight-line interpolation loses up to a third of a planted shift:
evening and morning spectra fall differently on DESI's 0.8 Angstrom pixels.) No velocity is fitted to single exposures here."""
import csv, sys, h5py, numpy as np
from scipy.interpolate import BSpline, CubicSpline
from scipy.ndimage import gaussian_filter1d
from analyse import GRID, CELLS, OK, BAD, fine, half_shift, C
R = [r for r in csv.DictReader(open('exposures.csv')) if r['fit1']]
dl, be, vrot, night = (np.array([float(r[k]) for r in R]) for k in ('dlon', 'beta', 'vrot', 'night'))
WN = 3600 + .8*np.arange(2751); kn = np.r_[[3790.]*3, np.linspace(3790, 5740, 26), [5740.]*3]
design = lambda w: np.nan_to_num(BSpline.design_matrix(w, kn, 3).toarray())
Y = np.full((len(R), len(GRID)), np.nan, 'f4'); hc = np.full(len(R), np.nan)
def normalise(y, w):
    a = (w > 3795) & (w < 5735); m = a.copy()
    for lo, hi in BAD: m &= (w < lo) | (w > hi)
    B = design(w[m]); yy = y[m]
    for _ in range(3):
        c = np.linalg.lstsq(B, yy, rcond=None)[0]; q = yy - B@c; yy = np.where(q > 5*1.4826*np.median(abs(q)), B@c, yy)
    return CubicSpline(w[a], y[a]/(design(w[a])@c) - 1)(GRID)
for i, r in enumerate(R):
    try: s = np.load(f"sky/{int(r['expid']):08d}.npz")
    except FileNotFoundError: continue
    y = s['med'].astype(float); hc[i] = float(s['heliocor'])
    if np.isfinite(y).all() and np.median(y) > 0: Y[i] = normalise(y, WN/hc[i]*(1 + vrot[i]/C))      # undo DESI's correction to the Solar System's centre, keep the one for the Earth's rotation
have = np.isfinite(Y[:, 0]); print(have.sum(), 'spectra')
h = h5py.File(sys.argv[1]); w = h['Vacuum Wavelength'][:]*10; s = h['SSI'][:]; m = (w > 3700) & (w < 5850); w, s = w[m], s[m]
gx = np.arange(3700., 5820., .1); cum = np.r_[0, np.cumsum((s[1:] + s[:-1])/2*np.diff(w))]; sun = gaussian_filter1d(np.diff(np.interp(np.r_[gx - .05, gx[-1] + .05], w, cum))/.1, .67/.1)   # DESI's line width: sigma 0.67 Angstrom
sun = sun/gaussian_filter1d(sun, 300) - 1; at = lambda v: np.interp(GRID, gx*(1 + v/C), sun)
S, DS = at(0), (at(10) - at(-10))/20
out = [GRID, S, DS*1000]; names = ['wavelength', 'sun', 'sun_change_per_1000kms']; rng = np.random.default_rng(0); err = []
def boot(q):
    J = np.where(q)[0]; u, inv = np.unique(night[J], return_inverse=True); by = [J[inv == k] for k in range(len(u))]; return np.concatenate([by[k] for k in rng.integers(0, len(u), len(u))])
for (a, b, lo, hi) in CELLS:
    q = have & (abs(dl) >= a) & (abs(dl) < b) & (abs(be) >= lo) & (abs(be) < hi); e, m = q & (dl > 0), q & (dl < 0)
    if min(e.sum(), m.sum()) < 8: print('too few spectra in cell', a, b, lo, hi); continue
    out += [np.median(Y[e], 0), np.median(Y[m], 0)]; names += [f'evening_{a}_{b}_{lo}_{hi}', f'morning_{a}_{b}_{lo}_{hi}']
    v = half_shift(out[-2], out[-1], S, DS); B = [half_shift(np.median(Y[boot(e)], 0), np.median(Y[boot(m)], 0), S, DS) for _ in range(100)]; err.append((a, b, lo, hi, e.sum(), m.sum(), 2*np.std(B)))
    print(f'Sun angle {a}-{b}, height {lo}-{hi}: evening minus morning {2*v:.1f} +- {2*np.std(B):.1f} km/s, {e.sum()} + {m.sum()} exposures', flush=True)
def save(name, k): np.savetxt(name, np.array([out[j] for j in k]).T, fmt=['%.1f'] + ['%.5f']*(len(k) - 1), delimiter=',', header=','.join(names[j] for j in k), comments='')
wide = [j for j, x in enumerate(names) if '_90_140_' in x]; save('stacks_plane.csv', [j for j in range(len(names)) if j not in wide]); save('stacks_high.csv', [0] + wide)
with open('stack_errors.csv', 'w') as f: f.write('sun_angle_from,sun_angle_to,height_from,height_to,n_evening,n_morning,error_kms\n' + ''.join('%d,%d,%d,%d,%d,%d,%.2f\n' % t for t in err))
# test: the same exposures with made-up spectra, unmoving night glow (as seen in the average) plus sunlight shifted by a known amount, on DESI's own pixels
near = np.where(have & (abs(dl) >= 90) & (abs(dl) < 160) & (abs(be) < 10))[0]; A = np.median(Y[near], 0); X = np.c_[fine(S), fine(DS), np.ones(len(GRID)), (GRID - 4750)/1000]; share = np.linalg.lstsq(X[OK], fine(A)[OK], rcond=None)[0][0]; print('share of sunlight in the average sky %.2f' % share); glow = A - share*S
with open('planted.csv', 'w') as f:
    f.write('sun_angle_from,planted,returned\n')
    for v in (8, 0):
        Z = np.array([normalise(1 + share*np.interp(WN/hc[i], gx*(1 + v*np.sign(dl[i])/C), sun) + np.interp(WN/hc[i], GRID, glow), WN/hc[i]) for i in near])
        for a, b in ((90, 120), (120, 140), (140, 160)):
            q = (abs(dl[near]) >= a) & (abs(dl[near]) < b); x = 2*half_shift(np.median(Z[q & (dl[near] > 0)], 0), np.median(Z[q & (dl[near] < 0)], 0), S, DS); f.write(f'{a},{2*v},{x:.1f}\n'); print('planted', 2*v, 'returned %.1f' % x, 'Sun angle', a, b)
