"""make_later.py FOLDER : light at the transient's place in images taken before and after: Hubble F098M of 12 January 2026 (iffugx030_drz.fits, both frames iffugxcpq/iffugxcsq_flt.fits),
Roman F158 and F062 of 12 November 2026 (r01049_p_v02002001002001_149p03x30y43_f158_coadd.asdf and ..1002_.._f062_..) and, for the picture only, Webb F444W of 6 January 2024 and F356W of December 2025.
Images are registered on the Webb F356W source list. Writes later_apertures.npz (transient, mirror place across the galaxy, 300 empty places; nJy) and panels_other.npz."""
import sys, warnings, numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from astropy.table import Table; from scipy.ndimage import gaussian_filter, maximum_filter, map_coordinates; from scipy.spatial import cKDTree
RA, DE = 150.2997821, 2.4189842; HOST = (150.29959713, 2.4192498); D = sys.argv[1] + '/'; cd = np.cos(np.radians(DE))
t = Table.read(D + 'jw05893-o019_t019_nircam_clear-f356w_cat.ecsv'); c = t['sky_centroid']; ra, de = c.ra.deg, c.dec.deg; mag = np.array(t['isophotal_abmag'], float); s0 = (np.hypot((ra - RA) * cd, de - DE) * 3600 < 45); ra, de, mag = ra[s0], de[s0], mag[s0]
SAVE, PANEL = {}, {}; g = np.arange(-40, 41) * .05 / 3600; E_, N_ = np.meshgrid(-g, g); GR, GD = RA + E_.ravel() / cd, DE + N_.ravel()
def panel(im, x, y, k, px): im = np.nan_to_num(im); p = map_coordinates(im - np.median(im), [y, x], order=1).reshape(E_.shape) * k * (.05 / px) ** 2; return (p - np.median(p)).astype(np.float32)      # nJy per 0.05 arcsec pixel
def do(name, im, x0, y0, px, k, X, Y, hx, hy):
    """im cut-out in native units, k = nJy per unit; X,Y catalogue pixels"""
    im = np.nan_to_num(im - np.nanmedian(im)); s = gaussian_filter(im, 1.); sd = 1.4826 * np.median(abs(s - np.median(s))); v, u = np.nonzero((s == maximum_filter(s, 5)) & (s > 6 * sd)); T = cKDTree(np.c_[u, v]); P = np.c_[X, Y]
    d, j = T.query(P); g = (d * px < .3) & (mag < 25); o = np.median(np.c_[u, v][j[g]] - P[g], 0); cen = []
    for a in j[g]:
        a, b = u[a], v[a]
        if 4 < a < im.shape[1] - 5 and 4 < b < im.shape[0] - 5: q = np.clip(im[b - 2:b + 3, a - 2:a + 3], 0, None); yy, xx = np.mgrid[-2:3, -2:3]; cen.append((a + (q * xx).sum() / q.sum(), b + (q * yy).sum() / q.sum()))
        else: cen.append((np.nan, np.nan))
    off = np.array(cen) - P[g]; o = np.nanmedian(off, 0); n = np.isfinite(off).all(1).sum()
    def ap(a, b, r):
        R = int(2.4 / px); i, q = int(round(a)), int(round(b))
        if not (R < i < im.shape[1] - R - 1 and R < q < im.shape[0] - R - 1): return np.nan
        w = im[q - R:q + R + 1, i - R:i + R + 1]; yy, xx = np.mgrid[q - R:q + R + 1, i - R:i + R + 1]; m = np.zeros(w.shape)
        for e in np.arange(-.4, .41, .2):
            for f in np.arange(-.4, .41, .2): m += np.hypot(xx + e - a, yy + f - b) * px < r
        dd = np.hypot(xx - a, yy - b) * px; return ((w - np.median(w[(dd > 1.6) & (dd < 2.4)])) * m / 25).sum() * k
    x, y = x0 + o[0], y0 + o[1]; mx, my = 2 * (hx + o[0]) - x, 2 * (hy + o[1]) - y; rng = np.random.default_rng(3); tt = cKDTree(P + o)
    for r in (.2, .3):
        E = []
        while len(E) < 300:
            a, b = rng.uniform(0, im.shape[1]), rng.uniform(0, im.shape[0])
            if tt.query((a, b))[0] * px > 1: E.append(ap(a, b, r))
        E = np.array(E); E = E[np.isfinite(E)]; z = np.median(E); e = 1.4826 * np.median(abs(E - z)); ee = [ap(a, b, r) / ap(a, b, 1.) for (a, b), m in zip(P + o, mag) if 18.5 < m < 23]; ee = np.array(ee); ee = np.sort(ee[np.isfinite(ee) & (ee > 0) & (ee < 1.2)])[::-1]
        SAVE['%s_r%.1f' % (name[:46], r)] = np.r_[ap(x, y, r), ap(mx, my, r), E]
        print('%-34s px %.3f registered on %d sources (%.2f %.2f arcsec) r=%.1f: transient %.0f +- %.0f nJy, mirror place across the galaxy %.0f, flux share of the 3 most compact bright sources %s' % (name, px, n, *(o * px), r, ap(x, y, r) - z, e, ap(mx, my, r) - z, np.round(ee[:3], 2)), flush=True)
    return o
for f in ('iffugx030_drz.fits', 'iffugxcpq_flt.fits', 'iffugxcsq_flt.fits'):
    h = fits.open(D + f); q = h['SCI'] if 'SCI' in h else h[1]; w = WCS(q.header, h); H0 = h[0].header; g = q.header if 'PHOTFLAM' in q.header else H0; k = g['PHOTFLAM'] * g['PHOTPLAM'] ** 2 / 2.99792458e18 * 1e32
    if not str(q.header.get('BUNIT', '')).upper().endswith('/S'): k /= H0['EXPTIME']
    W = lambda a, b: [np.asarray(z, float) for z in w.all_world2pix(a, b, 0, quiet=True)]
    x, y = W([RA], [DE]); hx, hy = W([HOST[0]], [HOST[1]]); X, Y = W(ra, de); px = np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600; ok = np.isfinite(X) & np.isfinite(Y); print(f, H0['DATE-OBS'], 'MJD %.2f' % H0['EXPSTART'], H0['FILTER'], q.header.get('BUNIT'), H0['EXPTIME'])
    mm = mag.copy(); mag[~ok] = 99; o = do(f, np.array(q.data, float), x[0], y[0], px, k, np.where(ok, X, -99), np.where(ok, Y, -99), hx[0], hy[0]); mag[:] = mm; u, v = W(GR, GD); PANEL[f] = panel(np.array(q.data, float), u + o[0], v + o[1], k, px)
import asdf, roman_datamodels
for f in ('r01049_p_v02002001002001_149p03x30y43_f158_coadd.asdf', 'r01049_p_v02002001001002_149p03x30y43_f062_coadd.asdf'):
    A = asdf.open(D + f, memmap=False, lazy_load=True); r = A['roman']; w = r['meta']['wcs']; W = lambda a, b: [np.asarray(z, float) for z in w.invert(np.asarray(a, float), np.asarray(b, float), with_bounding_box=False)]
    x, y = W([RA], [DE]); hx, hy = W([HOST[0]], [HOST[1]]); X, Y = W(ra, de); a, b = w(np.array([x[0], x[0] + 1]), np.array([y[0], y[0]]), with_bounding_box=False); px = float(np.hypot((a[1] - a[0]) * cd, b[1] - b[0]) * 3600); R = int(40 / px); i, j = max(0, int(x[0]) - R), max(0, int(y[0]) - R)
    d = np.array(r['data'][j:j + 2 * R, i:i + 2 * R]).astype(float); m = r['meta']; print(f, {q: str(m['coadd_info'][q])[:30] for q in ('time_first', 'time_last', 'exposure_time') if 'coadd_info' in m and q in m['coadd_info']}, m.get('unit', ''), d.shape); k = (px / 206265) ** 2 * 1e15; o = do(f[:46], d, x[0] - i, y[0] - j, px, k, X - i, Y - j, hx[0] - i, hy[0] - j); u, v = W(GR, GD); PANEL[f[:46]] = panel(d, u - i + o[0], v - j + o[1], k, px)
for f in ('jw01727-o026_t098_nircam_clear-f444w_i2d.fits', 'jw05893-o019_t019_nircam_clear-f356w_i2d.fits'):
    q = fits.open(D + f, memmap=True)['SCI']; w = WCS(q.header); u, v = w.all_world2pix(GR, GD, 0); a, b = int(u.min()) - 200, int(v.min()) - 200; px = np.sqrt(q.header['PIXAR_A2']); PANEL[f[:46]] = panel(np.array(q.data[b:b + 480, a:a + 480], float), u - a, v - b, (px / 206265) ** 2 * 1e15, px); print(f, q.header.get('DATE-OBS'), fits.getheader(D + f).get('DATE-BEG'))
np.savez_compressed('later_apertures.npz', **{a: np.array(b, np.float32) for a, b in SAVE.items()}); np.savez_compressed('panels_other.npz', **PANEL)
