#!/usr/bin/env python3
"""TIC 116158958: makes the two light curves from public TESS data (open mirror of MAST; about 220 MB, downloaded once).
light_curve.csv         the official light curve (PDCSAP; two-minute data for sectors 25 and 26, the TESS-SPOC product from the full-frame images for the others)
light_curve_pixels.csv  an independent light curve measured here from the raw full-frame images: fixed mask, sky from the faint pixels of the same image;
                        image motion and sky level are fitted out, with the predicted dips left out of that fit
Both are medians over 10 minutes (30-minute images: single points).     usage: python3 make_light_curve.py [--data FOLDER]          needs numpy and astropy"""
import argparse, io, os, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from astropy.io import fits

HERE = os.path.dirname(os.path.abspath(__file__)); ap = argparse.ArgumentParser(); ap.add_argument('--data', default=os.path.join(HERE, 'data')); arg, _ = ap.parse_known_args()
TIC, HALF = 116158958, 0.1; SIGNALS = {'b': (5.90809, 2702.518), 'c': (11.82138, 2699.543), 'd': (17.75031, 2693.991)}          # of the three signals: period, mid-time (BTJD); HALF: half length of the window (days): only used to leave the dips out of the image-motion fit
TWO_MINUTE = {25: '2020133194932-s0025-{}-0182-s', 26: '2020160202036-s0026-{}-0188-s'}                                  # sectors with two-minute data; the others: 'hlsp' product of TESS-SPOC from the full-frame images
FULL_FRAME = (40, 52, 53, 79, 80)
# full-frame images: sector: camera, chip, first data byte, number of images, columns of the chip, column and row of the star in the 15 x 15 cut-out, pixels per arcsec to the east and north (from the headers of the images)
CUBES = {
    25: (2, 4, 5760, 1169, 2136, 6.543, 6.864, [[0.04602, -0.01882], [0.0169, 0.04639]]),
    26: (2, 3, 5760, 1148, 2136, 6.678, 6.658, [[0.04805, 0.0023], [-0.00177, 0.04907]]),
    40: (2, 3, 5760, 3927, 2136, 6.650, 7.189, [[0.04733, 0.01604], [-0.01395, 0.04741]]),
    52: (2, 4, 5760, 3354, 2136, 6.968, 6.861, [[0.04663, -0.01519], [0.01372, 0.0473]]),
    53: (2, 3, 5760, 3466, 2136, 6.600, 7.418, [[0.04802, 0.0054], [-0.00452, 0.04893]]),
    79: (2, 4, 5760, 11454, 2136, 7.164, 7.060, [[0.04696, -0.01148], [0.01056, 0.04743]]),
    80: (3, 1, 5760, 11157, 2136, 6.902, 6.630, [[0.04703, 0.0095], [-0.00907, 0.04677]]),
}
CORNER = {25: (1455, 855), 26: (1756, 638), 40: (563, 886), 52: (1141, 766), 53: (1482, 667), 79: (860, 962), 80: (1230, 1687)}      # column and row of the first pixel of the cut-out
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
    f = B[mask].sum(0); w = B[mask]; cx, cy = (w * xx[mask][:, None]).sum(0) / f, (w * yy[mask][:, None]).sum(0) / f; f = f / np.median(f); move = np.stack([cx, cy, s], 1); dip = np.min([np.abs((t - T + P / 2) % P - P / 2) for P, T in SIGNALS.values()], 0) < HALF; y = np.full(len(t), np.nan)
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
