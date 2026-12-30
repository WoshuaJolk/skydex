"""make_hubble.py FOLDER : cuts small stamps out of the eight public Hubble frames (program 17802, ACS/WFC, *_flc.fits) at the transient and at compact
comparison galaxies, after placing every frame on the positions of the Webb F115W source list (jw05893-o019_t019_nircam_clear-f115w_cat.ecsv).
Both kinds of file are in the public bucket stpubdata.s3.amazonaws.com (hst/public/jffu/, jwst/public/jw05893/). Writes hubble_stamps.npz."""
import sys, warnings, numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from astropy.table import Table
from scipy.ndimage import gaussian_filter, maximum_filter, median_filter, minimum_filter, map_coordinates; from scipy.spatial import cKDTree
RA, DE = 150.2997821, 2.4189842; H = 15
VISITS = {'F606W': [('jffufcd7q', 'jffufcdaq'), ('jffufuqjq', 'jffufuqmq')], 'F435W': [('jffufcddq', 'jffufcdhq'), ('jffufuqsq', 'jffufuqwq')]}
D = sys.argv[1] + '/'
t = Table.read(D + 'jw05893-o019_t019_nircam_clear-f115w_cat.ecsv'); c = t['sky_centroid']; ra, de = c.ra.deg, c.dec.deg
sep = np.hypot((ra - RA) * np.cos(np.radians(DE)), de - DE) * 3600; mag = np.array(t['isophotal_abmag'], float); smaj = np.array(t['semimajor_sigma'].value, float)
use = (sep < 90) & (mag < 26.3); ra, de, sep, mag, smaj = ra[use], de[use], sep[use], mag[use], smaj[use]
def frame(name):
    h = fits.open(D + name + '_flc.fits', memmap=True)
    for e in (1, 4):
        w = WCS(h[e].header, h); x, y = w.all_world2pix(RA, DE, 0, quiet=True)
        if 40 < x < 4056 and 40 < y < 2008: break
    im = np.array(h[e].data, np.float32); dq = np.array(h[e + 2].data); q = h[e].header
    nJy = q['PHOTFLAM'] * q['PHOTPLAM'] ** 2 / 2.99792458e18 * 1e32 / h[0].header['EXPTIME']      # nJy per electron
    X, Y = w.all_world2pix(ra, de, 0, quiet=True)
    bg = median_filter(im[::8, ::8], 25).repeat(8, 0).repeat(8, 1)[:im.shape[0], :im.shape[1]]
    s = gaussian_filter(im - bg, 1.2); sd = 1.4826 * np.median(abs(s - np.median(s))); v, u = np.nonzero((s == maximum_filter(s, 7)) & (s > 7 * sd))
    P = np.c_[X, Y]; tree = cKDTree(np.c_[u, v]); d = [(u[j] - a, v[j] - b) for a, b in P if 20 < a < 4076 and 20 < b < 2028 for j in tree.query_ball_point((a, b), 9)]
    d = np.array(d, float); n = np.array([len(z) for z in cKDTree(d).query_ball_point(d, .8)]); m = d[n.argmax()]; m = d[np.hypot(*(d - m).T) < .8].mean(0)
    B = np.c_[np.ones(len(X)), (X - x) / 1000, (Y - y) / 1000]; M = np.zeros((3, 2)); M[0] = m; r = 1.6
    cen = {}
    def centroid(j):
        if j not in cen:
            a, b = u[j], v[j]
            if not (8 < a < 4088 and 8 < b < 2040): cen[j] = (np.nan, np.nan)
            else:
                k = np.clip((im - bg)[b - 3:b + 4, a - 3:a + 4], 0, None); yy, xx = np.mgrid[-3:4, -3:4]; g = k * np.exp(-(xx ** 2 + yy ** 2) / 6); cen[j] = (a + (g * xx).sum() / g.sum(), b + (g * yy).sum() / g.sum())
        return cen[j]
    for _ in range(10):
        q_, j = tree.query(P + B @ M); k = (q_ < r) & (X > 10) & (X < 4086) & (Y > 10) & (Y < 2038) & (sep > .5)          # the transient itself is left out
        C = np.array([centroid(a) if b else (np.nan, np.nan) for a, b in zip(j, k)]); k &= np.isfinite(C[:, 0]); R = C - P
        M = np.linalg.lstsq(B[k], R[k], rcond=None)[0]; r = max(.9, r * .8)
    res = (R - B @ M)[k]; err = res.std() * np.sqrt(np.linalg.inv(B[k].T @ B[k])[0, 0]); W = np.linalg.inv(w.pixel_scale_matrix) if 0 else w.pixel_scale_matrix * 3600
    print('%s MJD %.3f: %d sources, shift at the transient %.2f %.2f pixels = %+.3f %+.3f arcsec (E, N), +- %.2f pixels' % (name, h[0].header['EXPSTART'], k.sum(), *M[0], *(W @ M[0]), err), flush=True)
    f = lambda a, b: tuple(np.ravel(z)[0] for z in w.all_world2pix(a, b, 0, quiet=True))
    def place(a, b):
        p = np.array(f(a, b)); return p + np.array([1, (p[0] - x) / 1000, (p[1] - y) / 1000]) @ M
    g = np.arange(-40, 41) * .05 / 3600; E_, N_ = np.meshgrid(-g, g); px, py = w.all_world2pix(RA + E_.ravel() / np.cos(np.radians(DE)), DE + N_.ravel(), 0, quiet=True)      # 4 arcsec picture, north up, east left
    q = np.c_[np.ones(px.size), (px - x) / 1000, (py - y) / 1000] @ M; panel = map_coordinates(im, [py + q[:, 1], px + q[:, 0]], order=1).reshape(E_.shape); panel = (panel - np.median(panel)) * nJy
    return dict(im=im, dq=dq, place=place, nJy=nJy, mjd=h[0].header['EXPSTART'], shift=W @ M[0], panel=panel)
def stamp(F, a, b):
    x, y = F['place'](a, b); i, j = int(round(x)), int(round(y))
    if not (H < i < 4095 - H and H < j < 2047 - H): return None
    return np.rint(F['im'][j - H:j + H + 1, i - H:i + H + 1]), (x - i, y - j), (F['dq'][j - H:j + H + 1, i - H:i + H + 1] & 4096) > 0
out, panels = {}, {}
nn = cKDTree(np.c_[(ra - RA) * np.cos(np.radians(DE)), de - DE] * 3600)
alone = nn.query(np.c_[(ra - RA) * np.cos(np.radians(DE)), de - DE] * 3600, k=2)[0][:, 1] > 1.2
for filt, vis in VISITS.items():
    F = [frame(n) for v in vis for n in v]; S, O, Q, K = [], [], [], []
    for v in (0, 1):                                                                                  # picture of a visit: mean of its two frames, cosmic-ray pixels taken from the other frame
        a, b = F[2 * v]['panel'], F[2 * v + 1]['panel']; sd = 1.4826 * np.median(abs(a - np.median(a))); hit = lambda p, q: maximum_filter((p - q > 4 * sd + 1.5 * np.maximum(maximum_filter(q, 3) - q, q - minimum_filter(q, 3))).astype(int), 3) > 0
        ha, hb = hit(a, b), hit(b, a); panels['%s_%d' % (filt, v + 1)] = ((np.where(ha, b, a) + np.where(hb, a, b)) / 2).astype(np.float32)
    cand = [(-1, RA, DE)] + [(i, ra[i], de[i]) for i in np.argsort(sep) if sep[i] > 1.5 and alone[i] and mag[i] < 25.5]
    for i, a, b in cand:
        z = [stamp(f, a, b) for f in F]
        if any(q is None for q in z): continue
        yy, xx = np.mgrid[-H:H + 1, -H:H + 1]
        fl = [((q[0] - np.median(q[0])) * (np.hypot(xx - q[1][0], yy - q[1][1]) < 4)).sum() * f['nJy'] for q, f in zip(z, F)]
        if i >= 0 and not 100 < np.median(fl) < 2500: continue
        S.append([q[0] for q in z]); O.append([q[1] for q in z]); Q.append([q[2] for q in z]); K.append((a, b, i >= 0 and mag[i], i >= 0 and smaj[i]))
        if len(S) > (60 if filt == 'F606W' else 40): break
    out.update({filt + '_e': np.clip(np.array(S), -3000, 32000).astype(np.int16), filt + '_xy': np.array(O, np.float32), filt + '_crflag': np.packbits(np.array(Q)), filt + '_radec': np.array(K), filt + '_nJy_per_e': np.array([f['nJy'] for f in F]),
                filt + '_mjd': np.array([f['mjd'] for f in F]), filt + '_shift': np.array([f['shift'] for f in F])}); print(filt, 'stamps', np.array(S).shape, 'min', np.array(S).min(), 'max', np.array(S).max())
np.savez_compressed('hubble_stamps.npz', **out); np.savez_compressed('panels_hubble.npz', **panels)
