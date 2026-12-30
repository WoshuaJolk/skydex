"""make_pictures.py LIST.csv FOLDER : cuts the pieces around the stars of a list out of WISE's summed pictures of 2010 and measures by how much each picture is shifted.

LIST.csv has the columns name,ra,dec (degrees, year 2000). stars-list.csv holds the nine; for disks.csv we used the 40 disk stars named there.
Writes FOLDER/stars.csv (one row for each star) and FOLDER/pictures.csv (61 x 61 pixels at 12 micrometers for each star). For the nine these two files are attached.
Each picture has 67 MB, two are needed for a star; they are deleted after use. FOLDER/hosts keeps ordinary stars of each picture for made_up.py.
Sources: NASA's copy of the WISE pictures at Amazon (nasa-irsa-wise), Gaia's third release at MAST. The program stops if a server refuses. Needs numpy, scipy, astropy.

How the shift is measured: WISE's 12-micrometer pictures lie up to 0.6 arcseconds beside Gaia's places. We fit all plain, lone stars of the same picture and take the middle
of (fitted place minus Gaia's place, moved to 2010). If the 30 nearest ones differ from all by more than 0.15 arcseconds, the 30 count."""
import csv, os, re, sys, time, urllib.parse, urllib.request
import numpy as np
from astropy.io import fits
from centers import fit, SHARP1, SHARP3, RADIUS
BUCKET = 'https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/'; AGENT = {'User-Agent': 'catalog-check/1.0'}; HALF = 30; YEAR = 2010.4

def ask(url, seconds=100):
    time.sleep(.2); return urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=seconds)      # an error (403, 429) ends the program
def folders(prefix, known={}):
    if prefix not in known: known[prefix] = re.findall(r'<Prefix>([^<]*)</Prefix>', ask(BUCKET + '?list-type=2&delimiter=/&prefix=' + prefix).read().decode())[1:]
    return known[prefix]
def pictures_at(ra, dec):
    "paths of the pictures that hold this place, the one with the nearest center first"
    top, width, found = 'wise/allwise/images/p3am_cdd/', 1.2 / max(np.cos(np.radians(dec)), .02), []
    for g in {'%02d' % (int(((ra + k * width / 4) % 360) // 10)) for k in range(-4, 5)}:
        for s in folders(top + g + '/'):
            a = int(s.split('/')[-2]) / 10
            if min(abs(a - ra), 360 - abs(a - ra)) > width: continue
            for t in folders(s):
                n = t.split('/')[-2]; A, D = np.radians(int(n[:4]) / 10), np.radians((1 if n[4] == 'p' else -1) * int(n[5:8]) / 10); r, d = np.radians(ra), np.radians(dec)
                found.append((float(np.degrees(np.arccos(np.clip(np.sin(d) * np.sin(D) + np.cos(d) * np.cos(D) * np.cos(r - A), -1, 1)))), t + n))
    return sorted(found)[:6]
def load(path, band, folder):
    p = os.path.join(folder, 'w%d.fits' % band)
    with ask(BUCKET + '%s-w%d-int-3.fits' % (path, band), 300) as r, open(p, 'wb') as f:
        while (b := r.read(1 << 20)): f.write(b)
    h = fits.open(p, memmap=True)[0]; return h.data, h.header
def gaia(ra, dec, half, faintest):
    "Gaia's stars in a box, moved to the year of the pictures"
    w = half / np.cos(np.radians(dec)); a, b = ra - w, ra + w; box = f'ra BETWEEN {a:.5f} AND {b:.5f}' if a >= 0 and b < 360 else f'(ra>{a % 360:.5f} OR ra<{b % 360:.5f})'
    q = f'SELECT ra,dec,pmra,pmdec,phot_rp_mean_mag FROM dbo.gaia_source WHERE {box} AND dec BETWEEN {dec - half:.5f} AND {dec + half:.5f} AND phot_rp_mean_mag<{faintest}'
    time.sleep(2); t = ask('https://mast.stsci.edu/vo-tap/api/v0.1/gaiadr3/sync?' + urllib.parse.urlencode(dict(REQUEST='doQuery', LANG='ADQL', RESPONSEFORMAT='csv', QUERY=q))).read().decode(); out = []
    for r in csv.DictReader(t.split('\n')):
        v = {k: float(r[k] or 0) for k in r}; y = YEAR - 2016; out.append((v['ra'] + v['pmra'] * y / 3.6e6 / np.cos(np.radians(v['dec'])), v['dec'] + v['pmdec'] * y / 3.6e6, v['phot_rp_mean_mag']))
    return np.array(out).reshape(-1, 3)
def pixel(h, ra, dec):
    a, d, A, D = map(np.radians, (ra, dec, h['CRVAL1'], h['CRVAL2'])); q = np.sin(D) * np.sin(d) + np.cos(D) * np.cos(d) * np.cos(a - A)
    x, y = np.degrees(np.cos(d) * np.sin(a - A)), np.degrees(np.cos(D) * np.sin(d) - np.sin(D) * np.cos(d) * np.cos(a - A))
    if 'TAN' in h['CTYPE1']: x, y = x / q, y / q
    if abs(h.get('CROTA2', 0)) > 1e-6: t = np.radians(h['CROTA2']); x, y = x * np.cos(t) + y * np.sin(t), -x * np.sin(t) + y * np.cos(t)
    return h['CRPIX1'] - 1 + x / h['CDELT1'], h['CRPIX2'] - 1 + y / h['CDELT2']
def piece(im, x, y):
    x0, y0 = int(round(float(x))) - HALF, int(round(float(y))) - HALF
    if min(x0, y0) < 0 or max(x0, y0) + 2 * HALF + 1 > im.shape[0]: return None
    return np.asarray(im[y0:y0 + 2 * HALF + 1, x0:x0 + 2 * HALF + 1], float), float(x) - x0, float(y) - y0
def magnitude(height, sharp, px, zero): return zero - 2.5 * np.log10(height * 2 * np.pi * (sharp / px / 2.3548) ** 2)
def plain_stars(a, ha, b, hb, G, px):
    "lone stars of the picture: brightness at 3.4 and 12 micrometers, 12-micrometer place minus Gaia's (arcseconds), strength, place; and their pieces"
    x, y = pixel(ha, G[:, 0], G[:, 1]); x3, y3 = pixel(hb, G[:, 0], G[:, 1]); o, S = [], []
    for i in range(len(G)):
        if np.sum(np.hypot(x - x[i], y - y[i]) * px < 15) > 1: continue
        A, B = piece(a, x[i], y[i]), piece(b, x3[i], y3[i])
        if A is None or B is None or not np.isfinite(A[0]).all() or not np.isfinite(B[0]).all(): continue
        try: p, _ = fit(*A, SHARP1 / px, radius=5); q, e = fit(*B, SHARP3 / px, radius=RADIUS)
        except Exception: continue
        if p[0] <= 0 or q[0] <= 0 or q[0] / e[0] < 20: continue
        o.append((magnitude(p[0], SHARP1, px, ha['MAGZP']), magnitude(q[0], SHARP3, px, hb['MAGZP']), (q[1] - B[1]) * px, (q[2] - B[2]) * px, q[0] / e[0], G[i, 0], G[i, 1])); S.append((B[0], B[1], B[2], q[0], q[1], q[2], q[3]))
    o = np.array(o).reshape(-1, 7); c = o[:, 0] - o[:, 1]; k = (o[:, 0] > 8.7) & (np.hypot(o[:, 2], o[:, 3]) < 2.5) & (c > -1.4) & (c < .6)
    m = max(np.arange(-1.2, -.92, .02), key=lambda m: np.sum(k & (abs(c - m) < .1))); m = float(np.median(c[k & (abs(c - m) < .2)])); k &= abs(c - m) < .2       # m: color of plain stars in the picture's own units, about -1.06 everywhere
    return o[k], [S[i] for i in np.where(k)[0]], m
def picture_shift(o, ra, dec):
    d = np.hypot((o[:, 5] - ra) * np.cos(np.radians(dec)), o[:, 6] - dec); n = np.argsort(d)[:30]; near, every = np.median(o[n, 2:4], 0), np.median(o[:, 2:4], 0)
    if np.hypot(*(near - every)) > .15: return near, float(np.median(np.hypot(*(o[n, 2:4] - near).T))) / 1.1774
    return every, float(np.median(np.hypot(*(o[:, 2:4] - every).T))) / 1.1774

if __name__ == '__main__':
    L = list(csv.DictReader(open(sys.argv[1]))); folder = sys.argv[2]; os.makedirs(os.path.join(folder, 'hosts'), exist_ok=True); T = {}
    for r in L:
        A = pictures_at(float(r['ra']), float(r['dec'])); P = [t[1] for t in A if t[0] < .72] or [A[0][1]]; T.setdefault(next((p for p in T if p in P), P[0]), []).append(r)
    s, w = (csv.writer(open(os.path.join(folder, n), 'w', newline=''), lineterminator='\n') for n in ('stars.csv', 'pictures.csv'))
    s.writerow('name,picture,x,y,arcsec_per_pixel,shift_x_arcsec,shift_y_arcsec,shift_scatter_arcsec,ordinary_stars,color_of_plain_stars,zero_point,magnitude_3_4um_in_picture'.split(',')); w.writerow(['name', 'row'] + ['x%d' % i for i in range(2 * HALF + 1)])
    for path, Q in T.items():
        a, ha = load(path, 1, folder); b, hb = load(path, 3, folder); px = abs(ha['CDELT2']) * 3600; tile = path.split('/')[-1]; o, S, m = plain_stars(a, ha, b, hb, gaia(ha['CRVAL1'], ha['CRVAL2'], .75, 11.3), px)
        if len(o) < 8: print(tile, 'has fewer than 8 ordinary stars, not usable'); continue
        far = [i for i in range(len(o)) if all(np.hypot((o[i, 5] - float(r['ra'])) * np.cos(np.radians(o[i, 6])), o[i, 6] - float(r['dec'])) * 3600 > 5 for r in Q)]; pick = sorted(far, key=lambda i: -o[i, 4])[:24]
        M = [picture_shift(o[[j for j in range(len(o)) if j != i]], o[i, 5], o[i, 6]) for i in pick]
        np.savez(os.path.join(folder, 'hosts', tile + '.npz'), im=np.array([S[i][0] for i in pick], np.float32), at=np.array([S[i][1:3] for i in pick]), spot=np.array([S[i][3:] for i in pick]), mag=o[pick][:, :2], shift=np.array([x[0] for x in M]), scatter=[x[1] for x in M], px=px, mid=m, zp3=hb['MAGZP'])
        for r in Q:
            ra, dec = float(r['ra']), float(r['dec']); g = gaia(ra, dec, .0014, 30); g = g[np.hypot((g[:, 0] - ra) * np.cos(np.radians(dec)), g[:, 1] - dec) * 3600 < 5]; g = g[np.argmin(g[:, 2])]
            A, B = piece(a, *pixel(ha, g[0], g[1])), piece(b, *pixel(hb, g[0], g[1]))
            if A is None or B is None: print(r['name'], 'lies at the edge'); continue
            u, scatter = picture_shift(o, g[0], g[1]); p, _ = fit(*A, SHARP1 / px, radius=5)
            s.writerow([r['name'], tile, '%.4f' % B[1], '%.4f' % B[2], '%.6f' % px, '%.4f' % u[0], '%.4f' % u[1], '%.4f' % scatter, len(o), '%.4f' % m, hb['MAGZP'], '%.4f' % magnitude(p[0], SHARP1, px, ha['MAGZP'])])
            for i, row in enumerate(B[0]): w.writerow([r['name'], i] + ['%.3f' % v for v in row])
        del a, b; [os.remove(os.path.join(folder, 'w%d.fits' % k)) for k in (1, 3)]; print(tile, len(o), 'ordinary stars, shift %.2f %.2f' % tuple(np.median(o[:, 2:4], 0)), flush=True)
