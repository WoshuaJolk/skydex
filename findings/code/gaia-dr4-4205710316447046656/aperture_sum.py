"""The fade without separating the stars: all light inside a circle around the star (it holds the neighbour too), against the same circle on other stars.
The neighbours are steady, so the light missing from the circle is missing from the star, whatever the star profile.

    uv run --with numpy,pandas,scipy,astropy python aperture_sum.py CUTOUTS OUT        CUTOUTS as in star_fit.py; writes OUT/aperture_seasons.csv"""
import numpy as np, pandas as pd, glob, sys, os, warnings
from astropy.io import fits
from astropy.wcs import WCS
warnings.simplefilter('ignore'); HERE = os.path.dirname(os.path.abspath(__file__)); T = 4205710316447046656
s = pd.read_csv(HERE + '/field_stars.csv'); c = np.cos(np.radians(-6.5155)); X = np.c_[s.ra*c, s.dec]*3600; it = s.index[s.source_id == T][0]
d = np.hypot(*(X - X[it]).T); cmp = list(s.index[(s.G < 18.6) & (d < 50) & (d > 11)]); RAD = (4.5, 6.0)       # pixels of 1.01 arcsec
F0 = lambda m: 10**(-.4*(m - 23.9))


def circle(im, x, y, r):
    a, b = int(round(x)), int(round(y)); h = int(r) + 2; w = im[max(b-h, 0):b+h+1, max(a-h, 0):a+h+1]
    if w.shape != (2*h+1, 2*h+1) or not np.isfinite(w).all(): return np.nan
    k = (np.arange((2*h+1)*5) + .5)/5 - .5 - h; yy, xx = np.meshgrid(k, k, indexing='ij'); return (w*(np.hypot(xx - x + a, yy - y + b) < r).reshape(2*h+1, 5, 2*h+1, 5).mean((1, 3))).sum()


def share(off, r, fwhm, be=3.):                        # part of a Moffat star at distance off that falls inside the circle
    al = fwhm/2/np.sqrt(2**(1/be) - 1); k = np.arange(-r + .05, r, .1); xx, yy = np.meshgrid(k, k); u = np.hypot(xx, yy) < r
    return ((be-1)/np.pi/al**2*(1 + ((xx[u]-off)**2 + yy[u]**2)/al**2)**-be).sum()*.01


rows = []
for f in sorted(glob.glob(sys.argv[1] + '/*_sciimg.fits')):
    if '_zi_' in f: continue
    with fits.open(f) as h: k = next(q for q in h if q.data is not None); im = k.data.astype(float); hd = k.header
    im[im < -200] = np.nan; im -= np.nanmedian(im); jd = float(hd['OBSJD']); yr = 2000 + (jd - 2451545)/365.25
    x, y = WCS(hd).all_world2pix(np.c_[s.ra + (yr-2016)*s.pmra.fillna(0)/3.6e6/c, s.dec + (yr-2016)*s.pmdec.fillna(0)/3.6e6], 0).T
    for r in RAD: rows.append([f.split('_z')[-1][0], yr, r] + [circle(im, x[i], y[i], r) for i in [it] + cmp])
a = pd.DataFrame(rows, columns=['band', 'yr', 'r', 'star'] + cmp); rng = np.random.default_rng(1); out = []
for (b, r), q in a.groupby(['band', 'r']):
    L = np.log(q[cmp].where(q[cmp] > 0)); L = L.loc[:, L.notna().mean() > .95]; z = pd.Series(0., index=L.index)
    for _ in range(8):                                 # zero point of each picture from the steadiest circles
        mu = L.sub(z, axis=0).median(); R = L.sub(mu).sub(z, axis=0); sc = 1.4826*R.abs().median(); L = L.loc[:, sc < max(.03, 1.5*sc.median())]; z = z + R[L.columns].median(axis=1)
    m = s['ps_' + b]; col = (s.ps_g - s.ps_r); E = [share(o, r, 2.05) for o in np.arange(0, r + 6, .25)]; k = []
    for i in L.columns:                                # counts per microjansky: what Pan-STARRS says should be inside each circle
        o = np.hypot(*(X - X[i]).T)/1.01; u = (o < r + 5.5) & m.notna(); k.append(np.exp(mu[i])/(F0(m[u])*np.interp(o[u], np.arange(0, r + 6, .25), E)).sum())
    kk = np.median(k); v = q.star*np.exp(-z)/kk; Y = q.yr.astype(int); pre = v[q.yr < 2018.644]
    print(b, r, 'comparison circles', len(k), 'scatter of the scale %.3f' % (1.4826*np.median(abs(np.array(k)/kk - 1))), 'pictures', len(v))
    boot = lambda w: np.median(rng.choice(w, (500, len(w))), axis=1).std()
    for t in range(2019, 2027): w = v[Y == t].dropna(); out.append((b, r, t, len(w), round(pre.median() - w.median(), 2), round(np.hypot(boot(pre.dropna()), boot(w)), 2)))
pd.DataFrame(out, columns='band radius_px year pictures missing_ujy error_ujy'.split()).to_csv(sys.argv[2] + '/aperture_seasons.csv', index=False)
