#!/usr/bin/env python3
"""Look for the nova of November 1939 in Phoenix (Gaia19dzg) on every usable Harvard plate (DASCH DR7).

    python3 measure.py [work_folder]     needs numpy, scipy, astropy, requests

Downloads about 800 small plate cutouts (20 minutes or so) and writes plates.csv.
Each cutout is smoothed with a Gaussian about as wide as that telescope's star images.
Its position and brightness scales are then fitted to Gaia DR3 stars in the same cutout.
strength   = height of the peak at the star's place, in units of the plate noise
empty_max  = highest such peak at up to 20 places on the same plate away from Gaia stars of B < 18
limit      = faintest B at which at least 60% of the isolated Gaia stars are recovered
mag        = B, approximated as Gaia BP + 0.3 (BP-RP) for the comparison stars; given for strength > 5,
             and left empty when the star is brighter than every comparison star in the cutout
"""
import base64, csv, gzip, io, os, re, sys, warnings, zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import numpy as np, requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, median_filter
warnings.simplefilter('ignore')

RA, DEC = 15.7962356, -56.5367799              # Gaia DR4 4907708843940036608, epoch 2017.5
PM, EPOCH = (1.288, -2.049), 2017.5             # mas/yr
CD = np.cos(np.radians(DEC))
API = 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/'
GAIA = ('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/gaiadr3&-c=15.79621-56.53678'
        '&-c.rm=16&-out.max=50000&-out=RA_ICRS,DE_ICRS,pmRA,pmDE,BPmag,BP-RP&BPmag=%3C18')
WIDTH = {'rb': 7., 'mf': 3.5, 'a': 2.5, 'b': 3.5, 'bm': 6., 'am': 9., 'ax': 9., 'ac': 9.}   # arcsec
MIN_LIMIT, NEAR = 14.5, 11.0                   # pipeline limiting magnitude a plate must reach; NEAR applies from
                                               # September 1939 to December 1940
FIELDS = ['plate', 'date', 'exposure_min', 'ref_stars', 'ref_rms_arcsec', 'limit', 'strength', 'empty_median',
          'empty_max', 'mag', 'mag_scatter', 'east', 'north', 'note']


def exposures():
    r = requests.post(API + 'queryexps', timeout=120, json=dict(ra_deg=15.79621, dec_deg=-56.53678)); r.raise_for_status()
    out = {}
    for e in csv.DictReader(io.StringIO('\n'.join(r.json()))):
        need = NEAR if '1939-09' <= e['expdate'][:7] <= '1940-12' else MIN_LIMIT
        if int(e['solnum']) < 0 or float(e['limMagApass'] or 0) < need: continue
        p = e['series'] + e['platenum'].zfill(5)
        out.setdefault(p, (p, int(e['solnum']), e['expdate'][:16], e['exptime']))
    return sorted(out.values(), key=lambda x: x[2])


def cutout(plate, sol):
    path = f'cut/{plate}_{sol}.fits'
    for _ in range(4):
        if os.path.exists(path): return path
        try:
            r = requests.post(API + 'cutout', timeout=60, json=dict(plate_id=plate, solution_number=sol, center_ra_deg=15.79621, center_dec_deg=-56.53678))
            if r.ok:
                with open(path + '.part', 'wb') as f: f.write(gzip.decompress(base64.b64decode(r.json())))
                os.rename(path + '.part', path)
        except (requests.RequestException, ValueError, OSError): pass


def smooth(im, plate, scale):
    sig = WIDTH.get(re.match('[a-z]+', plate)[0], 4.) / scale
    sky = np.kron(median_filter(im[::8, ::8], size=9), np.ones((8, 8)))[:im.shape[0], :im.shape[1]]
    s = gaussian_filter(im - sky, sig); s -= np.median(s)
    return s, 1.48 * np.median(abs(s)), sig


def peak(s, x, y, r):
    """Highest point within r pixels of (x, y): centroid of the part above half height, and height."""
    x0, y0, h, n = int(round(x)), int(round(y)), int(np.ceil(r)) + 1, int(np.ceil(r))
    if min(x0, y0) < h + 3 or x0 >= s.shape[1] - h - 3 or y0 >= s.shape[0] - h - 3: return
    b = s[y0-h:y0+h+1, x0-h:x0+h+1]; Y, X = np.mgrid[-h:h+1, -h:h+1]
    m = np.where(np.hypot(X, Y) <= r, b, -9e9); j = np.unravel_index(m.argmax(), m.shape); yy, xx = y0-h+j[0], x0-h+j[1]
    if min(xx, yy) < n or xx >= s.shape[1] - n or yy >= s.shape[0] - n: return
    c = s[yy-n:yy+n+1, xx-n:xx+n+1]; Y, X = np.mgrid[-n:n+1, -n:n+1]; w = np.clip(c - c[n, n] / 2, 0, None) * (np.hypot(X, Y) <= n)
    if w.sum() > 0: return xx + (w * X).sum() / w.sum(), yy + (w * Y).sum() / w.sum(), s[yy, xx]


def measure(job):
    plate, _, date, exptime, path = job
    out = dict(plate=plate, date=date, exposure_min=exptime)
    try:
        hdu = fits.open(path)[0]; im = np.nan_to_num(hdu.data.astype(float)); w = WCS(hdu.header)
        if np.percentile(im, 99.8) - np.median(im) < np.median(im) - np.percentile(im, .2): im = -im
        scale = np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600
        s, noise, sig = smooth(im, plate, scale); r = 2.2 * sig; cy0, cx0 = im.shape[0] / 2, im.shape[1] / 2
        g = np.load('gaia.npy'); year = float(date[:4]) + float(date[5:7]) / 12
        gr = g[:, 0] + g[:, 2] * (year - 2016) / 3.6e6 / CD; gd = g[:, 1] + g[:, 3] * (year - 2016) / 3.6e6
        gx, gy = w.all_world2pix(gr, gd, 0); B = g[:, 4] + .3 * g[:, 5]
        inside = (gx > 30) & (gy > 30) & (gx < im.shape[1] - 30) & (gy < im.shape[0] - 30); iso = []
        for i in np.where(inside & (B < 17.6))[0]:
            d = np.hypot((gr - gr[i]) * CD, gd - gd[i]) * 3600; d[i] = 999
            if not ((d < 4 * sig * scale) & (B < B[i] + 1.5)).any() and np.hypot((gr[i] - RA) * CD, gd[i] - DEC) * 3600 > 30: iso.append(i)
        ax = ay = np.zeros(3)
        for turn in range(3):                                     # straight-line correction of the plate position
            q = []
            for i in iso:
                a = np.array([1, gx[i] - cx0, gy[i] - cy0]); t = peak(s, gx[i] + a @ ax, gy[i] + a @ ay, r if turn else 2 * r)
                if t and t[2] > 5 * noise: q.append((gx[i], gy[i], *t, B[i], i))
            if len(q) < 8: return dict(out, note='too few reference stars')
            q = np.array(q); dx, dy = q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]; A = np.c_[np.ones(len(q)), q[:, 0] - cx0, q[:, 1] - cy0]
            k = np.hypot(dx - np.median(dx), dy - np.median(dy)) < r
            for _ in range(6):
                ax, ay = (np.linalg.lstsq(A[k], v[k], rcond=None)[0] for v in (dx, dy))
                rest = np.hypot(dx - A @ ax, dy - A @ ay); k = rest < 3 * max(np.median(rest[k]), .1)
        rms = np.sqrt((rest[k] ** 2).mean() / 2) * scale; found = {int(v[6]) for v in q[k]}; limit = ''
        for b in np.arange(17.25, 9, -.25):
            z = [i in found for i in iso if abs(B[i] - b) < .4]
            if len(z) >= 4 and np.mean(z) >= .6: limit = round(b, 2); break
        F, M = np.log10(q[k, 4]), q[k, 5]

        def at(ra, dec):
            tx, ty = w.all_world2pix(ra, dec, 0); a = np.array([1, tx - cx0, ty - cy0])
            t = peak(s, tx + a @ ax, ty + a @ ay, min(r, 3 * max(rms, 1.5) / scale + 1))
            if not t: return
            r0, d0 = w.all_pix2world(tx, ty, 0); r1, d1 = w.all_pix2world(t[0] - a @ ax, t[1] - a @ ay, 0)
            L = np.log10(max(t[2], 1e-9)); n = np.argsort(abs(F - L))[:14]            # the 14 stars nearest in strength
            c = np.polyfit(F[n], M[n], 1) if np.ptp(F[n]) > .1 and F[n].min() <= L <= F[n].max() else [0, np.median(M[n])]
            e = M[n] - np.polyval(c, F[n])
            return np.polyval(c, L) if L <= F.max() + .02 else 0, 1.48 * np.median(abs(e - np.median(e))), (r1 - r0) * CD * 3600, (d1 - d0) * 3600, t[2] / noise
        star = at(RA + PM[0] * (year - EPOCH) / 3.6e6 / CD, DEC + PM[1] * (year - EPOCH) / 3.6e6)
        rng = np.random.default_rng(zlib.crc32(plate.encode())); empty = []
        for _ in range(2000):
            if len(empty) == 20: break
            u, v = rng.uniform(40, 300) / 3600, rng.uniform(0, 2 * np.pi); r_, d_ = RA + u * np.cos(v) / CD, DEC + u * np.sin(v)
            gap = np.hypot((gr - r_) * CD, gd - d_) * 3600 / (sig * scale)
            if ((gap < 5) & (B < 17)).any() or ((gap < 3) & (B < 18)).any(): continue
            e = at(r_, d_); empty.append(e[4] if e else 0)
        out.update(ref_stars=int(k.sum()), ref_rms_arcsec=round(rms, 2), limit=limit)
        if empty: out.update(empty_median=round(float(np.median(empty)), 1), empty_max=round(max(empty), 1))
        if star: out.update(strength=round(star[4], 1))
        if star and star[4] > 5 and star[0] == 0: out.update(note='brighter than every comparison star in the cutout')
        elif star and star[4] > 5: out.update(mag=round(star[0], 2), mag_scatter=round(star[1], 2))
        if star and star[4] > 5: out.update(east=round(star[2], 2), north=round(star[3], 2))
        return out
    except Exception as e: return dict(out, note=type(e).__name__)


if __name__ == '__main__':
    if len(sys.argv) > 1: os.makedirs(sys.argv[1], exist_ok=True); os.chdir(sys.argv[1])
    os.makedirs('cut', exist_ok=True); rows = []
    for line in requests.get(GAIA, timeout=120).text.splitlines():
        try: v = [float(x) if x.strip() else 0. for x in line.split('\t')]
        except ValueError: continue
        if len(v) == 6: rows.append(v)
    np.save('gaia.npy', np.array(rows)); E = exposures()
    with ThreadPoolExecutor(12) as t: paths = list(t.map(lambda e: cutout(e[0], e[1]), E))
    with ProcessPoolExecutor() as p: R = list(p.map(measure, [(*e, c) for e, c in zip(E, paths) if c], chunksize=8))
    with open('plates.csv', 'w', newline='') as f: w = csv.DictWriter(f, FIELDS); w.writeheader(); w.writerows(R)
    print(len(rows), 'Gaia stars,', len(E), 'plates listed,', len(R), 'cutouts read,', sum('limit' in r for r in R), 'measured')
