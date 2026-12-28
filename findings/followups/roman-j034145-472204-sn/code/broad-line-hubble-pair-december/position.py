"""Where does the varying light sit? Usage: position.py CUTOUT_DIR HUBBLE_F555W HUBBLE_F814W OUT.csv
The Roman cut-outs of step 1 are averaged north-up for each filter and date. Roman and Hubble (2013, programme 13364) are tied by the scene within 6.5 arcsec, the object itself left out.
Then the centre of the light lost between 5 and 16 November is measured against star A."""
import glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.optimize import least_squares, minimize
from roman_photometry import CD, DE0, RA0, load

P, H = .055, 125
j, i = np.meshgrid(np.arange(-H, H + 1), np.arange(-H, H + 1))
E, N = -j*P, i*P                                                                # arcsec from star A by coordinates
R = np.hypot(E, N)


def stack(band, date):
    im = []
    for f in sorted(glob.glob(os.path.join(sys.argv[1], 'r01089%s*_%s.npz' % (('03', '05', '06')[date], band)))):
        d, bad, to_px, _, _ = load(f)
        x, y = to_px(E.ravel(), N.ravel())
        v = map_coordinates(np.where(bad, 0, d), [y, x], order=3, cval=np.nan).reshape(E.shape)
        b = map_coordinates(bad.astype(float), [y, x], order=1, cval=1).reshape(E.shape)
        v[b > .05] = np.nan
        im.append(v - np.nanmedian(v))
    return np.nanmedian(np.array(im), 0)


def frame(fn):
    h = fits.open(fn)
    e = h['SCI']
    g = lambda t: e.header.get(t, h[0].header.get(t))
    return np.nan_to_num(np.array(e.data, float))*g('PHOTFLAM')*g('PHOTPLAM')**2/2.998e18*1e29, WCS(e.header)


def small(im):                                                                  # small structure only
    q = np.where(np.isfinite(im), im, np.nanmedian(im))
    return gaussian_filter(q, .8) - gaussian_filter(q, 8)


v5, _ = frame(sys.argv[2])
i8, wcs = frame(sys.argv[3])
clean = np.minimum(i8, 4*np.maximum(v5, 0) + .01)                               # a cosmic ray is in one filter only; both cut-outs share one pixel grid
blurred = {s: gaussian_filter(clean, s) for s in (1.6, 2.2, 2.8)}


def hubble(a, b, s):
    x, y = wcs.all_world2pix(RA0 + (E - a)/3600/CD, DE0 + (N - b)/3600, 0)
    return small(map_coordinates(blurred[s], [y, x], order=1))


def centre(im, hw=4):
    y, x = np.unravel_index(np.where(np.hypot(E - .1, N - .05) < .3, im, -1e9).argmax(), im.shape)
    q, e, n = (t[y-hw:y+hw+1, x-hw:x+hw+1] for t in (im, E, N))

    def f(p):
        a = np.stack([np.exp(-((e - p[0])**2 + (n - p[1])**2)/2/p[2]**2).ravel(), np.ones(q.size)], 1)
        return q.ravel() - a@np.linalg.lstsq(a, q.ravel(), rcond=None)[0]
    return least_squares(f, [E[y, x], N[y, x], .07], bounds=([-.5, -.5, .04], [.7, .6, .2])).x


with open(sys.argv[4], 'w') as out:
    out.write('filter,east_arcsec,north_arcsec\n')
    for band in ('f062', 'f087', 'f106', 'f129', 'f158'):
        a, b = stack(band, 0), stack(band, 1)
        ok = (R < 6.5) & (R > .4) & np.isfinite(a) & np.isfinite(b)
        t = small(a)[ok]
        best = (-1,)
        for s in blurred:
            cc = lambda x, y: np.corrcoef(np.arcsinh(hubble(x, y, s)[ok]/.004), np.arcsinh(t/np.std(t)*2))[0, 1]
            q = max((cc(x, y), x, y) for x in np.arange(-.3, .55, .12) for y in np.arange(-.3, .45, .12))
            m = minimize(lambda p: -cc(*p), q[1:], method='Nelder-Mead', options=dict(xatol=.002, fatol=1e-6, initial_simplex=[q[1:], (q[1] + .05, q[2]), (q[1], q[2] + .05)]))
            if -m.fun > best[0]:
                best = (-m.fun, m.x)
        k = np.linalg.lstsq(np.stack([b[ok], np.ones(ok.sum())], 1), a[ok], rcond=None)[0][0]    # brightness scale from the surroundings
        c = centre(a - k*b)[:2] - best[1]
        print(band, 'Roman minus Hubble frame E %.3f N %.3f; lost light minus star A E %+.3f N %+.3f' % (*best[1], *c), flush=True)
        out.write('%s,%.3f,%.3f\n' % (band, *c))
