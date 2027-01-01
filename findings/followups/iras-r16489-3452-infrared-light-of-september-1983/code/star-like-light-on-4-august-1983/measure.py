"""Measures the light on the four photographs. Needs numpy, scipy, astropy and the cutouts, which are not attached: Harvard's service gives them
(https://dasch.cfa.harvard.edu/dr7/web-apis/, "cutout", solution 0), and a list of Gaia stars (ra, dec, phot_g_mean_mag, phot_bp_mean_mag, phot_rp_mean_mag).
python3 measure.py FOLDER_OF_CUTOUTS GAIA.csv OUT.csv      cutouts named PLATE_FIELD.json; field "spot" lies on the light, n, s, e, w 25 arcminutes beside it"""
import base64, csv, gzip, io, json, os, sys, numpy as np
from astropy.io import fits; from astropy.wcs import WCS; from scipy import ndimage as nd
CUT, GAIA, OUT = sys.argv[1:4]; S = (253.045217, -34.963569); DOT = 1.44; COS = np.cos(np.radians(S[1]))         # S = place in Harvard's own list of the blue photograph
g = np.array([[float(r[k] or 'nan') for k in ('ra', 'dec', 'phot_g_mean_mag', 'phot_bp_mean_mag', 'phot_rp_mean_mag')] for r in csv.DictReader(open(GAIA))])
c = np.where(np.isfinite(g[:, 3] - g[:, 4]), g[:, 3] - g[:, 4], 1.); YELLOW = g[:, 2] + .027 - .0142 * c + .2156 * c ** 2 - .0143 * c ** 3; BLUE = YELLOW + c / 1.24      # rough magnitudes from Gaia's
R = []; PLATES = dict(dsb01074=['spot'], dsb01084=['spot', 'n', 's'], dsr00625=['spot', 'n', 's'], dsr00626=['spot', 'n', 's', 'e', 'w'])
for plate, fields in PLATES.items():
    m, deep, top = (BLUE, 15.2, 13.6) if plate[2] == 'b' else (YELLOW, 13.6, 12.)
    for field in fields:
        h = fits.open(io.BytesIO(gzip.decompress(base64.b64decode(json.load(open(os.path.join(CUT, f'{plate}_{field}.json'))))))); a = np.squeeze(h[0].data).astype(float); w = WCS(h[0].header).celestial
        ok = np.isfinite(a) & (a != 0); a = np.where(ok, a, np.median(a[ok])); bg = nd.zoom(nd.median_filter(a[::4, ::4], 61), 4, order=1); n = min(bg.shape[0], a.shape[0]); p = nd.gaussian_filter(a[:n, :n] - bg[:n, :n], 15 / DOT)      # ground off, smoothed by 15 arcsec
        p /= 1.4826 * np.median(abs(p - np.median(p))); yy, xx = np.mgrid[:n, :n]; X, Y = w.all_world2pix(g[:, 0], g[:, 1], 0); sx, sy = (float(v) for v in w.all_world2pix(*S, 0))
        near = [i for i in np.where((X > 40) & (X < n - 40) & (Y > 40) & (Y < n - 40) & (m < deep))[0]]; alone = [i for i in near if m[i] < top and np.hypot(X[i] - sx, Y[i] - sy) * DOT > 120 and not any(j != i and np.hypot(X[j] - X[i], Y[j] - Y[i]) < 45 and m[j] < m[i] + 1 for j in near)]
        def peak(x, y, r):
            """strongest dot within r arcsec and the middle of the light around it"""
            d = np.where(np.hypot(xx - x, yy - y) <= r / DOT, p, -1e9); py, px = np.unravel_index(d.argmax(), d.shape); v = np.clip(p, 0, None) * (np.hypot(xx - px, yy - py) <= 30 / DOT); return p[py, px], (v * xx).sum() / v.sum(), (v * yy).sum() / v.sum()
        u = max(((np.mean([min(p[int(Y[i]) + b, int(X[i]) + a], 15) for i in alone if 62 < X[i] < n - 62 and 62 < Y[i] < n - 62] or [-9]), a, b) for a in range(-60, 61, 3) for b in range(-60, 61, 3)))[1:] if len(alone) > 2 else (0, 0)
        def row(kind, i, v, x, y, X0, Y0): R.append([plate, field, kind, '' if i is None else round(float(m[i]), 2), round(float(v), 1)] + ([round(float(-(x - X0) * DOT), 1), round(float((y - Y0) * DOT), 1)] if x is not None else ['', '']))
        for i in alone: row('star', i, *peak(X[i] + u[0], Y[i] + u[1], 35), X[i], Y[i])
        if field != 'spot': continue
        s = np.array([r[5:7] for r in R if r[0] == plate and r[1] == 'spot' and r[2] == 'star' and r[4] > 3]); e, no = np.median(s, 0); qx, qy = sx - e / DOT, sy + no / DOT
        v, x, y = peak(qx, qy, 45); row('light', None, v, x, y, sx, sy); rng = np.random.default_rng(1983); k = 0
        while k < 300:
            x, y = rng.uniform(60, n - 60, 2)
            if np.hypot(x - qx, y - qy) * DOT < 160 or any(np.hypot(X[i] - sx + qx - x, Y[i] - sy + qy - y) * DOT < 110 and m[i] < deep - 1.1 for i in near): continue
            row('empty', None, peak(x, y, 45)[0], None, None, 0, 0); k += 1
csv.writer(open(OUT, 'w', newline=''), lineterminator='\n').writerows([['photograph', 'field', 'what', 'magnitude_today', 'strength', 'east_arcsec', 'north_arcsec']] + R); print(len(R), 'rows')
