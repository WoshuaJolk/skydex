#!/usr/bin/env python3
"""TIC 116158958: how likely is it that the dips of one signal are something else than a planet of this star? Calculated with TRICERATOPS (Giacalone et al. 2021; pip install triceratops).   python3 odds.py <b|c|d> [runs] [first seed]
Light: folded_light_curve_<signal>.csv of analyze.py; its errors are raised until the folded light is not more convincing than the fit itself. Each signal is judged alone, as if the others did not exist.
odds_background.csv: Gaia DR3 stars of 0.1 square degree around the star plus an invented fainter tail (1.4 times as many stars per magnitude, 4 magnitudes further); their masses and colours are rough estimates from the Gaia colour.
An unseen star is allowed inside the limits LIMIT (separation in arcsec, magnitudes fainter: what Gaia would have seen next to so bright a star, taken cautiously); beyond 7 arcsec the pixels exclude it.
Two details of TRICERATOPS are changed, both to our disadvantage: the density of background stars is taken per circle area with pi, and the case "planet of this star while an unseen background star adds light" (DTP) is not counted as a planet.
Second line of the result: the same without the cases that Gaia's speeds exclude (speeds.py: no star on this orbit)."""
import csv, json, os, sys, warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, triceratops.triceratops as tr
from scipy.special import logsumexp
from pytransit import QuadraticModel
if not hasattr(QuadraticModel, 'evaluate_pv'): QuadraticModel.evaluate_pv = lambda s, p, ldc, copy=True: s.evaluate(p[:, 0].copy(), ldc, *[p[:, k].copy() for k in range(1, 7)])          # renamed in newer PyTransit
os.chdir(os.path.dirname(os.path.abspath(__file__))); W = sys.argv[1]; n = [int(x) for x in sys.argv[2:4]]; runs, first = n + [6, 0][len(n):]
import triceratops.priors as PR, triceratops.marginal_likelihoods as ML
old = PR.lnprior_background; PR.lnprior_background = ML.lnprior_background = lambda number, separations: old(number, separations) + np.log(np.pi)
F = json.load(open('results_%s.json' % W)); TIC, P, RA, DEC, PLX = 116158958, F['period_d'][0], 267.394527, 41.024680, 9.1246; M, R, T = .752, .754, 4702; G, c = 11.571, 1.227          # mass, radius (Sun = 1) and temperature; Gaia G and BP-RP
LIMIT = [(0, 0), (.7, .5), (1, 2), (1.5, 3.5), (2, 4.5), (3, 6), (4, 7), (5, 8), (6, 9), (7, 9), (7.01, 20), (9, 20)]; LF = 'limit_%s.txt' % W; open(LF, 'w').write(''.join('%s,%s\n' % q for q in LIMIT))
tess = lambda g, x: g - .00522555 * x**3 + .0891337 * x**2 - .633923 * x + .0324473; L = list(csv.DictReader(open('folded_light_curve_%s.csv' % W))); H = F['planet']['length_h'][0]; Q = [r for r in L if r['series'] == 'TESS']; Y = [r for r in L if r['series'] != 'TESS']
x, y, e = (np.array([float(r[k]) for r in Q]) for k in ('hours_from_mid_transit', 'relative_flux', 'error')); y, e = 1e6 * (y - 1), 1e6 * e; z = np.interp(x, [float(r['hours_from_mid_transit']) for r in Y], [1e6 * (float(r['relative_flux']) - 1) for r in Y]); far = abs(x) > H / 2 + .5
raised = max(1, (y * z / e**2).sum() / (z * z / e**2).sum()**.5 / F['planet']['sigma'], y[far].std() / np.median(e[far])); y -= np.average(y[far], weights=e[far]**-2.); e = np.full(len(x), np.median(e) * raised); depth = -1e-6 * float(np.median(y[abs(x) < .36 * H])); m = abs(x) < 11; print('errors times %.2f, depth %.0f ppm' % (raised, 1e6 * depth))
row = {'ID': TIC, 'Tmag': tess(G, c), 'Jmag': G + .029 - 1.4 * c, 'Hmag': G + .1621 - 1.968 * c + .1328 * c * c, 'Kmag': G + .1885 - 2.092 * c + .1345 * c * c, 'ra': RA, 'dec': DEC, 'mass': M, 'rad': R, 'Teff': T, 'plx': PLX, 'fluxratio': 1., 'tdepth': depth, 'sep (arcsec)': 0., 'PA (E of N)': 0.}
t = tr.target.__new__(tr.target)
for k, v in dict(ID=TIC, mission='TESS', sectors=np.array([]), search_radius=8, N_pix=18, background_population_source='gaia', trilegal_fname='odds_background.csv', trilegal_url=None, stars=pd.DataFrame([row]), TESS_images=[], col0s=[], row0s=[], pix_coords=[]).items(): setattr(t, k, v)
Z = []
for seed in range(first, first + runs): np.random.seed(seed); t.calc_probs(time=x[m] / 24, flux_0=1 + 1e-6 * y[m], flux_err_0=1e-6 * e[0], P_orb=P, contrast_curve_file=LF, filt='TESS', N=200000, parallel=True, verbose=0, exptime=.0139, nsamples=5); Z.append(t.lnZ.copy())
N = t.probs.scenario.values.astype(str); Z = np.array(Z); os.remove(LF); out = []
for name, cut in (('light and sky only', []), ('with Gaia speeds', ['EB', 'EBx2P'])):
    k = ~np.isin(N, cut); norm = lambda z: np.where(k, np.exp(z - logsumexp(z[k])), 0); p = norm(logsumexp(Z, axis=0)); f = lambda q, s: q[np.isin(N, s)].sum(); a = ['TP', 'PTP']; z_ = lambda q: np.where(N == 'DTP', 0, q) / np.where(N == 'DTP', 0, q).sum(); p = z_(p); one = [1 - f(z_(norm(z)), a) for z in Z]
    out.append('%s: planet of this star %.4f, planet of an unseen star %.4f, no planet %.4f | not a planet of this star: single runs %.4f to %.4f' % (name, f(p, a), f(p, ['STP', 'BTP']), 1 - f(p, a + ['STP', 'BTP']), min(one), max(one))); out.append('   cases above 0.0005: ' + ', '.join('%s %.4f' % (n, v) for v, n in sorted(zip(p, N), reverse=True) if v > 5e-4))
open('odds_%s.txt' % W, 'w').write('%d runs of 200000\n' % runs + '\n'.join(out) + '\n'); print('\n'.join(out))
