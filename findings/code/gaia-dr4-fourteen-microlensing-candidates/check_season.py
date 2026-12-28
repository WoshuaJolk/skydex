"""Does the Earth's motion show in the light curves? The seven stars whose fit includes it are fitted again with the right Earth and with three wrong ones: a quarter of a year late, a year of 256 days, a year of 511 days.
A real sign of the Earth's motion needs the right one to win. Writes season_test.csv. Usage: uv run --with numpy,pandas,scipy,astropy python check_season.py"""
import os, numpy as np, pandas as pd
from types import SimpleNamespace
from scipy.optimize import minimize
from lensfit import lens, level, robust
D = os.path.dirname(os.path.abspath(__file__)) + '/'; C = pd.read_csv(D + 'candidates.csv'); LC = pd.read_csv(D + 'lightcurves.csv'); R = []
for r in C[(C.fit_piE_N != 0) & (C.status != 'withdrawn')].itertuples():
    x = LC[(LC.source_id == r.source_id) & (LC.band == 'G')]; t, f = x.mjd.values, x.flux.values; e = np.hypot(x.flux_error.values, .004*f); one = np.ones_like(t); m = r.fit_ref_mjd
    def chi(p, late, year): return robust(level(np.c_[lens(SimpleNamespace(ra=r.ra, dec=r.dec, fit_ref_mjd=m, fit_t0_mjd=p[0], fit_u0=p[1], fit_tE_days=np.exp(np.clip(p[2], 1, 7.6)), fit_piE_N=p[3], fit_piE_E=p[4]), t, late, year), one], f, e, 1.05)[1])
    own = (r.fit_t0_mjd, r.fit_u0, np.log(r.fit_tE_days), r.fit_piE_N, r.fit_piE_E)
    G = [own] + [(m + d, s*u, np.log(l), q*np.sin(h), q*np.cos(h)) for d in (-15, 15) for s in (1, -1) for u in (.05, .4, .8) for l in (60, 150, 400) for q in (.1, .4, .9) for h in np.arange(0, 2*np.pi, np.pi/3)]; o = [r.source_id]
    for late, year in ((0, 1), (91.3, 1), (0, .7), (0, 1.4)):
        q = [chi(p, late, year) for p in G]; best = min(q)
        for i in np.argsort(q)[:5]: p = np.array(G[i], float); best = min(best, minimize(chi, p, (late, year), method='Nelder-Mead', options=dict(maxiter=700, xatol=1e-4, fatol=1e-2, initial_simplex=np.vstack([p] + [p + d for d in np.diag([8, .12, .15, .08, .08])]))).fun)
        o.append(round(best, 1))
    R.append(o); print(*o, flush=True)
R = pd.DataFrame(R, columns=['source_id', 'right_earth', 'quarter_year_late', 'year_of_256_days', 'year_of_511_days']); R.to_csv(D + 'season_test.csv', index=False)
k = R.iloc[:, 2:].min(axis=1) - R.right_earth; print(f'lead of the right Earth over the best wrong one, chi-square: {k.min():.1f} to {k.max():.1f}')
