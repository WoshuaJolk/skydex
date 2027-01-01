#!/usr/bin/env python3
"""TIC 235271735: how likely is it that the dips are something else than a planet of this star? Calculated with TRICERATOPS (Giacalone et al. 2021; pip install triceratops) for each of the six orbits that are left.
usage: python3 odds.py [runs] [first seed]       (six runs of 200,000 per orbit: about 5 minutes; writes odds.txt)
odds_light.csv: both dips folded, in bins of 20 minutes (light_curve.csv; each dip straightened with a parabola through 0.75 d on both sides). The bins carry one error, the scatter beside the dips or the noise, whichever is larger.
odds_background_1.csv and _2.csv: Gaia DR3 stars of 0.1 square degree around the star plus an invented fainter tail (1.4 times as many stars per magnitude, 4 magnitudes further); their masses and temperatures are rough estimates
from the Gaia colour. LIMIT: an unseen star is allowed inside these limits (separation in arcsec, magnitudes fainter: what Gaia would have seen next to this star, taken cautiously); beyond 6 arcsec the place of the
missing light excludes it (position.py)."""
import csv, os, sys, warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, triceratops.triceratops as tr
from scipy.special import logsumexp
from pytransit import QuadraticModel
if not hasattr(QuadraticModel, 'evaluate_pv'): QuadraticModel.evaluate_pv = lambda s, p, ldc, copy=True: s.evaluate(p[:, 0].copy(), ldc, *[p[:, k].copy() for k in range(1, 7)])          # renamed in newer PyTransit
os.chdir(os.path.dirname(os.path.abspath(__file__))); runs, first = [int(x) for x in sys.argv[1:3]] + [6, 1][len(sys.argv) - 1:]
TIC, ORBITS = 235271735, (42.78517, 85.57034, 106.96293, 142.61723, 213.92585, 427.8517); HALF = 3.25          # periods (d); half length of a dip (hours)
ROW = dict(ID=TIC, Tmag=10.4923, Jmag=9.6923, Hmag=9.1923, Kmag=9.0923, ra=103.057963601341, dec=11.0282791440552, mass=.907, rad=.840071, Teff=5283, plx=1000 / 125.319, fluxratio=1.)                  # TESS Input Catalog; J, H and K from rough colours
LIMIT = [(0, 0), (.7, .5), (1, 2), (1.5, 3.5), (2, 4.5), (3, 6), (4, 7), (5, 8), (6, 8), (6.01, 20), (8, 20)]; open('limit.txt', 'w').write(''.join('%s,%s\n' % q for q in LIMIT))
L = list(csv.DictReader(open('odds_light.csv'))); x, y, e = (np.array([float(r[k]) for r in L]) for k in ('hours', 'flux_change_ppm', 'error_ppm')); depth = -1e-6 * np.median(y[abs(x) < 1.2]); m = abs(x) < HALF + 8.64; ROW.update(tdepth=depth, **{'sep (arcsec)': 0., 'PA (E of N)': 0.})
B = [open('odds_background_%d.csv' % i).read().splitlines() for i in (1, 2)]; open('background.tmp', 'w').write('\n'.join(B[0] + B[1][1:]) + '\n')                # one table again
out = ['%d runs of 200000 for each orbit; depth in the folded light %.0f ppm' % (runs, 1e6 * depth)]; print(out[0])
for P in ORBITS:
    t = tr.target.__new__(tr.target); Z = []
    for k, v in dict(ID=TIC, mission='TESS', sectors=np.array([]), search_radius=8, N_pix=18, background_population_source='gaia', trilegal_fname='background.tmp', trilegal_url=None, stars=pd.DataFrame([ROW]), TESS_images=[], col0s=[], row0s=[], pix_coords=[]).items(): setattr(t, k, v)
    for seed in range(first, first + runs): np.random.seed(seed); t.calc_probs(time=x[m] / 24, flux_0=1 + 1e-6 * y[m], flux_err_0=1e-6 * e[0], P_orb=P, contrast_curve_file='limit.txt', filt='TESS', N=200000, parallel=True, verbose=0, exptime=.0139, nsamples=5); Z.append(t.lnZ.copy())
    N = t.probs.scenario.values.astype(str); Z = np.array(Z); norm = lambda z: np.exp(z - logsumexp(z)); planet = np.isin(N, ['TP', 'PTP', 'DTP']); p = norm(logsumexp(Z, axis=0)); one = [1 - norm(z)[planet].sum() for z in Z]
    out += ['%8.3f d: not a planet of this star %.4f, all runs together; single runs %.4f to %.4f | cases above 0.002: %s' % (P, 1 - p[planet].sum(), min(one), max(one), ', '.join('%s %.4f' % (n, v) for v, n in sorted(zip(p, N), reverse=True) if v > 2e-3))]; print(out[-1], flush=True)
os.remove('limit.txt'); os.remove('background.tmp'); open('odds.txt', 'w').write('\n'.join(out) + '\n')
