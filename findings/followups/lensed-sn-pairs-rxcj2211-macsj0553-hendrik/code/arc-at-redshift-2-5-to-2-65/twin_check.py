"""MACS J0553.4-3342: does point B have a twin on the southern half of the arc?

python3 twin_check.py frames   measures how far each picture of 2025 lies from the one of 2024
                               (centers of small sources within 20 arcseconds) and writes offsets.csv.
                               Reads about 360 MB of public Webb mosaics.
python3 twin_check.py          subtracts 2025 from 2024, once as the archive serves the pictures and once
                               lined up with offsets.csv, and looks for points on the southern half. Writes scan.csv, points.csv
                               and twin_check.webp into the folder where it is started. Reads about 90 MB.

Needs numpy, scipy, astropy, matplotlib and pillow. Mosaics: Webb programs 5594 and 6882, read by byte ranges.
Coordinates: arcseconds from RA 88.36940, Dec -33.70500 in the 2024 pictures; x to the west, y to the north.
"""
import csv, os, sys, time, urllib.request, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates, maximum_filter
from scipy.optimize import nnls
warnings.filterwarnings('ignore')

BASE = 'https://stpubdata.s3.amazonaws.com/jwst/public/'
HERE = os.path.dirname(os.path.abspath(__file__))
CENTER = (88.36940, -33.70500)
NEW, OLD = 'jw05594-o055_t057', 'jw06882-o023_t023'                     # 31 October 2024, 29 December 2025
A, B = (88.369421, -33.705040), (88.369265, -33.704526)                 # from the page
KNOT_N, KNOT_S = (88.3692959, -33.7043710), (88.3696681, -33.7057263)   # the two end knots of the arc
PAGE = {'f322w2': (397.2, 118.0), 'f150w2': (89.3, 34.8)}               # the page's light of A and B, nJy
SETS = {'f322w2': ('f277w', 'f300m', 'f356w', 'f410m'), 'f150w2': ('f115w', 'f150w', 'f200w', 'f210m')}
STEP = .02
x = np.arange(-2, 2 + STEP / 2, STEP)
y = np.arange(-3.6, 3.6 + STEP / 2, STEP)
X, Y = np.meshgrid(x, y)


def get(key, a, b):
    for _ in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(BASE + key, headers={'Range': f'bytes={a}-{b-1}'}), timeout=120).read()
        except Exception:
            time.sleep(3)
    raise RuntimeError('no answer from the archive')


def header(key, start):
    d = b''
    while True:
        d += get(key, start + len(d), start + len(d) + 57600)
        for j in range(0, len(d) - 2879, 2880):
            if any(d[j + c:j + c + 80].startswith(b'END     ') for c in range(0, 2880, 80)):
                return fits.Header.fromstring(d[:j + 2880].decode('latin1')), start + j + 2880


def piece(root, band, half):
    """Square piece of a mosaic around CENTER, nJy per pixel, with its sky frame and first pixel."""
    key = f'{root[:7]}/L3/t/{root[8:12]}/{root}_nircam_clear-{band}_i2d.fits'
    _, o = header(key, 0)
    h, o = header(key, o)
    w, nx, ny, scale = WCS(h), h['NAXIS1'], h['NAXIS2'], h['PIXAR_A2'] ** .5
    cx, cy = (float(v) for v in w.all_world2pix(*CENTER, 0))
    n = int(half / scale); x0, y0 = max(0, round(cx) - n), max(0, round(cy) - n)
    d = np.frombuffer(get(key, o + y0 * nx * 4, o + min(ny, y0 + 2 * n + 1) * nx * 4), '>f4').reshape(-1, nx)[:, x0:x0 + 2 * n + 1]
    return np.nan_to_num(d.astype(float)) * h['PIXAR_SR'] * 1e15, w, x0, y0, scale


def on_grid(p, move=(0, 0)):
    """The piece on the common grid, nJy per grid cell; move = its offset from the 2024 picture (west, north)."""
    d, w, x0, y0, scale = p
    px, py = w.all_world2pix(CENTER[0] - (X + move[0]) / 3600 / np.cos(np.radians(CENTER[1])), CENTER[1] + (Y + move[1]) / 3600, 0)
    return map_coordinates(d, [py - y0, px - x0], order=1) * (STEP / scale) ** 2


def xy(p):
    return -(p[0] - CENTER[0]) * 3600 * np.cos(np.radians(CENTER[1])), (p[1] - CENTER[1]) * 3600


def sources(p, most=150):
    """Centers of the brightest small sources in a piece."""
    d, w, x0, y0, scale = p
    g = gaussian_filter(d, 1.2) - gaussian_filter(d, 5); top = g == maximum_filter(g, size=int(.6 / scale) | 1)
    top[:15] = top[-15:] = 0; top[:, :15] = top[:, -15:] = 0
    j, i = np.where(top); best = np.argsort(-g[j, i])[:most]; out = []; r = int(.12 / scale) + 1; yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    for v, u in zip(j[best], i[best]):
        q = np.clip(g[v - r:v + r + 1, u - r:u + r + 1], 0, None)
        out.append(xy([float(c) for c in w.all_pix2world(x0 + u + (q * xx).sum() / q.sum(), y0 + v + (q * yy).sum() / q.sum(), 0)]))
    return np.array(out)


def frames():
    rows = []
    for band, olds in SETS.items():
        P = sources(piece(NEW, band, 20))
        for f in olds:
            Q = sources(piece(OLD, f, 20)); D = []
            for p in P:
                r = np.hypot(*(Q - p).T); i = r.argmin()
                if r[i] < .25 and np.sum(r < .6) == 1: D.append(Q[i] - p)
            D = np.array(D); m = np.median(D, 0); s = 1.4826 * np.median(abs(D - m), 0)
            rows.append((band, f, *np.round(m, 3), *np.round(s, 3), len(D))); print(*rows[-1], flush=True)
    with open('offsets.csv', 'w', newline='') as f:
        q = csv.writer(f); q.writerow(['picture_2024', 'picture_2025', 'moved_west_arcsec', 'moved_north_arcsec', 'scatter_west', 'scatter_north', 'sources']); q.writerows(rows)


if sys.argv[1:] == ['frames']:
    frames(); sys.exit()

OFFSET = {(r['picture_2024'], r['picture_2025']): (float(r['moved_west_arcsec']), float(r['moved_north_arcsec'])) for r in csv.DictReader(open(os.path.join(HERE, 'offsets.csv')))}
a, b, n, s = (np.array(xy(p)) for p in (A, B, KNOT_N, KNOT_S))


def point(d, p):
    """Light within 0.10 arcsec minus the local ring from 0.18 to 0.30."""
    r = np.hypot(X - p[0], Y - p[1]); c = r < .10
    return d[c].sum() - np.median(d[(r > .18) & (r < .30)]) * c.sum()


def around(d, p, r):
    """Brightest point within r of a place."""
    return max(point(d, (p[0] + i, p[1] + j)) for i in np.arange(-r, r + .01, .05) for j in np.arange(-r, r + .01, .05) if i * i + j * j < r * r + 1e-3)


def ridge(t):
    """Middle line of the southern half of the arc."""
    return np.array([np.interp(t, [-3.07, -2.61, -1.75, -1.0, -.75], [-.88, -.78, -.62, -.47, -.25]), t])


def brightest(d, t):
    """Brightest point in a strip 0.5 arcsec wide across the ridge at this height."""
    q = ridge(t); return max((point(d, (q[0] + o, t)), q[0] + o) for o in np.arange(-.25, .26, .05))


T = np.array(ridge(s[1] + (n[1] - b[1])))    # B's mirror place: as far from the southern knot as B is from the northern one
scans, points, keep = [], [], {}
for band, olds in SETS.items():
    new = on_grid(piece(NEW, band, 5)); pieces = [piece(OLD, f, 5) for f in olds]
    far = (np.hypot(X - a[0], Y - a[1]) > .35) & (np.hypot(X - b[0], Y - b[1]) > .35)
    fit = far & (X > -1.3) & (X < 1.5) & (abs(Y) < 3.2)
    for lined_up in ('no', 'yes'):
        old = [on_grid(p, OFFSET[band, f] if lined_up == 'yes' else (0, 0)) for p, f in zip(pieces, olds)]
        M = np.c_[tuple(gaussian_filter(o, 1.)[fit] for o in old) + (np.ones(fit.sum()), -np.ones(fit.sum()))]
        c, _ = nnls(M, gaussian_filter(new, 1.)[fit])
        d = new - sum(k * o for k, o in zip(c, old)) - c[-2] + c[-1]
        fa, fb = point(d, a), point(d, b); k = sum(PAGE[band]) / (fa + fb)      # only the ratio of A and B is our own
        add = lambda what, p, v: points.append((band, lined_up, what, round(p[0], 3), round(p[1], 3), round(v, 2)))
        add('A', a, fa * k); add('B', b, fb * k)
        for t in np.arange(-3.3, -.44, .05):
            v, u = brightest(d, t); scans.append((band, lined_up, round(u, 2), round(t, 2), round(v * k, 1)))
        add("B's mirror place", T, max(brightest(d, t)[0] for t in np.arange(-3.3, -.44, .05) if abs(t - T[1]) < .36) * k)
        add('northern end knot', n, around(d, n, .15) * k)
        line = [(point(d, ridge(t)) * k, t) for t in np.arange(-2.9, -.95, .04)]          # our first look: one line, no strip
        for what, u in (("first look, near B's mirror place", [q for q in line if abs(q[1] - T[1]) < .36]), ('first look, southern half', line)): add(what, ridge(max(u)[1]), max(u)[0])
        for v in np.arange(-3, 3, .25):
            for u in (-1.7, -1.4, 1.55, 1.75): add('empty place', (u, v), point(d, (u, v)) * k)
        r = np.hypot(X - a[0], Y - a[1])
        star = np.where(r < .3, d - np.median(d[(r > .3) & (r < .4)]), 0) / fa * fb        # A's shape with B's light
        for t in np.linspace(-3.0, -.65, 20):
            q = ridge(t); sh = (round((q[1] - a[1]) / STEP), round((q[0] - a[0]) / STEP)); p = (a[0] + sh[1] * STEP, a[1] + sh[0] * STEP)
            add('planted point as bright as B', p, point(d + np.roll(star, sh, (0, 1)), p) * k)
        keep[band, lined_up] = d * k

for name, head, rows in (('scan.csv', ['picture', 'lined_up', 'x_west_arcsec', 'y_north_arcsec', 'brightest_point_across_the_arc_nJy'], scans),
                         ('points.csv', ['picture', 'lined_up', 'what', 'x_west_arcsec', 'y_north_arcsec', 'light_nJy'], points)):
    with open(name, 'w', newline='') as f: q = csv.writer(f); q.writerow(head); q.writerows(rows)
print('written: scan.csv, points.csv. recount.py reads them.')

import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.size': 15})
fig, ax = plt.subplots(1, 2, figsize=(10.4, 9.2), sharey=True)
INK = '#1f2430'
for z, (im, title) in zip(ax, ((on_grid(piece(OLD, 'f277w', 5), OFFSET['f322w2', 'f277w']), 'The arc, December 2025'), (keep['f322w2', 'yes'], '2024 minus 2025'))):
    m = np.median(im); top = np.percentile(im, 99.5) - m
    z.imshow(im - m, origin='lower', extent=[-2, 2, -3.6, 3.6], cmap='gray_r', vmin=-.15 * top, vmax=top, interpolation='nearest')
    for p, name in ((a, 'A'), (b, 'B')):
        z.plot([p[0] + .2, p[0] + .5], [p[1], p[1]], color='#2a78d6', lw=3); z.text(p[0] + .56, p[1], name, color=INK, va='center', fontsize=20, weight='bold')
    z.add_patch(plt.Circle(T, .35, fill=False, color='#eb6834', lw=3)); z.text(T[0] + .45, T[1], "B's twin\nwould be\nabout here", color=INK, va='center', fontsize=16)
    for p in (n, s):
        z.plot([p[0] - .5, p[0] - .2], [p[1], p[1]], color='#5b6472', lw=2); z.text(p[0] - .55, p[1], 'end\nknot', color=INK, va='center', ha='right', fontsize=15)
    z.set_title(title, fontsize=18); z.set_xlabel('arcseconds, west to the right')
ax[0].set_ylabel('arcseconds, north up'); plt.tight_layout()
plt.savefig('twin_check.webp', dpi=115, pil_kwargs={'quality': 82})
