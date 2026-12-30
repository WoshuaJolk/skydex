"""Turns the raw public files into the small tables used by measure.py. Not needed to repeat the numbers.
usage: python prepare.py RAW      RAW is a folder that holds
  phot.csv            Gaia DR4 DataLink, EPOCH_PHOTOMETRY of both stars
  xp_A.csv.gz xp_B.csv.gz   Gaia DR4 DataLink, EPOCH_SPECTRUM_XP of star A (3867046926772461312) and star B (3867046926772461440)
  dispersion.csv      TabulatedDispersionFunction-DR4 from the Python package GaiaXPy 3.0.0
  target.fits         SDSS DR20 spec-101436-60703-63050395171621811.fits
  tpl/*.fits          SDSS DR20 spectra of seven red dwarfs whose Gaia DR4 velocities are in templates.csv
  tess.txt            sector, BJD(TDB)-2457000, relative flux: 3x3 pixel aperture on TESS full-frame images, sky and slow drifts removed
  kstar.fits          SDSS DR20 spec-020957-59706-27021598160604552.fits, a K3 dwarf, stands in for star B's light"""
import csv, gzip, glob, sys
import numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d
csv.field_size_limit(10**9); RAW = sys.argv[1]; S = {'A': '3867046926772461312', 'B': '3867046926772461440'}; G = np.arange(61.)
def arr(s): return np.array([np.nan if x.strip() in ('', 'null', 'NaN', 'nan') else float(x) for x in s.strip('()[]{}').split(',')])
# 1. light: every visit, with the flags for a clean G measurement
def flags(s): return [int(x) for x in s.strip('()[]{}').split(',')]
rows = list(csv.DictReader(open(f'{RAW}/phot.csv'))); vis = {}
with open('gaia_visits.csv', 'w') as o:
    o.write('star,transit_id,time_tcb,g_flux,g_flux_error,clean\n')
    for n, sid in S.items():
        for r in sorted((r for r in rows if r['source_id'] == sid), key=lambda r: float(r['g_obs_time'] or 'nan') if r['g_obs_time'] not in ('', 'null') else 0):
            if r['g_flux'] in ('', 'null'): continue
            bad = sum((f & 0x110) != 0 for f in flags(r['phot_ccd_proc_flags'])[:10]); ok = int(int(r['g_n_obs']) >= 3 and (int(r['transit_proc_flags']) & 0xF800) == 0 and bad == 0)
            vis[n, r['transit_id']] = 1; o.write(f"{n},{r['transit_id']},{float(r['g_obs_time']):.9f},{float(r['g_flux']):.2f},{float(r['g_flux_error']):.2f},{ok}\n")
# 2. low-resolution spectra of every visit, put on whole sample numbers; masked samples are left out
with open('gaia_spectra.csv', 'w') as o:
    o.write('star,transit_id,band,what,' + ','.join(f's{int(g)}' for g in G) + '\n')
    for n in S:
        for r in csv.DictReader(gzip.open(f'{RAW}/xp_{n}.csv.gz', 'rt')):
            for b in ('bp', 'rp'):
                if r[b + '_flux'] in ('', 'null'): continue
                p, f, e = (arr(r[f'{b}_{c}']) for c in ('pseudo_wavelength', 'flux', 'flux_error')); ok = np.isfinite(p * f * e); m = r[b + '_masked_samples']
                if m not in ('', 'null'): k = arr(m); k = k[np.isfinite(k)].astype(int); ok[k[(k >= 0) & (k < len(ok))]] = False
                if ok.sum() < 30: continue
                i = np.argsort(p[ok])
                for w, y in (('flux', f), ('error', e)): o.write(f"{n},{r['transit_id']},{b},{w}," + ','.join('' if not np.isfinite(v) else f'{v:.4g}' for v in np.interp(G, p[ok][i], y[ok][i], left=np.nan, right=np.nan)) + '\n')
D = np.genfromtxt(f'{RAW}/dispersion.csv', delimiter=',', skip_header=2)
with open('wavelengths.csv', 'w') as o:
    o.write('sample,bp_nm,rp_nm\n'); w = []
    for c in (1, 2): k = np.isfinite(D[:, c]); i = np.argsort(D[k, c]); w.append(np.interp(G, D[k, c][i], D[k, 0][i], left=np.nan, right=np.nan))
    for g, a, b in zip(G, *w): o.write(f'{int(g)},{a:.2f},{b:.2f}\n')
# 3. SDSS: the two exposures, seven red dwarfs moved to rest with their Gaia velocities, a K dwarf at rest
c0 = 299792.458; h = fits.open(f'{RAW}/target.fits'); W = 10**h[5].data['LOGLAM'].astype(float); k = (W > 5880) & (W < 8920); RV = {r['gaia_dr4']: float(r['gaia_velocity_kms']) for r in csv.DictReader(open('templates.csv'))}
cols = {'wavelength': W[k]}
for i, n in ((1, 5), (2, 6)):
    d = h[n].data; assert np.allclose(d['LOGLAM'], h[5].data['LOGLAM'], atol=1e-6); iv = np.where((d['AND_MASK'] & (1 << 23)) != 0, 0, d['IVAR'].astype(float)); cols[f'flux{i}'] = d['FLUX'][k].astype(float); cols[f'error{i}'] = np.where(iv[k] > 0, 1 / np.sqrt(np.where(iv[k] > 0, iv[k], 1)), 0); H = h[n].header
    print('exposure', i, h[n].name, {q: H.get(q) for q in ('TAI-BEG', 'TAI-END', 'EXPTIME', 'HELIO_RV', 'DATE-OBS')}); s = d['SKY'].astype(float); cols[f'sky{i}'] = s[k]
for f in sorted(glob.glob(f'{RAW}/tpl/*.fits')):
    q = fits.open(f); g = str(int(q[2].data['GAIA_ID'][0])); d = q[1].data; w = 10**d['LOGLAM'].astype(float); y = np.interp(W[k] * (1 + RV[g] / c0), w, d['FLUX'].astype(float)); cols['m' + g] = y / np.median(y)
q = fits.open(f'{RAW}/kstar.fits'); d = q[1].data; w = 10**d['LOGLAM'].astype(float); ok = d['IVAR'] > 0; y = np.interp(W[k] * (1 + float(q[2].data['XCSAO_RV'][0]) / c0), w[ok], d['FLUX'][ok].astype(float)); cols['kstar'] = y / np.median(y)
with open('sdss_exposures.csv', 'w') as o:
    o.write(','.join(cols) + '\n')
    for r in zip(*cols.values()): o.write(f'{r[0]:.3f},' + ','.join(f'{v:.4g}' for v in r[1:]) + '\n')
# 4. the same two exposures over the full range in steps of 40 angstroms (for the band test), and the K dwarf over the Gaia range
X = np.arange(4300, 10100, 40.); o = open('sdss_wide.csv', 'w'); o.write('wavelength,flux1,error1,flux2,error2,kstar\n'); Y = [X]
def step(w, f, iv): return np.array([[(f[m] * iv[m]).sum() / iv[m].sum(), iv[m].sum()**-.5] for m in (abs(w - x) < 20 for x in X)]).T
for n in (5, 6): d = h[n].data; Y += list(step(W, d['FLUX'].astype(float), d['IVAR'].astype(float)))
y = step(w, q[1].data['FLUX'].astype(float), q[1].data['IVAR'].astype(float))[0]; Y.append(y / np.median(y))
for r in zip(*Y): o.write(f'{r[0]:.0f},' + ','.join(f'{v:.4g}' for v in r[1:]) + '\n')
o.close()
# 5. TESS sectors 45, 46 (10-minute images) and 72 (200-second images, here averaged to 10 minutes); stars A and B together
T = np.loadtxt(f'{RAW}/tess.txt')
with open('tess.csv', 'w') as o:
    o.write('sector,btjd,relative_flux\n')
    for s in (45, 46, 72):
        q = T[T[:, 0] == s]; y = q[:, 2]; q = q[abs(y - np.median(y)) < 5 * 1.48 * np.median(abs(y - np.median(y)))]; b = np.floor((q[:, 1] - q[0, 1]) / (600 / 86400) + .5 if s == 72 else np.arange(len(q)))
        for i in np.unique(b): k = b == i; o.write(f'{s},{q[k, 1].mean():.5f},{q[k, 2].mean():.5f}\n')
