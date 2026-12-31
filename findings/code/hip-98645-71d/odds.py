#!/usr/bin/env python3
"""HIP 98645: how likely is it that the dips are something else than a planet of this star? Calculated with TRICERATOPS (Giacalone et al. 2021; pip install triceratops).   python3 odds.py [runs] [first seed]
odds_light.csv: all dips folded, in bins of 20 minutes (each dip straightened on its own with a curve of order 2 through 0.75 days on both sides; official light, raw images where there is none).
The companion star B stands in the table as a neighbour with its own share of the light. odds_background.csv: Gaia DR3 stars of 0.1 square degree around the star plus an invented fainter tail
(1.4 times as many stars per magnitude, 4 magnitudes further), because the TRILEGAL model of the sky did not answer; their masses and colours are rough estimates from the Gaia colour.
An unseen star is allowed inside the limits LIMIT (separation in arcsec, magnitudes fainter: what Gaia would have seen next to so bright a star, taken cautiously); beyond 7 arcsec the pixels exclude it.
Second line of the result: the same without the cases that Gaia's speeds exclude (speeds.py, speeds_companion.py: no star on this orbit around A or B)."""
import csv, os, sys, warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, triceratops.triceratops as tr
from scipy.special import logsumexp
from pytransit import QuadraticModel
if not hasattr(QuadraticModel, 'evaluate_pv'): QuadraticModel.evaluate_pv = lambda s, p, ldc, copy=True: s.evaluate(p[:, 0].copy(), ldc, *[p[:, k].copy() for k in range(1, 7)])          # renamed in newer PyTransit
os.chdir(os.path.dirname(os.path.abspath(__file__))); runs, first = [int(x) for x in sys.argv[1:3]] + [6, 0][len(sys.argv) - 1:]
TIC, P, RA, DEC, PLX, SEP, PA = 233297754, 70.94095, 300.5529, 57.1213, 11.18, 1.7, 180.0; A, B = (0.94, 1.114, 5402), (0.75, 0.7, 4700)          # mass, radius (Sun = 1) and temperature of both stars
GA, GB = (9.556, 0.919), (11.521, 1.2)          # Gaia G and BP-RP; the colour of B is an estimate from its brightness, Gaia has none
LIMIT = [(0, 0), (.7, .5), (1, 2), (1.5, 3.5), (2, 4.5), (3, 6), (4, 7), (5, 8), (6, 9), (7, 9), (7.01, 20), (9, 20)]; open('limit.txt', 'w').write(''.join('%s,%s\n' % q for q in LIMIT))
tess = lambda g, x: g - .00522555 * x**3 + .0891337 * x**2 - .633923 * x + .0324473; b = 1 / (1 + 10**(.4 * (tess(*GB) - tess(*GA)))); L = list(csv.DictReader(open('odds_light.csv')))
x, y, e = (np.array([float(r[k]) for r in L]) for k in ('hours', 'flux_change_ppm', 'error_ppm')); depth = -1e-6 * float(np.median(np.sort(y[abs(x) < 1.5]))); m = abs(x) < 11; rows = []
for n, (M, R, T), (G, c), s, share in (('A', A, GA, 0., 1 - b), ('B', B, GB, SEP, b)):
    rows.append({'ID': TIC * (1 if n == 'A' else 10), 'Tmag': tess(G, c), 'Jmag': G + .029 - 1.4 * c, 'Hmag': G + .1621 - 1.968 * c + .1328 * c * c, 'Kmag': G + .1885 - 2.092 * c + .1345 * c * c, 'ra': RA, 'dec': DEC, 'mass': M, 'rad': R, 'Teff': T, 'plx': PLX, 'fluxratio': share, 'tdepth': depth / share, 'sep (arcsec)': s, 'PA (E of N)': PA if s else 0.})
    print('planet at %s: %.2f Earth radii (share of the light %.3f)' % (n, 109.1 * R * (depth / share)**.5, share))
t = tr.target.__new__(tr.target)
for k, v in dict(ID=TIC, mission='TESS', sectors=np.array([]), search_radius=8, N_pix=18, background_population_source='gaia', trilegal_fname='odds_background.csv', trilegal_url=None, stars=pd.DataFrame(rows), TESS_images=[], col0s=[], row0s=[], pix_coords=[]).items(): setattr(t, k, v)
Z = []
for seed in range(first, first + runs): np.random.seed(seed); t.calc_probs(time=x[m] / 24, flux_0=1 + 1e-6 * y[m], flux_err_0=1e-6 * e[0], P_orb=P, contrast_curve_file='limit.txt', filt='TESS', N=200000, parallel=True, verbose=0, exptime=.0139, nsamples=5); Z.append(t.lnZ.copy())
N = t.probs.scenario.values.astype(str); Z = np.array(Z); os.remove('limit.txt'); out = []
for name, cut in (('light and sky only', []), ('with Gaia speeds', ['EB', 'EBx2P', 'PEB', 'PEBx2P', 'NEB', 'NEBx2P'])):
    k = ~np.isin(N, cut); norm = lambda z: np.where(k, np.exp(z - logsumexp(z[k])), 0); p = norm(logsumexp(Z, axis=0)); f = lambda q, s: q[np.isin(N, s)].sum(); a = ['TP', 'PTP', 'DTP']; one = [1 - f(norm(z), a) for z in Z]
    out.append('%s: planet of A %.4f, planet of B %.4f, planet of an unseen star %.4f, no planet %.4f | not a planet of A: single runs %.4f to %.4f' % (name, f(p, a), f(p, ['NTP']), f(p, ['STP', 'BTP']), 1 - f(p, a + ['NTP', 'STP', 'BTP']), min(one), max(one))); out.append('   cases above 0.0005: ' + ', '.join('%s %.4f' % (n, v) for v, n in sorted(zip(p, N), reverse=True) if v > 5e-4))
open('odds.txt', 'w').write('%d runs of 200000\n' % runs + '\n'.join(out) + '\n'); print('\n'.join(out))
