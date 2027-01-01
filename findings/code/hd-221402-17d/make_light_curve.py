#!/usr/bin/env python3
"""HD 221402: makes the two light curves from public TESS data (open mirror of MAST; about 140 MB, downloaded once).
light_curve.csv         the official light curve (PDCSAP; two-minute data)
light_curve_pixels.csv  an independent light curve measured here from the raw full-frame images: fixed mask, sky from the faint pixels of the same image;
                        image motion and sky level are fitted out, with the predicted dips left out of that fit
Both are medians over 10 minutes (30-minute images: single points).     usage: python3 make_light_curve.py [--data FOLDER]          needs numpy and astropy"""
import argparse, io, os, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from astropy.io import fits

HERE = os.path.dirname(os.path.abspath(__file__)); ap = argparse.ArgumentParser(); ap.add_argument('--data', default=os.path.join(HERE, 'data')); arg, _ = ap.parse_known_args()
TIC, P0, T0, HALF = 382463166, 16.5158, 3160.896, 0.14                # period, mid-time (BTJD) and half length of the window (days): only used to leave the dips out of the image-motion fit
TWO_MINUTE = {2: '2018234235059-s0002-{}-0121-s', 28: '2020212050318-s0028-{}-0190-s', 29: '2020238165205-s0029-{}-0193-s', 68: '2023209231226-s0068-{}-0262-s', 69: '2023237165326-s0069-{}-0264-s', 96: '2025232030459-s0096-{}-0293-s', 105: '2026164183000-s0105-{}-0307-s', 106: '2026192185000-s0106-{}-0308-s'}                                  # sectors with two-minute data; the others: 'hlsp' product of TESS-SPOC from the full-frame images
FULL_FRAME = ()
# full-frame images: sector: camera, chip, first data byte, number of images, columns of the chip, column and row of the star in the 15 x 15 cut-out, pixels per arcsec to the east and north (from the headers of the images)
CUBES = {
    2: (2, 4, 5760, 1245, 2136, 6.721, 7.048, [[-0.04527, -0.0188], [0.01963, -0.04431]]),
    28: (2, 3, 5760, 3464, 2136, 7.139, 7.410, [[-0.0394, -0.03152], [0.02941, -0.03918]]),
    29: (2, 4, 5760, 3635, 2136, 6.764, 6.891, [[-0.04712, -0.01751], [0.01839, -0.04533]]),
    68: (2, 3, 5760, 11639, 2136, 6.606, 6.677, [[-0.0387, -0.03342], [0.03076, -0.03884]]),
    69: (2, 4, 5760, 10855, 2136, 6.586, 6.848, [[-0.04634, -0.01865], [0.02008, -0.04494]]),
    96: (2, 4, 5760, 10819, 2136, 7.207, 7.495, [[-0.04386, -0.02069], [0.02178, -0.04354]]),
    105: (2, 2, 5760, 11652, 2136, 7.310, 6.868, [[-0.00329, 0.04921], [-0.0488, -0.00488]]),
    106: (2, 4, 5760, 10982, 2136, 6.846, 6.602, [[-0.0112, -0.04785], [0.05005, -0.01011]]),
}
CORNER = {2: (1316, 1261), 28: (303, 1310), 29: (1760, 1311), 68: (162, 1104), 69: (1584, 997), 96: (946, 950), 105: (1346, 947), 106: (681, 76)}      # column and row of the first pixel of the cut-out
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
