"""Builds the tables and map cut-outs of this page from the public files. check.py then needs only those.

python build_tables.py CATALOGUES HERSCHEL [PIXELS]        (folders with the files below; about 3 GB of memory, 10 minutes)

CATALOGUES  Roman programme 1059, source catalogues of the visit coadds, filters F106 F129 F146 F158 F184 F213, all sky cells within 9' of
            RA 159.214, Dec -59.129 and of RA 159.29, Dec -58.68: s3://stpubdata/roman/public/1059/L4/, names *_<cell>_<filter>_cat.parquet
HERSCHEL    from IRSA, observations 1342211615 and 1342255011: SPIRE High Level Images (*_SpireParallel_L25_PMP{250,350,500}_SPG14.0.fits) and
            PACS maps (1342211615-1342211616_JScanamHPDP_{blue,red}_img.fits)
PIXELS      optional parquet table of our own aperture photometry on the coadd images (columns ra, dec, xf158 = colour excess), for members.csv

Stars: point sources in F213 (is_extended false, signal to noise over 10, AB magnitude 18.0 to 22.5); one entry per star where cells or visits overlap
(0.15"); nearest match in every other filter within 0.15", after taking out the median offset of the pair of files. Colour excess = colour minus the median
colour of point sources of the same brightness (within 0.2 to 0.3 mag) within 150". Fluxes: psf_flux."""
import sys, os, re, glob, collections
import numpy as np, pandas as pd, pyarrow.parquet as pq
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.stats import poisson
from astropy.io import fits
from astropy.wcs import WCS
CAT, HER = sys.argv[1:3]; PIX = sys.argv[3] if len(sys.argv) > 3 else None; OUT = os.path.dirname(os.path.abspath(__file__)); F = ('f146', 'f158', 'f184', 'f129', 'f106')
CELL = (159.214, -59.129); PRINTED = (159.29, -58.68); REBUILT = (159.29, -59.153)
def xy(ra, de, c): return np.c_[(np.asarray(ra) - c[0]) * np.cos(np.radians(np.asarray(de))) * 3600, (np.asarray(de) - c[1]) * 3600]
def mag(f): return 31.4 - 2.5 * np.log10(np.where(f > 0, f, np.nan))                     # fluxes are in nanojansky
files = collections.defaultdict(lambda: collections.defaultdict(list))
for p in sorted(glob.glob(CAT + '/*_cat.parquet')):
    m = re.search(r'_v(\d+)_(\d+m\d+x\d+y\d+)_(f\d+)_cat', p); files[m[2]][m[3]].append(p)

def once(t, c):                                                                          # overlapping files: keep the entry with the best signal to noise
    t = t.sort_values('sn', ascending=False, ignore_index=True); k = np.ones(len(t), bool)
    k[cKDTree(xy(t.ra, t.dec, c)).query_pairs(0.15, output_type='ndarray').max(1, initial=-1)] = len(t) == 0; return t[k].reset_index(drop=True)
def load(ps, c):
    o = []
    for p in ps:
        t = pq.read_table(p, columns=['ra_psf', 'dec_psf', 'psf_flux', 'psf_flux_err', 'is_extended']).to_pandas().rename(columns={'ra_psf': 'ra', 'dec_psf': 'dec', 'is_extended': 'ext'})
        t = t[np.isfinite(t.ra) & (t.psf_flux > 5 * t.psf_flux_err)]; o.append(t[np.hypot(*xy(t.ra, t.dec, c).T) < 800])
    t = pd.concat(o, ignore_index=True); t['sn'] = t.psf_flux / t.psf_flux_err; return once(t, c) if len(t) > 50 else None
def stars(c):
    rows = []
    for cell, d in files.items():
        b = load(d['f213'], c) if 'f213' in d else None
        if b is None: continue
        b['f213'] = mag(b.psf_flux); b = b[(b.sn > 10) & (b.f213 > 18) & (b.f213 < 22.5)].reset_index(drop=True); P = xy(b.ra, b.dec, c); e146 = np.full(len(b), np.nan)
        for f in F:
            col = np.full(len(b), np.nan); t = load(d[f], c) if f in d else None
            if t is not None:
                Q = xy(t.ra, t.dec, c); tr = cKDTree(Q); s, i = tr.query(P, distance_upper_bound=0.4); g = np.isfinite(s) & (b.sn.values > 20)
                o = np.median(Q[i[g]] - P[g], 0) if g.sum() > 20 else np.zeros(2); s, i = tr.query(P + o, distance_upper_bound=0.15); g = np.isfinite(s)
                col[g] = mag(t.psf_flux.values[i[g]]) - b.f213.values[g]
                if f == 'f146': e146[g] = t.ext.values[i[g]]
            b['c' + f[1:]] = col
        b['ext146'] = e146; rows.append(b.drop(columns=['psf_flux', 'psf_flux_err']))
    t = once(pd.concat(rows, ignore_index=True), c); t = t[~t.ext.astype(bool)].drop(columns=['ext', 'sn']).reset_index(drop=True); X = xy(t.ra, t.dec, c)
    for f in F:
        col = t['c' + f[1:]].values; L = np.full(len(t), np.nan)
        for lo in np.arange(18, 22.5, .1):                                                # neighbours of the same brightness, on a 30" grid
            s = np.where((t.f213 >= lo) & (t.f213 < lo + .1))[0]; n = np.where((t.f213 >= lo - .2) & (t.f213 < lo + .3) & np.isfinite(col))[0]
            u, inv = np.unique(np.round(X[s] / 30).astype(int), axis=0, return_inverse=True)
            L[s] = np.array([np.median(col[n[j]]) if len(j) >= 25 else np.nan for j in cKDTree(X[n]).query_ball_point(u * 30., 150)])[inv.ravel()]
        t['x' + f[1:]] = col - L
    t['red'] = ((t.x158 > .5) & ((t.x184 > .1) | t.x184.isna())).astype(int); return t, X
def save(t, name, cols='ra dec f213 x146 x158 x184 ext146 red'.split()):
    t = t[cols].copy(); t['ra'] = t.ra.round(5); t['dec'] = t.dec.round(5)
    for c in cols:
        if c[0] in 'xfd' and c != 'ext146': t[c] = t[c].round(3)
        if c == 'ext146': t[c] = t[c].astype('Int64')
    t.sort_values(['dec', 'ra']).to_csv(f'{OUT}/{name}', index=False); print(name, len(t))

# 1. stars around the entry's sky cell
t, X = stars(CELL); inn = np.hypot(*X.T) < 480; print('sky cells read', len(files), '; point sources within 8 arcmin', inn.sum(), 'red', t.red[inn].sum())
near = np.hypot(*xy(t.ra, t.dec, REBUILT).T) < 90
# knots: circles of 25" with far more red sources than their share, from the stars alone
R = X[t.red == 1]; tr = cKDTree(R); al = cKDTree(X); g = np.array(np.meshgrid(np.arange(-480, 481, 5), np.arange(-480, 481, 5))).reshape(2, -1).T; g = g[np.hypot(*g.T) < 480]
n = tr.query_ball_point(g, 25, return_length=True); a = al.query_ball_point(g, 25, return_length=True); share = np.median([tr.query_ball_point(p, 150, return_length=True) / al.query_ball_point(p, 150, return_length=True) for p in g[::29]])
lp = poisson.logsf(n - 1, np.maximum(a, 30) * share) / np.log(10); K = []; left = np.ones(len(g), bool)
while True:
    i = np.where(left, lp, 9).argmin()
    if lp[i] > -5: break
    c = R[tr.query_ball_point(g[i], 25)].mean(0); K.append((CELL[0] + c[0] / 3600 / np.cos(np.radians(CELL[1] + c[1] / 3600)), CELL[1] + c[1] / 3600, n[i], a[i], lp[i])); left &= np.hypot(*(g - g[i]).T) > 50
K = pd.DataFrame(K, columns=['ra', 'dec', 'red_in_25', 'all_in_25', 'log10_chance']); print('typical red share', share.round(4), 'knots', len(K))
star = xy(t.ra, t.dec, (K.ra[(abs(K.ra - 159.2745) < .002)].iloc[0], K.dec[(abs(K.ra - 159.2745) < .002)].iloc[0]))   # the knot of J103706.5-590743
save(t[near | (np.hypot(*star.T) < 120)], 'stars_rebuilt_circle_and_knot.csv'); save(t[inn & (t.red == 1)], 'red_stars_8arcmin.csv', 'ra dec f213 x106 x129 x146 x158 x184 ext146'.split())
m = t[near & (t.x146 > .55) & (t.ext146 != 1)].copy()
if PIX:
    q = pd.read_parquet(PIX, columns=['field', 'ra', 'dec', 'xf158']); q = q[q.field == 'A']; s, i = cKDTree(xy(q.ra, q.dec, CELL)).query(xy(m.ra, m.dec, CELL), distance_upper_bound=.2); m['x158_pixels'] = q.xf158.values[i]
    save(m, 'members_27.csv', 'ra dec f213 x146 x158 x184 x158_pixels'.split())
# 2. the printed place, and red stars behind the thick clouds around it as a colour reference
b, Y = stars(PRINTED); save(b[np.hypot(*Y.T) < 90], 'stars_printed_place.csv'); save(b[(b.red == 1) & (np.hypot(*Y.T) < 480)], 'red_stars_thick_clouds.csv', 'ra dec f213 x106 x129 x146 x158 x184'.split())
# 3. Herschel: brightness on a regular grid of 28', and brightness at the knots with all four maps blurred to the 500 um beam
SP = {'250': 90.646, '350': 51.181, '500': 23.580}; BEAM = {'160': 13., '250': 18.2, '350': 24.9, '500': 36.3}   # Jy/beam to MJy/sr; beam widths in arcsec
h = np.arange(-900, 901, 6.); GX, GY = np.meshgrid(h, h); DE = CELL[1] + GY / 3600; RA = CELL[0] + GX / 3600 / np.cos(np.radians(DE)); kx = xy(K.ra, K.dec, CELL)
for name in ('250_a', '250_b', '350_a', '500_a', '500_b', '160_a', '70_a'):
    w, o = name.split('_'); pat = {'70': '1342211615-1342211616_JScanamHPDP_blue_img.fits', '160': '1342211615-1342211616_JScanamHPDP_red_img.fits'}.get(w, f"*_{ {'a': '1342211615', 'b': '1342255011'}[o]}_SpireParallel_L25_PMP{w}_SPG14.0.fits")
    with fits.open(glob.glob(f'{HER}/{pat}')[0], memmap=True) as H:
        im = [q for q in H if q.data is not None and q.data.ndim == 2][0]; W = WCS(im.header).celestial; px = abs(W.wcs.cdelt[0]) * 3600; cx, cy = W.all_world2pix(RA, DE, 0); x0, x1, y0, y1 = int(cx.min()) - 2, int(cx.max()) + 3, int(cy.min()) - 2, int(cy.max()) + 3
        A = np.array(im.data[y0:y1, x0:x1], float)
    A *= SP.get(w, 1 / (px * px * 2.3504e-11) / 1e6)                                       # PACS maps are in Jy per pixel
    if w in BEAM and o == 'a':
        G = map_coordinates(gaussian_filter(np.nan_to_num(A), np.sqrt(max(BEAM['500'] ** 2 - BEAM[w] ** 2, 0)) / 2.3548 / px), [cy - y0, cx - x0], order=1)
        K['c' + w] = [G[(d := np.hypot(GX - x, GY - y)) < 18].mean() - np.median(G[(d >= 45) & (d < 80)]) for x, y in kx]
    if w in ('160', '350'): continue
    if w == '70': A = gaussian_filter(np.nan_to_num(A), 6 / px)                            # 14" blur, the raw pixels are noisy
    step = {'500': 14, '250': 9, '70': 12}[w]; n = 840 // step; e = np.arange(-n, n + 1) * step; EX, NO = np.meshgrid(e, e); de = CELL[1] + NO / 3600; x, y = W.all_world2pix(CELL[0] + EX / 3600 / np.cos(np.radians(de)), de, 0)
    pd.DataFrame(map_coordinates(np.nan_to_num(A), [y - y0, x - x0], order=3), index=pd.Index(e, name='north_east_arcsec'), columns=e).round(1).to_csv(f'{OUT}/herschel_{name}.csv'); print(name, EX.shape, round(px, 2))
K.round({'ra': 5, 'dec': 5, 'log10_chance': 1, 'c160': 2, 'c250': 2, 'c350': 2, 'c500': 2}).to_csv(f'{OUT}/knots.csv', index=False)
