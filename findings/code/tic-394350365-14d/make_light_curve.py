#!/usr/bin/env python3
"""TIC 394350365: makes the two light curves from public TESS files (about 400 MB, downloaded once from MAST's open mirror).
light_curve.csv         the official light curve (PDCSAP; two-minute data, in sectors 65 and 66 the 200-second TESS-SPOC product)
light_curve_pixels.csv  an independent light curve measured here from the raw pixels: fixed mask, sky from the faint pixels of the same image;
                        image motion and sky level are fitted out, with the predicted dips left out of that fit
Both are medians over 10 minutes.     usage: python3 make_light_curve.py [--data FOLDER]          needs numpy and astropy"""
import argparse, os, urllib.request
import numpy as np
from astropy.io import fits

HERE = os.path.dirname(os.path.abspath(__file__)); ap = argparse.ArgumentParser(); ap.add_argument('--data', default=os.path.join(HERE, 'data')); arg = ap.parse_args()
TIC, P0, T0 = 394350365, 14.3188, 2493.972                       # period and mid-time are only used to leave the dips out of the image-motion fit
STAMP = {11: '2019112060037-s0011-{}-0143-s', 12: '2019140104343-s0012-{}-0144-s', 13: '2019169103026-s0013-{}-0146-s', 38: '2021118034608-s0038-{}-0209-s', 39: '2021146024351-s0039-{}-0210-s', 93: '2025154050500-s0093-{}-0290-s'}
BAD = 1 | 2 | 4 | 8 | 16 | 32 | 128 | 512 | 4096 | 8192 | 16384 | 32768   # TESS quality flags that are left out
MIRROR = 'https://stpubdata.s3.us-east-1.amazonaws.com/'

def names(sector):
    """Addresses of the light curve and of the pixel file of one sector."""
    t = '%016d' % TIC; q = '/'.join((t[:4], t[4:8], t[8:12], t[12:]))
    if sector in (65, 66): b = MIRROR + 'mast/hlsp/tess-spoc/s%04d/target/%s/hlsp_tess-spoc_tess_phot_%s-s%04d_tess_v1_' % (sector, q, t, sector)
    else: b = MIRROR + 'tess/public/tid/s%04d/%s/tess%s_' % (sector, q, STAMP[sector].format(t))
    return b + 'lc.fits', b + 'tp.fits'

def load(sector, k):
    f = os.path.join(arg.data, 's%04d_%s.fits' % (sector, ('lc', 'tp')[k]))
    if not os.path.exists(f):
        os.makedirs(arg.data, exist_ok=True); b = urllib.request.urlopen(names(sector)[k], timeout=600).read(); open(f, 'wb').write(b)
    return fits.open(f, memmap=False)

def ten_minutes(t, y):
    """Median of every 10-minute step (steps counted from BTJD 0) and the share of the step that is covered."""
    i = np.floor(t * 144).astype(int); u, a = np.unique(i, return_index=True); a = np.append(a, len(i)); n = np.diff(a); full = 10 / (np.median(np.diff(t)) * 1440)
    return u, np.array([np.median(y[a[j]:a[j + 1]]) if n[j] > 3 else y[a[j]:a[j + 1]].mean() for j in range(len(u))]), np.minimum(n / full, 1)

def official(sector):
    d = load(sector, 0)[1].data; t, f = np.asarray(d['TIME'], float), np.asarray(d['PDCSAP_FLUX'], float); k = (np.asarray(d['QUALITY'], int) & BAD) == 0; k &= np.isfinite(t) & np.isfinite(f); return ten_minutes(t[k], f[k] / np.median(f[k]))

def from_pixels(sector):
    d = load(sector, 1)[1].data; t, X = np.asarray(d['TIME'], float), np.asarray(d['FLUX'], 'f4'); good = (np.asarray(d['QUALITY'], int) & BAD) == 0; g = np.isfinite(np.nanmedian(X[good], 0)); ok = good & np.isfinite(t) & np.isfinite(X[:, g]).all(1); t, X = t[ok], X[ok]
    M = np.median(X, 0); base = np.nanpercentile(M[g], 15); yy, xx = np.mgrid[:M.shape[0], :M.shape[1]]; near = np.hypot(xx - M.shape[1] / 2 + .5, yy - M.shape[0] / 2 + .5) < 2.5; c = np.unravel_index(np.nanargmax(np.where(near, M, np.nan)), M.shape)
    mask = g & (M - base > .12 * (M[c] - base)) & (np.hypot(xx - c[1], yy - c[0]) < 3.2); sky = np.median(X[:, g & (M < np.nanpercentile(M[g], 30)) & ~mask], 1); f = X[:, mask].sum(1) - mask.sum() * sky; f = f / np.median(f)
    move = np.nan_to_num(np.stack([np.asarray(d['POS_CORR1'], float)[ok], np.asarray(d['POS_CORR2'], float)[ok], sky], 1)); dip = np.abs((t - T0 + P0 / 2) % P0 - P0 / 2) < 1.3 / 24; y = np.full(len(t), np.nan)
    for s in np.split(np.arange(len(t)), np.where(np.diff(t) > .5)[0] + 1):
        if len(s) < 100: continue
        w = max(3, int(round(.5 / np.median(np.diff(t[s]))))) | 1; q = max(1, w // 12)
        def fast(v): m = np.array([np.median(v[max(0, k - w // 2):k + w // 2 + 1]) for k in range(0, len(v), q)]); return v - m[np.minimum(np.arange(len(v)) // q, len(m) - 1)]
        A = np.stack([fast(move[s, j]) for j in range(3)], 1); A = A / (A.std(0) + 1e-9); r = fast(f[s]); k = ~dip[s]
        for _ in range(4): co = np.linalg.lstsq(A[k], r[k], rcond=None)[0]; z = r - A @ co; k = ~dip[s] & (np.abs(z) < 4 * 1.4826 * np.median(np.abs(z[k])))
        y[s] = f[s] - A @ co
    k = np.isfinite(y); return ten_minutes(t[k], y[k])

if __name__ == '__main__':
    for name, make in (('light_curve.csv', official), ('light_curve_pixels.csv', from_pixels)):
        with open(os.path.join(HERE, name), 'w', newline='\n') as out:
            out.write('btjd,flux_ppm,covered\n')                  # btjd: middle of the 10-minute step, BJD_TDB - 2457000; flux: ppm above the median of the sector; covered: tenths of the step with good images
            for s in (11, 12, 13, 38, 39, 65, 66, 93):
                i, f, c = make(s); [out.write('%.4f,%d,%d\n' % ((a + .5) / 144, round(1e6 * (b - 1)), round(10 * e))) for a, b, e in zip(i, f, c)]; print(name, 'sector', s, len(i), 'steps', flush=True)
