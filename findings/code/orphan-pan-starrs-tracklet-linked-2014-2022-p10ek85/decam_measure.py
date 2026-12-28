"""Re-measure the linked DECam positions to reporting standard: Gaia DR3 plate solution of the CCD at the exposure date, trail-matched centroid, errors."""
import sys, json, glob, numpy as np, warnings; sys.path[:0] = ['tess3i', '.']; warnings.filterwarnings('ignore')
from astrom import *; from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time
def measure(o, motion=None):
    """o: dict with path (one-CCD file), x, y (approximate pixel), mjd (mid-exposure), exptime. Returns ra, dec, errors (arcsec), solution quality"""
    h = fits.open(o['path']); H = h[1].header; img = h[1].data.astype(float); w = WCS(H); fw = float(H.get('FWHM', 5)); d, sig = background(img); S = stars(d, sig, fw); yr = Time(o['mjd'], format='mjd').jyear
    rc, dc = w.all_pix2world(img.shape[1] / 2, img.shape[0] / 2, 0); G = gaia(round(float(rc), 3), round(float(dc), 3), 12, yr); G = G[G[:, 2] < 20.7]; sol = solve(S, G, lambda a, b: w.all_world2pix(a, b, 0), float(rc), float(dc), img.shape, search=60)
    if sol is None: return None
    tr = (0., 0.)
    if motion is not None:   # arcsec/h East, North -> pixels during the exposure, through the solution
        r0, d0 = sol['to_sky'](o['x'], o['y']); x2, y2 = sol['to_pix'](r0 + motion[0] * o['exptime'] / 3600 / 3600 / np.cos(np.radians(d0)), d0 + motion[1] * o['exptime'] / 3600 / 3600); tr = (float(x2[0] - o['x']), float(y2[0] - o['y']))
    c = centroid(d, sig, o['x'], o['y'], fw, tr)
    if c is None: return None
    ra, de = sol['to_sky'](c[0], c[1]); r2, d2 = sol['to_sky'](c[0] + 1, c[1]); r3, d3 = sol['to_sky'](c[0], c[1] + 1); cd = np.cos(np.radians(de[0])); J = np.array([[(r2[0] - ra[0]) * cd, (r3[0] - ra[0]) * cd], [d2[0] - de[0], d3[0] - de[0]]]) * 3600
    eE = np.hypot(J[0, 0] * c[4], J[0, 1] * c[5]); eN = np.hypot(J[1, 0] * c[4], J[1, 1] * c[5]); r_old, d_old = w.all_pix2world(c[0], c[1], 0)
    return dict(ra=float(ra[0]), dec=float(de[0]), rmsRA=float(np.hypot(eE, np.hypot(.03, sol['rms'][0] / np.sqrt(sol['n'] / 10)))), rmsDec=float(np.hypot(eN, np.hypot(.03, sol['rms'][1] / np.sqrt(sol['n'] / 10)))), x=float(c[0]), y=float(c[1]), snr=float(c[3]), trail=tr, nstars=sol['n'], fit_rms=sol['rms'], fwhm=fw * .263,
                vs_survey_wcs=[float((ra[0] - r_old) * cd * 3600), float((de[0] - d_old) * 3600)], moved=[float((c[0] - o['x']) * .263), float((c[1] - o['y']) * .263)])
if __name__ == '__main__':
    for n in sys.argv[1:] or '125':
        P = 'results/tess_pilot_chain_%s.json' % n; ST = json.load(open(P)); L = {r['file']: r for r in json.load(open('results/tess_pilot_decam_list.json'))[n]}
        for o in sorted(ST['obs'], key=lambda o: o['mjd']):
            rec = L.get(o['file'], {}); o.setdefault('path', rec.get('path')); o.setdefault('exptime', rec.get('exptime', 90.)); m = measure(o, rec.get('motion') or o.get('motion'))
            if m is None: print('object %s %s: no solution' % (n, o['file'][4:17])); continue
            o['gaia'] = m; print('object %s %s %s: RA %.6f Dec %.6f  +-%.2f" %.2f"  S/N %.0f  %d Gaia stars, fit rms %.3f" %.3f"; minus survey WCS %+.3f" %+.3f"; centroid moved %+.2f" %+.2f"; trail %.1f px' % (n, o['file'][4:17], o['filt'], m['ra'], m['dec'], m['rmsRA'], m['rmsDec'], m['snr'], m['nstars'], *m['fit_rms'], *m['vs_survey_wcs'], *m['moved'], np.hypot(*m['trail'])), flush=True)
        json.dump(ST, open(P, 'w'), indent=1)
