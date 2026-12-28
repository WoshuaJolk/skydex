"""Second route, for the whole catalogue and without Gaia DR4: is there a VSX star 3 to 126 arcsec from the listed star with 1 or 2 times the listed period?

  python vsx_check.py 1sin.csv 2sin.csv acf.csv vsx.csv

The first three files are the TESS-SVC v1.0 tables from https://archive.stsci.edu/hlsp/tess-svc (…_1sin-…_cat.csv, …_2sin-…, …_acf-…).
vsx.csv is the full VSX table (AAVSO; also B/vsx in VizieR) with the columns Name, RAdeg, DEdeg, Period; we used the version of 2026-11-16.
Needs numpy, pandas, scipy, about 2 GB of memory and a few minutes. Writes vsx_matches.csv."""
import sys, numpy as np, pandas as pd
from scipy.spatial import cKDTree
star = ['tess_id', 'ra', 'dec', 'pmRA', 'pmDEC', 'Teff', 'Tmag']; one = lambda f, k: pd.read_csv(f, usecols=star + ['period_var', 'period_var_uncert', 'amp_var'], low_memory=False).rename(columns=dict(period_var='P', period_var_uncert='eP', amp_var='amp')).assign(fit=k)
b = pd.read_csv(sys.argv[2], usecols=star + [f'{c}_{i}' for c in ('period_var', 'period_var_uncert', 'amp_var') for i in (1, 2)], low_memory=False)
D = pd.concat([one(sys.argv[1], '1sin')] + [b[star].assign(P=b[f'period_var_{i}'], eP=b[f'period_var_uncert_{i}'], amp=b[f'amp_var_{i}'], fit=f'2sin-{i}') for i in (1, 2)] + [one(sys.argv[3], 'acf')], ignore_index=True)
for c in ('P', 'eP', 'amp', 'Teff'): D[c] = pd.to_numeric(D[c], errors='coerce')
D = D[(D.P > .1) & (D.P <= .3)].reset_index(drop=True); D['ppm'] = D.amp*np.where(D.fit == 'acf', .5, 1)      # the acf table lists peak-to-peak amplitudes
unit = lambda a, d: np.c_[np.cos(np.radians(d))*np.cos(np.radians(a)), np.cos(np.radians(d))*np.sin(np.radians(a)), np.sin(np.radians(d))]
X = unit(D.ra + 16*D.pmRA.fillna(0)/3.6e6/np.cos(np.radians(D.dec)), D.dec + 16*D.pmDEC.fillna(0)/3.6e6); X0 = unit(D.ra, D.dec); T = cKDTree(X); chord = lambda s: 2*np.sin(np.radians(s/3600)/2); M = []
for v in pd.read_csv(sys.argv[4], usecols=['Name', 'RAdeg', 'DEdeg', 'Period'], chunksize=500000, low_memory=False):
    v['P_vsx'] = pd.to_numeric(v.Period, errors='coerce'); v = v[v.P_vsx > 0]; Y = unit(v.RAdeg.values.astype(float), v.DEdeg.values.astype(float)); q = T.query_ball_point(Y, chord(126)); n = [len(z) for z in q]
    if sum(n): j = np.concatenate([z for z in q if z]).astype(int); i = np.repeat(np.arange(len(v)), n); M.append(pd.DataFrame(dict(row=j, vsx=v.Name.values[i], P_vsx=v.P_vsx.values[i], sep=2*np.degrees(np.arcsin(np.linalg.norm(Y[i] - X[j], axis=1)/2))*3600, sep0=2*np.degrees(np.arcsin(np.linalg.norm(Y[i] - X0[j], axis=1)/2))*3600)))
M = pd.concat(M, ignore_index=True); M = M[np.minimum(M.sep, M.sep0) > 3];   # VSX positions are for the year 2000: a VSX entry at the listed star's place in 2000 or 2016 is the listed star itself
f = 1/D.P.values; W = np.minimum(np.maximum(.3*D.eP.values*f**2, .0007), .01*f + .0007)   # tolerance per day: 0.3 of the catalogue's own error
def match(f, W): r = M.row.values; return sorted(set(r[(np.abs(1/M.P_vsx - f[r]) < W[r]) | (np.abs(2/M.P_vsx - f[r]) < W[r])]))
cool = ((D.Teff < 6500) & D.ppm.between(300, 3000)).values; real = match(f, W); rng = np.random.default_rng(1); sh = []
for _ in range(200): p = rng.permutation(len(D)); sh.append(len(match(f[p], W[p])))
print('signals of 0.1 to 0.3 d:', len(D), '| neighbour in VSX with 1 or 2 times the period:', len(real), f'= {len(real)/len(D):.1%}', '| periods shuffled among these signals (200 times): mean', np.mean(sh))
print('cooler than 6,500 K and 300 to 3,000 ppm:', cool.sum(), '|', cool[real].sum(), f'= {cool[real].sum()/cool.sum():.1%}')
r = M.row.values; ok = (np.abs(1/M.P_vsx - f[r]) < W[r]) | (np.abs(2/M.P_vsx - f[r]) < W[r]); M[ok].merge(D[['tess_id', 'fit', 'P']], left_on='row', right_index=True).drop(columns='row').to_csv('vsx_matches.csv', index=False)
