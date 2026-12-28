"""How the attached tables were made. Needs the raw data (about 12 GB) and is not needed for check.py.
usage: prepare.py WEIGHTS.npz EXPOSURE.npz GAIA.parquet
  WEIGHTS.npz    one row per photon within 3 degrees of the star: t (MJD TDB at the Solar System's centre), w (weight from photon_weights.py), e (10000 log10 MeV), d (degrees from the star), psf (event type 0-3)
  EXPOSURE.npz   one row per 30 s of the mission from the spacecraft files: et (MJD TDB), ex (exposure of the star's position at 1 GeV)
  GAIA.parquet   Gaia DR4 epoch photometry of the star and three neighbours 1.7, 3.3 and 3.4 arcseconds away: source_id, t (0.1 s steps from TCB MJD 57897), g (0.1 mmag), eg (coded error), nobs, nbad, tpf (flags)"""
import csv, sys
import numpy as np
import pyarrow.parquet as pq

P, T0 = 0.22806183, 57805.4777
z = np.load(sys.argv[1]); w = z['w'].astype(float); e = 10**(z['e'] / 1e4); d = z['d'].astype(float)
keep = ((w > 0.08) | ((e > 1000) & (d < 0.35))) & (w < 0.99999); o = np.where(keep)[0]; o = o[np.argsort(z['t'][o])]
with open('photons.csv', 'w', newline='') as f:
    c = csv.writer(f); c.writerow(['mjd_tdb', 'weight', 'energy_mev', 'distance_deg', 'psf_type'])
    for i in o: c.writerow([f"{z['t'][i]:.5f}", f'{w[i]:.4f}', f'{e[i]:.0f}', f'{d[i]:.3f}', int(z['psf'][i])])
x = np.load(sys.argv[2]); q = (x['et'] - T0) / P; h = np.histogram(q - np.round(q), 200, (-.5, .5), weights=x['ex'])[0]
with open('exposure.csv', 'w', newline='') as f:
    c = csv.writer(f); c.writerow(['phase', 'relative_exposure']); c.writerows([f'{(k + .5) / 200 - .5:.4f}', f'{v:.4f}'] for k, v in enumerate(h / h.mean()))
STAR = 4205482687504597632
t = pq.read_table(sys.argv[3], columns=['source_id', 't', 'g', 'eg'], filters=[('source_id', 'in', [STAR, 4205482687504597504, 4205482687506202112, 4205482687519335552])])
s, tt, g, eg = (t[k].to_numpy() for k in ('source_id', 't', 'g', 'eg')); a = s == STAR
def tdb(k):
    m = 57897 + k * 0.1 / 86400                      # TCB, corrected to the Solar System's centre
    return m - 1.550519768e-8 * (m + 2400000.5 - 2443144.5003725)
rows = [(tdb(k), f'{m * 1e-4:.4f}', f'{1.0857 * np.exp(v / 20) * 1e-4:.4f}') for k, m, v in zip(tt[a], g[a], eg[a])]
n = np.sort(tt[~a]); n = n[np.r_[True, np.diff(n) > 6000]]          # passes in which a neighbour was measured
rows += [(tdb(k), '', '') for k in n if np.abs(tt[a] - k).min() > 6000]
with open('gaia.csv', 'w', newline='') as f:
    c = csv.writer(f); c.writerow(['mjd_tdb', 'g_mag', 'g_err']); c.writerows([f'{r[0]:.5f}', *r[1:]] for r in sorted(rows))
print(len(o), 'photons,', len(rows), 'Gaia passes')
