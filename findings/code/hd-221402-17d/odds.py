#!/usr/bin/env python3
"""HD 221402: how likely is it that the dips are something else than a planet of this star? Calculated with TRICERATOPS (Giacalone et al. 2021; pip install triceratops).   python3 odds.py [runs] [first seed]
odds_light.csv: all dips folded, in bins of 30 minutes, from analyze.py (folded_light_curve.csv: the star's own changes are predicted from the light outside the dip); the errors are made larger until the dip is as
strong as in the fit of analyze.py, because neighbouring points are not independent.
odds_background.csv: Gaia DR3 stars of 0.1 square degree around the star plus an invented fainter tail (1.4 times as many stars per magnitude, 4 magnitudes further), because the TRILEGAL model of the sky did not
answer; their masses and colours are rough estimates from the Gaia colour.
The red dwarf 4.9 arcsec away (Gaia DR3 6534858161806944000) is in the same light and counts as a source of its own: a planet of it, or an eclipsing companion of it (cases NTP, NEB, NEBx2P).
An unseen star is allowed inside the limits LIMIT (separation in arcsec, magnitudes fainter: what Gaia would have seen next to so bright a star, taken cautiously); beyond 7 arcsec the pixels exclude it.
Second line of the result: the same without the cases that Gaia's speeds exclude (speeds.py: no star on this orbit). Third line: with the place of the missing light as well (centroid.py)."""
import csv, json, os, sys, warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, triceratops.triceratops as tr
from scipy.special import logsumexp
from pytransit import QuadraticModel
if not hasattr(QuadraticModel, 'evaluate_pv'): QuadraticModel.evaluate_pv = lambda s, p, ldc, copy=True: s.evaluate(p[:, 0].copy(), ldc, *[p[:, k].copy() for k in range(1, 7)])          # renamed in newer PyTransit
os.chdir(os.path.dirname(os.path.abspath(__file__))); runs, first = [int(x) for x in sys.argv[1:3]] + [6, 0][len(sys.argv) - 1:]
TIC, P, RA, DEC, PLX = 382463166, 16.51570, 353.019148, -43.589959, 21.448; M, R, T = 1.02, 1.06, 5850; G, c = 7.830, 0.758          # mass, radius (Sun = 1) and temperature; Gaia G and BP-RP
LIMIT = [(0, 0), (.7, .5), (1, 2), (1.5, 3.5), (2, 4.5), (3, 6), (4, 7), (5, 8), (6, 9), (7, 9), (7.01, 20), (9, 20)]; open('limit.txt', 'w').write(''.join('%s,%s\n' % q for q in LIMIT))
tess = lambda g, x: g - .00522555 * x**3 + .0891337 * x**2 - .633923 * x + .0324473; L = list(csv.DictReader(open('odds_light.csv')))
x, y, e = (np.array([float(r[k]) for r in L]) for k in ('hours', 'flux_change_ppm', 'error_ppm')); depth = -1e-6 * float(np.median(np.sort(y[abs(x) < 1.3]))); m = abs(x) < 11
row = {'ID': TIC, 'Tmag': tess(G, c), 'Jmag': G + .029 - 1.4 * c, 'Hmag': G + .1621 - 1.968 * c + .1328 * c * c, 'Kmag': G + .1885 - 2.092 * c + .1345 * c * c, 'ra': RA, 'dec': DEC, 'mass': M, 'rad': R, 'Teff': T, 'plx': PLX, 'fluxratio': 1., 'tdepth': depth, 'sep (arcsec)': 0., 'PA (E of N)': 0.}
NEAR = dict(G=13.922, c=2.42, mass=0.36, rad=0.37, Teff=3350); Q = json.load(open('centroid.json')); PLACE = -(Q['chi2_neighbour'][0] - Q['chi2_star'][0]) / 2          # the red dwarf; PLACE: how much worse it fits the place of the missing light than the star does (chi2 of centroid.py, as ln of the likelihood)
share = 10**(.4 * (tess(G, c) - tess(NEAR['G'], NEAR['c']))); share /= 1 + share; G2, c2 = NEAR['G'], NEAR['c']; row.update(fluxratio=1 - share, tdepth=depth / (1 - share))
near = {**row, 'ID': 2, 'Tmag': tess(G2, c2), 'Jmag': G2 + .029 - 1.4 * c2, 'Hmag': G2 + .1621 - 1.968 * c2 + .1328 * c2 * c2, 'Kmag': G2 + .1885 - 2.092 * c2 + .1345 * c2 * c2, 'mass': NEAR['mass'], 'rad': NEAR['rad'], 'Teff': NEAR['Teff'], 'fluxratio': share, 'tdepth': depth / share, 'sep (arcsec)': 4.9, 'PA (E of N)': 347.}
t = tr.target.__new__(tr.target)
for k, v in dict(ID=TIC, mission='TESS', sectors=np.array([]), search_radius=8, N_pix=18, background_population_source='gaia', trilegal_fname='odds_background.csv', trilegal_url=None, stars=pd.DataFrame([row, near]), TESS_images=[], col0s=[], row0s=[], pix_coords=[]).items(): setattr(t, k, v)
Z = []
for seed in range(first, first + runs): np.random.seed(seed); t.calc_probs(time=x[m] / 24, flux_0=1 + 1e-6 * y[m], flux_err_0=1e-6 * e[0], P_orb=P, contrast_curve_file='limit.txt', filt='TESS', N=200000, parallel=True, verbose=0, exptime=.0139, nsamples=5); z = t.lnZ.copy(); z[15:] += np.log((1 - share) / share); Z.append(z)          # the package divides the light of the second star by its share and counts the larger error against it; the data are the same, so that is taken back
N = np.array('TP EB EBx2P PTP PEB PEBx2P STP SEB SEBx2P DTP DEB DEBx2P BTP BEB BEBx2P NTP NEB NEBx2P'.split()); assert list(t.probs.scenario.values.astype(str)) == list(N); Z = np.array(Z); near_star = np.arange(18) > 14; os.remove('limit.txt'); out = []
for name, cut, place in (('light and sky only', [], 0), ('with Gaia speeds', ['EB', 'EBx2P'], 0), ('with Gaia speeds and the place', ['EB', 'EBx2P'], PLACE)):
    k = ~np.isin(N, cut); W = Z + place * near_star; norm = lambda z: np.where(k, np.exp(z - logsumexp(z[k])), 0); p = norm(logsumexp(W, axis=0)); f = lambda q, s: q[np.isin(N, s)].sum(); a = ['TP', 'PTP', 'DTP']; one = [1 - f(norm(z), a) for z in W]
    out.append('%s: planet of this star %.4f, planet of an unseen star %.4f, planet of the red dwarf %.4f, no planet %.4f | not a planet of this star: single runs %.4f to %.4f' % (name, f(p, a), f(p, ['STP', 'BTP']), f(p, ['NTP']), 1 - f(p, a + ['STP', 'BTP', 'NTP']), min(one), max(one))); out.append('   cases above 0.0005: ' + ', '.join('%s %.4f' % (n, v) for v, n in sorted(zip(p, N), reverse=True) if v > 5e-4))
open('odds.txt', 'w').write('%d runs of 200000\n' % runs + '\n'.join(out) + '\n'); print('\n'.join(out))
