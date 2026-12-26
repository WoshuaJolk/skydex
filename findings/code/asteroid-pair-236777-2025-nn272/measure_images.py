"""Finds and measures the faint source beside asteroid (236777) in the 15 DECam exposures of 19, 21 and 22 April 2015.

usage: python measure_images.py IMAGE_FOLDER [--controls]
IMAGE_FOLDER holds, for every row of frames.csv, two files made from the public NOIRLab archive (listed there by file name and MD5):
  cut_<frame>_<hdu>.fits          the detector that holds the asteroid
  <frame>_multi_dqmask.fits.fz    the data-quality mask of the exposure, with the extension numbers unchanged
Steps, for each night: scale the five exposures to one zero point, subtract their median (the sky that does not move), shift them along the
asteroid's predicted motion, average them. Then fit the asteroid, and fit the faint source with the shape of the asteroid. Offsets are source minus asteroid.
Writes offsets_2015.csv and stamps.csv. With --controls: the same with reversed motion, with the exposures in the wrong order, and with planted sources.
"""
import csv, os, sys, warnings
import numpy as np, sep
from astropy.io import fits
from astropy.wcs import WCS
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import gaussian_filter, map_coordinates, maximum_filter
from scipy.optimize import least_squares
warnings.filterwarnings('ignore')
PIX = 0.263                                   # arcsec per pixel
FOLDER = sys.argv[1]
F = {}
for r in csv.DictReader(open('frames.csv')):
    F.setdefault(r['night'], []).append((r['frame'], int(r['hdu']), float(r['mid_exposure_jd_utc']), float(r['asteroid_ra_deg']), float(r['asteroid_dec_deg'])))

def to_sky(x, y, r0, d0):                     # tangent plane (arcsec, east and north) to degrees
    x, y, r, d = np.radians(np.asarray(x)/3600), np.radians(np.asarray(y)/3600), np.radians(r0), np.radians(d0); q = np.cos(d) - y*np.sin(d)
    return np.degrees(r + np.arctan2(x, q)), np.degrees(np.arctan2(np.sin(d) + y*np.cos(d), np.hypot(x, q)))
def to_plane(ra, de, r0, d0):
    r, d, r0, d0 = map(np.radians, (ra, de, r0, d0)); c = np.sin(d0)*np.sin(d) + np.cos(d0)*np.cos(d)*np.cos(r - r0)
    return np.degrees(np.cos(d)*np.sin(r - r0)/c)*3600, np.degrees((np.cos(d0)*np.sin(d) - np.sin(d0)*np.cos(d)*np.cos(r - r0))/c)*3600

def load(frame, hdu, ra, de, half):
    h = fits.open(f'{FOLDER}/cut_{frame}_{hdu}.fits', memmap=True)[0]; w = WCS(h.header); u, v = w.all_world2pix(ra, de, 0); u, v = int(round(float(u))), int(round(float(v)))
    ny, nx = h.shape; x0, x1, y0, y1 = max(0, u - half), min(nx, u + half), max(0, v - half), min(ny, v + half)
    im = np.array(h.section[y0:y1, x0:x1], dtype='f4'); bad = ~np.isfinite(im)
    with fits.open(f'{FOLDER}/{frame}_multi_dqmask.fits.fz') as m:
        assert m[hdu].header['CCDNUM'] == h.header['CCDNUM']
        bad |= np.isin(m[hdu].data[:, ::-1][y0:y1, x0:x1], (1, 2, 3, 4, 8))      # value 7 marks moving objects and must stay in; the cut-out is mirrored against the mask
    yy, xx = np.ogrid[y0:y1, x0:x1]; bad |= (xx < 12) | (yy < 12) | (xx >= nx - 12) | (yy >= ny - 12)
    return im, bad, w, (x0, y0), h.header['MAGZERO'], h.header['FWHM']

def warp(im, w, o, r0, d0, X, Y, order):
    ny, nx = X.shape; yi, xi = np.arange(0, ny + 16, 16), np.arange(0, nx + 16, 16)
    A, B = np.meshgrid(X[0, 0] + xi*(X[0, 1] - X[0, 0]), Y[0, 0] + yi*(Y[1, 0] - Y[0, 0])); px, py = w.all_world2pix(*to_sky(A, B, r0, d0), 0)
    g = [RectBivariateSpline(yi, xi, q)(np.arange(ny), np.arange(nx)).astype('f4') for q in (py - o[1], px - o[0])]
    return map_coordinates(im, g, order=order, cval=0., output='f4')

def night(n, size=400, sign=1, order=None, plant=(), use=None):
    fr = [f for i, f in enumerate(F[n]) if use is None or i in use]; mid = len(fr)//2; ra = np.array([f[3] for f in fr]); de = np.array([f[4] for f in fr]); r0, d0 = ra[mid], de[mid]
    x = -(np.arange(size) - size//2)*PIX; y = (np.arange(size) - size//2)*PIX; X, Y = np.meshgrid(x, y); S, FW, ZP = [], [], []
    for k, (name, hdu, _, a, d) in enumerate(fr):
        im, bad, w, o, zp, fw = load(name, hdu, a, d, size//2 + 80); FW.append(fw); ZP.append(zp)
        im = im - sep.Background(np.ascontiguousarray(im), mask=np.ascontiguousarray(bad)).back()
        for px, py, mag in plant:
            u, v = w.all_world2pix(*to_sky(px, py, a, d), 0); u, v, s = float(u) - o[0], float(v) - o[1], fw/2.355; j, i = int(round(u)), int(round(v))
            if 10 < j < im.shape[1] - 10 and 10 < i < im.shape[0] - 10:
                yy, xx = np.mgrid[i-9:i+10, j-9:j+10]; im[i-9:i+10, j-9:j+10] += 10**(-.4*(mag - zp))/(2*np.pi*s**2)*np.exp(-((xx - u)**2 + (yy - v)**2)/2/s**2)
        im[bad] = 0; q = warp(im, w, o, r0, d0, X, Y, 3); q[~(warp((~bad).astype('f4'), w, o, r0, d0, X, Y, 1) > .95)] = np.nan; S.append(q*10**(-.4*(zp - 30)))
    S = np.array(S); med = np.nanmedian(S, 0); D = S - med; sig = 1.4826*np.nanmedian(np.abs(D), axis=(1, 2))
    D[:, gaussian_filter(np.nan_to_num(med), 1.5) > 8*np.median(sig)] = np.nan                       # places of bright stars
    ax, ay = to_plane(ra, de, r0, d0); ii = np.arange(len(fr)) if order is None else np.array(order); yy, xx = np.mgrid[0:size, 0:size].astype('f4'); Z = []
    for k in range(len(fr)):
        c = [yy + (ay[ii[k]] - ay[mid])*sign/PIX, xx - (ax[ii[k]] - ax[mid])*sign/PIX]; ok = np.isfinite(D[k])
        z = map_coordinates(np.where(ok, D[k], 0), c, order=1, output='f4'); z[map_coordinates(ok.astype('f4'), c, order=1, output='f4') < .99] = np.nan; Z.append(z)
    Z = np.array(Z); m = np.nanmedian(Z, 0); Zc = np.where(np.abs(Z - m) < np.maximum(5*sig[:, None, None], .6*np.abs(m)), Z, np.nan); wt = (1/sig**2)[:, None, None]
    st = np.nansum(Zc*wt, 0)/np.maximum((np.isfinite(Zc)*wt).sum(0), 1e-9); st[np.isfinite(Z).sum(0) < 3] = np.nan
    s = np.median(FW)/2.355; ok = np.isfinite(st); a = gaussian_filter(np.where(ok, st, 0), s); a[gaussian_filter(ok.astype('f4'), s) < .8] = np.nan
    return dict(st=st, sn=a/(1.4826*np.nanmedian(np.abs(a))), x=x, y=y, t=fr[mid][2], ra=r0, de=d0)

def peaks(R, limit=5.):                       # offsets here are in the tangent plane of the asteroid's predicted place
    q = np.nan_to_num(R['sn'], nan=-9); out = []; f = lambda a, b, c: .5*(a - c)/(a - 2*b + c)
    for i, j in np.argwhere((maximum_filter(q, 9) == q) & (q > limit)):
        if 0 < i < q.shape[0] - 1 and 0 < j < q.shape[1] - 1: out.append((R['x'][0] - (j + f(*q[i, j-1:j+2]))*PIX, R['y'][0] + (i + f(*q[i-1:i+2, j]))*PIX, q[i, j]))
    return sorted(out, key=lambda z: -z[2])

def fit(R, at, shape=None, box=2.6):
    X, Y = np.meshgrid(R['x'], R['y']); m = (np.abs(X - at[0]) < box) & (np.abs(Y - at[1]) < box) & np.isfinite(R['st']); x, y, z = X[m], Y[m], R['st'][m]
    def g(p): u, v = (x - p[0])/p[3], (y - p[1])/p[4]; return p[2]*np.exp(-.5*(u*u + v*v - 2*p[5]*u*v)/(1 - p[5]**2)) + p[6]
    r = least_squares((lambda p: g(p) - z) if shape is None else (lambda p: g([*p[:3], *shape, p[3]]) - z), [*at, np.nanmax(z)] + ([.45, .45, 0, 0] if shape is None else [0]))
    return r.x, np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac)))*np.std(r.fun)

if __name__ == '__main__' and '--controls' not in sys.argv:
    out = csv.writer(open('offsets_2015.csv', 'w'), lineterminator='\n'); st = csv.writer(open('stamps.csv', 'w'), lineterminator='\n')
    out.writerow('night mid_jd_utc asteroid_ra_deg asteroid_dec_deg east_arcsec north_arcsec err_east err_north signal_to_noise mag_fainter err_mag'.split()); st.writerow(['night', 'north_arcsec'] + ['%.2f' % (-(j - 76)*PIX) for j in range(153)])
    for n in F:
        R = night(n); a, ea = fit(R, (0, 0)); b, eb = fit(R, (-13, 11.5), a[3:6]); near = min(peaks(R, 4), key=lambda p: np.hypot(p[0] - b[0], p[1] - b[1]))
        row = [n, '%.7f' % R['t'], '%.7f' % R['ra'], '%.7f' % R['de'], *('%.3f' % v for v in (b[0] - a[0], b[1] - a[1], np.hypot(ea[0], eb[0]), np.hypot(ea[1], eb[1]))), '%.1f' % near[2], '%.2f' % (-2.5*np.log10(b[2]/a[2])), '%.2f' % (1.0857*eb[2]/b[2])]
        out.writerow(row); print(*row, '| separation %.2f arcsec, direction %.1f deg east of north' % (np.hypot(b[0] - a[0], b[1] - a[1]), np.degrees(np.arctan2(b[0] - a[0], b[1] - a[1])) % 360))
        c = len(R['x'])//2; q = R['st'][c-76:c+77, c-76:c+77]; s = 1.4826*np.nanmedian(np.abs(q)); [st.writerow([n, '%.2f' % ((i - 76)*PIX)] + ['' if not np.isfinite(v) else '%.1f' % (v/s) for v in q[i]]) for i in range(153)]
elif __name__ == '__main__':
    g = np.random.default_rng(7); L = {}
    for n in F:
        far = lambda P: [p for p in P if np.hypot(p[0], p[1]) > 4]; L[n] = far(peaks(night(n, 800))); rev = peaks(night(n, 800, sign=-1)); mix = peaks(night(n, 800, order=[1, 3, 2, 4, 0]))
        print(n, 'peaks over S/N 5 (over 9) besides the asteroid: real motion %d (%d), reversed %d (%d), wrong order %d (%d)' % tuple(v for P in (L[n], rev, mix) for v in (len(P), sum(p[2] > 9 for p in P))))
        for mag in (23., 23.5, 24.):
            pl = [(float(a), float(b), mag) for a, b in g.uniform(-85, 85, (25, 2))]; P = peaks(night(n, 800, plant=pl)); print('   planted at %.1f: %d of 25 found' % (mag, sum(min(np.hypot(p[0] - a, p[1] - b) for p in P) < .5 for a, b, _ in pl)))
    d = lambda p, q: np.hypot(p[0] - q[0], p[1] - q[1])
    print('same place on all three nights, within 3 arcsec:', [tuple(round(float(v), 2) for v in p) for p in L['19'] for q in L['21'] for r in L['22'] if d(p, q) < 3 and d(p, r) < 3])
