#!/usr/bin/env python3
"""TIC 364393119: makes the two light curves from public TESS data (open mirror of MAST; about 430 MB, downloaded once).
light_curve.csv         the official light curve (PDCSAP; two-minute data where they exist, the TESS-SPOC product from the full-frame images for sectors 6 and 61 to 69; none exists for sector 98)
light_curve_pixels.csv  an independent light curve measured here from the raw full-frame images: fixed mask, sky from the faint pixels of the same image;
                        image motion and sky level are fitted out, with the predicted dips left out of that fit
Both are medians over 10 minutes (30-minute images: single points).     usage: python3 make_light_curve.py [--data FOLDER]          needs numpy and astropy"""
import argparse, io, os, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from astropy.io import fits

HERE = os.path.dirname(os.path.abspath(__file__)); ap = argparse.ArgumentParser(); ap.add_argument('--data', default=os.path.join(HERE, 'data')); arg, _ = ap.parse_known_args()
TIC, P0, T0, HALF = 364393119, 29.9549, 2996.588, 0.19                # period, mid-time (BTJD) and half length of the window (days): only used to leave the dips out of the image-motion fit
TWO_MINUTE = {1: '2018206045859-s0001-{}-0120-s', 2: '2018234235059-s0002-{}-0121-s', 3: '2018263035959-s0003-{}-0123-s', 4: '2018292075959-s0004-{}-0124-s', 5: '2018319095959-s0005-{}-0125-s', 7: '2019006130736-s0007-{}-0131-s', 8: '2019032160000-s0008-{}-0136-s', 9: '2019058134432-s0009-{}-0139-s', 10: '2019085135100-s0010-{}-0140-s', 11: '2019112060037-s0011-{}-0143-s', 12: '2019140104343-s0012-{}-0144-s', 13: '2019169103026-s0013-{}-0146-s', 27: '2020186164531-s0027-{}-0189-s', 28: '2020212050318-s0028-{}-0190-s', 29: '2020238165205-s0029-{}-0193-s', 30: '2020266004630-s0030-{}-0195-s', 31: '2020294194027-s0031-{}-0198-s', 32: '2020324010417-s0032-{}-0200-s', 33: '2020351194500-s0033-{}-0203-s', 34: '2021014023720-s0034-{}-0204-s', 35: '2021039152502-s0035-{}-0205-s', 36: '2021065132309-s0036-{}-0207-s', 37: '2021091135823-s0037-{}-0208-s', 38: '2021118034608-s0038-{}-0209-s', 39: '2021146024351-s0039-{}-0210-s', 87: '2024353092137-s0087-{}-0284-s', 88: '2025014115807-s0088-{}-0285-s', 89: '2025042113628-s0089-{}-0286-s', 90: '2025071122000-s0090-{}-0287-s', 93: '2025154050500-s0093-{}-0290-s', 94: '2025180145000-s0094-{}-0291-s', 95: '2025206162959-s0095-{}-0292-s', 96: '2025232030459-s0096-{}-0293-s', 97: '2025258001959-s0097-{}-0294-s'}                                  # sectors with two-minute data; the others: 'hlsp' product of TESS-SPOC from the full-frame images
FULL_FRAME = (6, 61, 62, 63, 64, 65, 66, 67, 68, 69)
# full-frame images: sector: camera, chip, first data byte, number of images, columns of the chip, column and row of the star in the 15 x 15 cut-out, pixels per arcsec to the east and north (from the headers of the images)
CUBES = {
    28: (4, 3, 5760, 3464, 2136, 6.718, 6.823, [[-0.04477, 0.02096], [-0.02282, -0.04416]]),
    29: (4, 3, 5760, 3635, 2136, 7.160, 7.231, [[-0.03022, 0.03822], [-0.04016, -0.03049]]),
    32: (4, 4, 5760, 3600, 2136, 6.598, 6.801, [[0.03719, 0.03386], [-0.03378, 0.03524]]),
    33: (4, 1, 5760, 3495, 2136, 6.670, 6.621, [[-0.04878, -0.01298], [0.01198, -0.04712]]),
    62: (4, 1, 5760, 10837, 2136, 7.357, 6.925, [[-0.03668, 0.03266], [-0.03503, -0.03714]]),
    63: (3, 3, 5760, 11190, 2136, 7.326, 7.236, [[0.01802, -0.04521], [0.04727, 0.01833]]),
    64: (4, 2, 5760, 11356, 2136, 7.416, 6.601, [[0.00624, 0.04932], [-0.05103, 0.00408]]),
    65: (4, 2, 5760, 11758, 2136, 7.066, 6.507, [[0.02893, 0.04167], [-0.0425, 0.02638]]),
    67: (4, 3, 5760, 11719, 2136, 7.318, 7.420, [[-0.05066, -0.00199], [0.00104, -0.04877]]),
    68: (4, 3, 5760, 11639, 2136, 7.067, 7.165, [[-0.04537, 0.01999], [-0.02141, -0.04428]]),
    96: (4, 3, 5760, 10819, 2136, 7.212, 7.373, [[-0.03436, 0.03453], [-0.03606, -0.03399]]),
    98: (4, 4, 5760, 24165, 2136, 6.536, 6.970, [[0.03965, 0.03108], [-0.03085, 0.03771]]),
}
CORNER = {28: (875, 646), 29: (1643, 237), 32: (1792, 1435), 33: (230, 1810), 62: (1480, 57), 63: (1925, 123), 64: (1061, 114), 65: (1742, 737), 67: (187, 1673), 68: (692, 943), 96: (1295, 572), 98: (1837, 1575)}      # column and row of the first pixel of the cut-out
BAD = 1 | 2 | 4 | 8 | 16 | 32 | 128 | 512 | 4096 | 8192 | 16384 | 32768   # TESS quality flags that are left out
MIRROR = 'https://stpubdata.s3.us-east-1.amazonaws.com/'

def get(key, a=None, b=None):
    h = {} if a is None else {'Range': 'bytes=%d-%d' % (a, b)}
    for k in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(MIRROR + key, headers=h), timeout=120).read()
        except OSError as e:
            err = e
            if getattr(e, 'code', 0) in (403, 404): break
    raise err

def official_file(sector):
    f = os.path.join(arg.data, 's%04d_lc.fits' % sector)
    if not os.path.exists(f):
        t = '%016d' % TIC; q = '/'.join((t[:4], t[4:8], t[8:12], t[12:])); os.makedirs(arg.data, exist_ok=True)
        key = 'tess/public/tid/s%04d/%s/tess%s_lc.fits' % (sector, q, TWO_MINUTE[sector].format(t)) if sector in TWO_MINUTE else 'mast/hlsp/tess-spoc/s%04d/target/%s/hlsp_tess-spoc_tess_phot_%s-s%04d_tess_v1_lc.fits' % (sector, q, t, sector); b = None
        try: b = get(key)
        except OSError:                                                     # not on the mirror (newer sectors): from MAST itself
            if sector in TWO_MINUTE: raise
            b = urllib.request.urlopen('https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/' + key.split('mast/hlsp/')[1], timeout=300).read()
        open(f, 'wb').write(b)
    return fits.open(f, memmap=False)

def cutout(sector):
    """Time, quality and the 15 x 15 pixels around the star from the full-frame images of one sector (TESScut cubes)."""
    f = os.path.join(arg.data, 's%04d_cut.npz' % sector)
    if not os.path.exists(f):
        cam, ccd, start, n, columns = CUBES[sector][:5]; c, r = CORNER[sector]; key = 'tess/public/mast/tess-s%04d-%d-%d-cube.fits' % (sector, cam, ccd); os.makedirs(arg.data, exist_ok=True)
        with ThreadPoolExecutor(8) as ex: rows = list(ex.map(lambda k: np.frombuffer(get(key, start + ((r + k) * columns + c) * n * 8, start + ((r + k) * columns + c + 15) * n * 8 - 1), '>f4').reshape(15, n, 2)[:, :, 0], range(15)))
        end = start + (2 * n * columns * 2078 * 4 + 2879) // 2880 * 2880; h = get(key, end, end + 2880 * 100 - 1); j = 2880 * (h.index(b'END' + b' ' * 77) // 2880 + 1); H = fits.Header.fromstring(h[:j].decode('latin1')); size = H['NAXIS1'] * H['NAXIS2']; d = get(key, end + j, end + j + size - 1); T = fits.BinTableHDU.fromstring(h[:j] + d + b'\0' * (-size % 2880)).data
        np.savez(f, a=np.stack(rows).astype('f4'), t=(np.asarray(T['TSTART'], float) + np.asarray(T['TSTOP'], float)) / 2, q=np.asarray(T['DQUALITY'], int))
    z = np.load(f); return z['a'], z['t'], z['q']

def ten_minutes(t, y):
    """Median of every 10-minute step (steps counted from BTJD 0) and the share of the step that is covered."""
    i = np.floor(t * 144).astype(int); u, a = np.unique(i, return_index=True); a = np.append(a, len(i)); n = np.diff(a); full = 10 / (np.median(np.diff(t)) * 1440)
    return u, np.array([np.median(y[a[j]:a[j + 1]]) if n[j] > 3 else y[a[j]:a[j + 1]].mean() for j in range(len(u))]), np.minimum(n / full, max(1, 1 / full))

def official(sector):
    d = official_file(sector)[1].data; t, f = np.asarray(d['TIME'], float), np.asarray(d['PDCSAP_FLUX'], float); k = (np.asarray(d['QUALITY'], int) & BAD) == 0; k &= np.isfinite(t) & np.isfinite(f); return ten_minutes(t[k], f[k] / np.median(f[k]))

def from_pixels(sector):
    X, t, q = cutout(sector); x0, y0 = CUBES[sector][5:7]; sums = X.sum((0, 1)); ok = (q == 0) & np.isfinite(X).all((0, 1)) & (sums > .5 * np.nanmedian(sums)); X, t = X[:, :, ok], t[ok]; yy, xx = np.mgrid[:15, :15]; r = np.hypot(xx - x0, yy - y0); M = np.median(X, 2); far = r > 3.2; sky = far & (M <= np.percentile(M[far], 40)); s = np.median(X[sky], 0); B = X - s; mask = r < 2.1
    f = B[mask].sum(0); w = B[mask]; cx, cy = (w * xx[mask][:, None]).sum(0) / f, (w * yy[mask][:, None]).sum(0) / f; f = f / np.median(f); move = np.stack([cx, cy, s], 1); dip = np.abs((t - T0 + P0 / 2) % P0 - P0 / 2) < HALF; y = np.full(len(t), np.nan)
    for k in np.split(np.arange(len(t)), np.where(np.diff(t) > .5)[0] + 1):
        if len(k) < 100: continue
        w = max(3, int(round(.7 / np.median(np.diff(t[k]))))) | 1; g = max(1, w // 12)
        def fast(v): m = np.array([np.median(v[max(0, j - w // 2):j + w // 2 + 1]) for j in range(0, len(v), g)]); return v - m[np.minimum(np.arange(len(v)) // g, len(m) - 1)]
        A = np.stack([fast(move[k, j]) for j in range(3)], 1); A = np.clip(A / (1.4826 * np.median(np.abs(A), 0) + 1e-9), -6, 6); e = fast(f[k]); u = ~dip[k]
        for _ in range(4): co = np.linalg.lstsq(A[u], e[u], rcond=None)[0]; z = e - A @ co; u = ~dip[k] & (np.abs(z) < 4 * 1.4826 * np.median(np.abs(z[u])))
        y[k] = f[k] - A @ co
    k = np.isfinite(y); return ten_minutes(t[k], y[k])

if __name__ == '__main__':
    LIMIT, HEAD = 480000, 'btjd,flux_ppm,covered,sector\n'            # btjd: middle of the 10-minute step, BJD_TDB - 2457000; flux: ppm above the median of the sector; covered: tenths of the step with good images (30 for a 30-minute image, which covers three steps)
    for name, make, sectors in (('light_curve.csv', official, sorted(list(TWO_MINUTE) + list(FULL_FRAME))), ('light_curve_pixels.csv', from_pixels, sorted(CUBES))):
        parts = [HEAD]
        for s in sectors:
            i, f, c = make(s); block = ''.join('%.4f,%d,%d,%d\n' % ((a + .5) / 144, round(1e6 * (b - 1)), round(10 * e), s) for a, b, e in zip(i, f, c)); print(name, 'sector', s, len(i), 'steps, scatter %d ppm' % (1e6 * 1.4826 * np.median(np.abs(np.diff(f))) / 1.41), flush=True)
            if len(parts[-1]) + len(block) > LIMIT: parts.append(HEAD)     # a file may not exceed 500 KB: the later sectors go into name_2.csv
            parts[-1] += block
        for n, text in enumerate(parts): open(os.path.join(HERE, name if n == 0 else name.replace('.csv', '_%d.csv' % (n + 1))), 'w', newline='\n').write(text)
