"""Is there a faint source exactly where the orbit predicts, in an exposure where the normal search (S/N > 7) found nothing? python forced.py OBJECT FILE.fits.fz ...
Filter matched to the predicted trail; the statistic is the strongest filtered value within RAD of the prediction (RAD = 3 sigma of the orbit, at least 1.5").
The same statistic at 4000 random places on the same CCD gives the chance rate (stars included, so it is conservative)."""
import sys, json, numpy as np, warnings; sys.path[:0] = ['tess3i', '.']; warnings.filterwarnings('ignore')
from decam_link import *; from astropy.io import fits; from astropy.wcs import WCS; from scipy import ndimage as ndi
def forced(path, X, cov, t0, seed=1, cap=None, clean=None):
    h = fits.open(path); H = h[1].header; P0 = h[0].header; img = h[1].data.astype(float); w = WCS(H); fw = float(H.get('FWHM', 5)); exp = float(P0['EXPTIME']); mjd = float(P0['MJD-OBS']) + exp / 2 / 86400; ra0, de0, s = predict(X, cov, t0, mjd)
    a = predict(X, cov, t0, mjd - exp / 2 / 86400); b = predict(X, cov, t0, mjd + exp / 2 / 86400); pa = np.array(w.all_world2pix(a[0], a[1], 0), float); pb = np.array(w.all_world2pix(b[0], b[1], 0), float); tr = pb - pa; px, py = [float(v) for v in w.all_world2pix(ra0, de0, 0)]
    bg = ndi.median_filter(img[::4, ::4], 25); bg = ndi.zoom(bg, 4, order=1)[:img.shape[0], :img.shape[1]]; bg = np.pad(bg, ((0, img.shape[0] - bg.shape[0]), (0, img.shape[1] - bg.shape[1])), mode='edge'); d = img - bg
    sg = fw / 2.355; L = np.hypot(*tr); hw = int(3 * sg + L / 2) + 2; Y, Xg = np.mgrid[-hw:hw + 1, -hw:hw + 1]; tk = np.linspace(-.5, .5, max(int(L / (sg / 2)) + 1, 1)); K = sum(np.exp(-((Xg - t * tr[0]) ** 2 + (Y - t * tr[1]) ** 2) / (2 * sg * sg)) for t in tk); K /= np.sqrt((K ** 2).sum())
    mf = ndi.correlate(d, K, mode='constant'); mf /= 1.4826 * np.median(np.abs(mf - np.median(mf))); rad = (max(3 * s, 1.5) if cap is None else cap) / .263; R = int(rad) + 1; yy, xx = np.mgrid[-R:R + 1, -R:R + 1]; disc = np.hypot(xx, yy) <= rad
    def stat(x, y):
        ix, iy = int(round(x)), int(round(y)); c = np.where(disc, mf[iy - R:iy + R + 1, ix - R:ix + R + 1], -99); j = np.unravel_index(c.argmax(), c.shape); return c[j], (j[1] - R) * .263, (j[0] - R) * .263
    if not (R + 20 < px < img.shape[1] - R - 20 and R + 20 < py < img.shape[0] - R - 20): return dict(mjd=mjd, note='prediction too close to the CCD edge (x %.0f y %.0f)' % (px, py))
    v, dx, dy = stat(px, py); rng = np.random.default_rng(seed); nul = np.array([stat(rng.uniform(R + 30, img.shape[1] - R - 30), rng.uniform(R + 30, img.shape[0] - R - 30))[0] for _ in range(4000)]); pc = nc = None
    if clean is not None:   # clean = (catalogue ra, dec, keep-away arcsec, half-size of the catalogue box arcsec): random places with no catalogued fixed source nearby
        cx, cy = w.all_world2pix(clean[0], clean[1], 0); H2 = clean[3] / .263 - R - 20; out = []
        while len(out) < 4000:
            x_, y_ = rng.uniform(max(R + 30, px - H2), min(img.shape[1] - R - 30, px + H2)), rng.uniform(max(R + 30, py - H2), min(img.shape[0] - R - 30, py + H2))
            if np.hypot(cx - x_, cy - y_).min() * .263 > clean[2]: out.append(stat(x_, y_)[0])
        out = np.array(out); pc = float((out >= v).mean()); nc = float(np.percentile(out, 99))
    # flux of the peak in magnitudes, from the header zero point (approximate)
    xk, yk = round(px) + dx / .263, round(py) + dy / .263; rk, dk = w.all_pix2world(xk, yk, 0)
    return dict(p_clean=pc, clean99=nc, x=float(xk), y=float(yk), ra=float(rk), dec=float(dk), ra_pred=ra0, dec_pred=de0, motion=[float((b[0] - a[0]) * np.cos(np.radians(de0)) * 3600 / (exp / 3600)), float((b[1] - a[1]) * 3600 / (exp / 3600))], mjd=mjd, filt=P0.get('FILTER', '?')[:1], exp=exp, s=s, rad=rad * .263, snr=float(v), dx=float(dx), dy=float(dy), p=float((nul >= v).mean()), null_med=float(np.median(nul)), null95=float(np.percentile(nul, 95)), trail=float(L * .263), fwhm=fw * .263)
if __name__ == '__main__':
    n = sys.argv[1]; ST = json.load(open('results/tess_pilot_chain_%s.json' % n)); X, cov, t0 = np.array(ST['X']), np.array(ST['cov']), ST['t0']; out = []
    for f in sys.argv[2:]:
        r = forced(f, X, cov, t0); r['file'] = f.split('/')[-1]; out.append(r)
        if 'note' in r: print('object %s %s: %s' % (n, r['file'][4:17], r['note'])); continue
        print('object %s %s %s %3.0fs: prediction +-%.1f"; strongest filtered signal within %.1f": %.1f sigma at (%+.2f", %+.2f"); random places on this CCD: median %.1f, 95%% below %.1f; chance of this or better at a random place %.4f' % (n, r['file'][4:17], r['filt'], r['exp'], r['s'], r['rad'], r['snr'], r['dx'], r['dy'], r['null_med'], r['null95'], r['p']))
    json.dump(out, open('results/tess_pilot_forced_%s.json' % n, 'w'), indent=1)
