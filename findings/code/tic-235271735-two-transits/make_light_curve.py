#!/usr/bin/env python3
"""TIC 235271735: makes the light curves from public TESS data (open mirror of MAST and MAST itself; about 60 MB, downloaded once).
light_curve.csv         our light curve from the raw full-frame images of all six sectors: fixed mask of 2.1 pixels, sky from the faint pixels of the same image;
                        image motion and sky level are fitted out, with the two dips left out of that fit
light_curve_checks.csv  sectors 71 and 87 only, to compare the two dips: MIT's Quick-Look light (raw, and smoothed) and plain sums of our own in four circles around the star,
                        without any correction for image motion. Each column divided by its median.
Both are medians over 10 minutes (sector 6: single 30-minute images).     usage: python3 make_light_curve.py [--data FOLDER]          needs numpy and astropy"""
import argparse, io, os, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from astropy.io import fits

HERE = os.path.dirname(os.path.abspath(__file__)); ap = argparse.ArgumentParser(); ap.add_argument('--data', default=os.path.join(HERE, 'data')); arg, _ = ap.parse_known_args()
TIC, MIDDLES, HALF = 235271735, {71: 3257.7512, 87: 3685.6029}, 0.195             # middles of the two dips (BTJD) and half length of the window (days) that is left out of the image-motion fit
CIRCLES = (1.1, 1.5, 2.1, 2.9)                                                    # radii in pixels
# full-frame images: sector: camera, chip, first data byte, number of images, columns of the chip, column and row of the star in the 15 x 15 cut-out, pixels per arcsec to the east and north (from the headers of the images)
CUBES = {
    6: (1, 3, 5760, 993, 2136, 6.722, 7.138, [[-0.05031, 0.00129], [-0.00314, -0.04915]]),
    33: (1, 3, 5760, 3495, 2136, 6.569, 6.503, [[-0.04778, 0.00327], [-0.00392, -0.04810]]),
    71: (4, 2, 5760, 10932, 2136, 7.109, 6.501, [[-0.00790, -0.05203], [0.05248, -0.00313]]),
    72: (1, 1, 5760, 10702, 2136, 7.420, 7.273, [[0.00280, 0.05134], [-0.04994, 0.00560]]),
    87: (1, 3, 5760, 11350, 2136, 6.508, 6.612, [[-0.04786, 0.00283], [-0.00339, -0.04861]]),
    111: (1, 3, 5760, 8228, 2136, 6.810, 7.329, [[-0.03801, -0.03513], [0.03191, -0.03899]]),
}
CORNER = {6: (401, 1062), 33: (1558, 1040), 71: (1984, 104), 72: (175, 768), 87: (1756, 781), 111: (105, 762)}      # column and row of the first pixel of the cut-out
MIRROR = 'https://stpubdata.s3.us-east-1.amazonaws.com/'

def get(key, a=None, b=None):
    h = {} if a is None else {'Range': 'bytes=%d-%d' % (a, b)}
    for k in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(MIRROR + key, headers=h), timeout=120).read()
        except OSError as e:
            err = e
            if getattr(e, 'code', 0) in (403, 404): break
    raise err

def quick_look(sector):
    """MIT's Quick-Look light curve of the star (file of about 0.7 MB)."""
    f = os.path.join(arg.data, 'qlp_s%04d.fits' % sector); t = '%016d' % TIC
    if not os.path.exists(f):
        os.makedirs(arg.data, exist_ok=True); u = 'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/qlp/s%04d/%s/hlsp_qlp_tess_ffi_s%04d-%s_tess_v01_llc.fits' % (sector, '/'.join((t[:4], t[4:8], t[8:12], t[12:])), sector, t); b = urllib.request.urlopen(u, timeout=120).read(); open(f, 'wb').write(b)
    return fits.getdata(f, 1)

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

def from_pixels(sector):
    X, t, q = cutout(sector); x0, y0 = CUBES[sector][5:7]; sums = X.sum((0, 1)); ok = (q == 0) & np.isfinite(X).all((0, 1)) & (sums > .5 * np.nanmedian(sums)); X, t = X[:, :, ok], t[ok]; yy, xx = np.mgrid[:15, :15]; r = np.hypot(xx - x0, yy - y0); M = np.median(X, 2); far = r > 3.2; sky = far & (M <= np.percentile(M[far], 40)); s = np.median(X[sky], 0); B = X - s; mask = r < 2.1
    f = B[mask].sum(0); w = B[mask]; cx, cy = (w * xx[mask][:, None]).sum(0) / f, (w * yy[mask][:, None]).sum(0) / f; f = f / np.median(f); move = np.stack([cx, cy, s], 1); dip = np.abs(t - MIDDLES.get(sector, 0)) < HALF; y = np.full(len(t), np.nan)
    for k in np.split(np.arange(len(t)), np.where(np.diff(t) > .5)[0] + 1):
        if len(k) < 100: continue
        w = max(3, int(round(.7 / np.median(np.diff(t[k]))))) | 1; g = max(1, w // 12)
        def fast(v): m = np.array([np.median(v[max(0, j - w // 2):j + w // 2 + 1]) for j in range(0, len(v), g)]); return v - m[np.minimum(np.arange(len(v)) // g, len(m) - 1)]
        A = np.stack([fast(move[k, j]) for j in range(3)], 1); A = np.clip(A / (1.4826 * np.median(np.abs(A), 0) + 1e-9), -6, 6); e = fast(f[k]); u = ~dip[k]
        for _ in range(4): co = np.linalg.lstsq(A[u], e[u], rcond=None)[0]; z = e - A @ co; u = ~dip[k] & (np.abs(z) < 4 * 1.4826 * np.median(np.abs(z[u])))
        y[k] = f[k] - A @ co
    k = np.isfinite(y); return ten_minutes(t[k], y[k])

def circles(sector):
    """Plain sums in four circles around the star minus the local sky, every 10 minutes."""
    X, t, q = cutout(sector); ok = (q == 0) & np.isfinite(X).all((0, 1)); X, t = X[:, :, ok].astype(float), t[ok]; yy, xx = np.mgrid[:15, :15]; r = np.hypot(xx - CUBES[sector][5], yy - CUBES[sector][6]); M = np.median(X, 2); far = r > 3.2; sky = far & (M <= np.percentile(M[far], 40)); B = X - np.median(X[sky], 0)
    return [ten_minutes(t, B[r < R].sum(0))[:2] for R in CIRCLES]

if __name__ == '__main__':
    with open(os.path.join(HERE, 'light_curve.csv'), 'w', newline='\n') as o:
        o.write('btjd,flux_ppm,covered,sector\n')            # btjd: middle of the 10-minute step, BJD_TDB - 2457000; flux: ppm above the median of the sector; covered: tenths of the step with good images (30 for a 30-minute image, which covers three steps)
        for s in sorted(CUBES):
            i, f, c = from_pixels(s); f = f / np.median(f); o.write(''.join('%.4f,%d,%d,%d\n' % ((a + .5) / 144, round(1e6 * (b - 1)), round(10 * e), s) for a, b, e in zip(i, f, c))); print('sector', s, len(i), 'steps, scatter %d ppm' % (1e6 * 1.4826 * np.median(np.abs(np.diff(f))) / 1.41), flush=True)
    with open(os.path.join(HERE, 'light_curve_checks.csv'), 'w', newline='\n') as o:
        o.write('btjd,sector,qlp_raw,qlp_smoothed,' + ','.join('circle_%.1f' % R for R in CIRCLES) + '\n')
        for s in MIDDLES:
            d = quick_look(s); q = (np.asarray(d['QUALITY'], int) & 8191) == 0; L = []
            for c in ('SAP_FLUX', 'DET_FLUX'): v = np.asarray(d[c], float); k = q & np.isfinite(v); L.append(ten_minutes(np.asarray(d['TIME'], float)[k], v[k])[:2])
            L = [dict(zip(u.tolist(), y / np.median(y))) for u, y in L + circles(s)]
            for u in sorted(set().union(*L)): o.write('%.4f,%d,%s\n' % ((u + .5) / 144, s, ','.join('%.6f' % v[u] if u in v else '' for v in L)))
    print('light_curve_checks.csv written')
