#!/usr/bin/env python3
"""TIC 364393119: are the dips also there in the quick-look light curves (QLP) that MIT made independently from the same images? They exist for sectors 61, 62, 63, 64, 65, 66, 67, 68, 69, 87, 88, 89, 90, 93, 94, 95, 96, 97 and 98.
As in halves.py, every dip is measured against a smooth curve (polynomial of order 2) through the light beside it, which reaches 18.0 hours to both sides of its middle; the 7.4 hours around the middle are left out of the curve. The same measurement every 0.07 days, away from the
predicted moments, gives the error. The period and the time are those of results.json; nothing is fitted here.
usage: python3 qlp_check.py   (downloads 19 small files from MAST's public mirror; writes qlp_check.json; needs numpy and astropy)"""
import io, json, os, urllib.request
import numpy as np
from astropy.io import fits

HERE = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(HERE, 'results.json'))); P, T0 = R['period_d'][0], R['mid_time_bjd_tdb'][0] - 2457000; LENGTH, REACH, ORDER = 6.0 / 24, 3.0, 2
FILES = {61: 1, 62: 1, 63: 1, 64: 1, 65: 1, 66: 1, 67: 1, 68: 1, 69: 1, 87: 1, 88: 1, 89: 1, 90: 1, 93: 1, 94: 1, 95: 1, 96: 1, 97: 1, 98: 1}          # sector: version of the file
URL = 'https://stpubdata.s3.us-east-1.amazonaws.com/mast/hlsp/qlp/s%04d/0000/0003/6439/3119/hlsp_qlp_tess_ffi_s%04d-0000000364393119_tess_v%02d_llc.fits'

def light(sector):
    h = fits.open(io.BytesIO(urllib.request.urlopen(URL % (sector, sector, FILES[sector]), timeout=60).read())); d = h[1].data; name = 'SYS_RM_FLUX' if 'SYS_RM_FLUX' in d.names else 'SAP_FLUX'          # MIT's own corrected light where it exists
    t, y, q = d['TIME'].astype(float), d[name].astype(float), d['QUALITY'].astype(int); g = np.isfinite(t) & np.isfinite(y) & ((q & 0xffff & ~(1 << 12)) == 0); return name, t[g], 1e6 * (y[g] / np.median(y[g]) - 1)

def dip(t, y, c):
    x = t - c; near = np.abs(x) < REACH * LENGTH; inside, good = np.abs(x) < .47 * LENGTH, near & (np.abs(x) > .62 * LENGTH); step = np.median(np.diff(t))
    if inside.sum() * step < .56 * LENGTH or min((x[good] < 0).sum(), (x[good] > 0).sum()) * step < .7 * (REACH - .62) * LENGTH: return None
    out = good.copy(); X = np.vander(x / (REACH * LENGTH), ORDER + 1)
    for _ in range(3): r = y - X @ np.linalg.lstsq(X[good], y[good], rcond=None)[0]; good = out & (np.abs(r) < 4 * 1.4826 * np.median(np.abs(r[good])))
    return -r[inside].mean()

out = []
for s in FILES:
    name, t, y = light(s); far = [dip(t, y, c) for c in np.arange(t[0], t[-1], .07) if abs((c - T0 + P / 2) % P - P / 2) > (REACH + .5) * LENGTH]; far = np.array([v for v in far if v is not None]); mid, err = np.median(far), 1.4826 * np.median(np.abs(far - np.median(far)))
    for n in range(int(np.ceil((t[0] - T0) / P)), int((t[-1] - T0) // P) + 1):
        v = dip(t, y, T0 + n * P); v is not None and out.append(dict(sector=s, column=name, mid_btjd=round(T0 + n * P, 3), depth_ppm=round(float(v - mid)), error_ppm=round(float(err)), other_moments=len(far)))
d, e = (np.array([v[k] for v in out], float) for k in ('depth_ppm', 'error_ppm')); w = e**-2; m = (w * d).sum() / w.sum(); res = dict(dips=out, depth_ppm=round(float(m)), error_ppm=round(float(w.sum()**-.5)), sigma=round(float(m * w.sum()**.5), 1), chi2=round(float((w * (d - m)**2).sum()), 1), degrees_of_freedom=len(d) - 1)
json.dump(res, open(os.path.join(HERE, 'qlp_check.json'), 'w'), indent=1); [print(v) for v in out]; print({k: v for k, v in res.items() if k != 'dips'})
