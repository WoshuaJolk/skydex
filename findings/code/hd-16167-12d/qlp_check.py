#!/usr/bin/env python3
"""HD 16167: are the dips also there in the quick-look light curves (QLP) that MIT made independently from the same images? They exist for sectors 3, 30 and 97.
At every predicted moment the mean light within 2.5 hours of mid-transit is compared with a curve of order 2 through the light beside it (3.5 to 17 hours away). The same measurement every 0.07 days, away from the
predicted moments, gives the error. In sector 3 only the time of normal observing is used (BTJD 1385.9 to 1406.2, as in the official light; before and after it the spacecraft was tested). The period and the time are those of the official light and the raw images (results.json); nothing is fitted here.
usage: python3 qlp_check.py   (downloads three small files from MAST's public mirror; writes qlp_check.json; needs numpy and astropy)"""
import io, json, os, urllib.request
import numpy as np
from astropy.io import fits

HERE = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(HERE, 'results.json'))); P, T0 = R['period_d'][0], R['mid_time_bjd_tdb'][0] - 2457000; HALF = 2.5 / 24
URL = 'https://stpubdata.s3.us-east-1.amazonaws.com/mast/hlsp/qlp/s%04d/0000/0000/9159/5821/hlsp_qlp_tess_ffi_s%04d-0000000091595821_tess_v01_llc.fits'

def light(sector):
    h = fits.open(io.BytesIO(urllib.request.urlopen(URL % (sector, sector), timeout=60).read())); d = h[1].data; name = 'SYS_RM_FLUX' if 'SYS_RM_FLUX' in d.names else 'SAP_FLUX'          # MIT's own corrected light where it exists
    t, y, q = d['TIME'].astype(float), d[name].astype(float), d['QUALITY'].astype(int); g = np.isfinite(t) & np.isfinite(y) & ((q & 0xffff & ~(1 << 12)) == 0); g &= (sector != 3) | ((t > 1385.9) & (t < 1406.2)); return name, t[g], 1e6 * (y[g] / np.median(y[g]) - 1)

def dip(t, y, c):
    x = t - c; inside, beside = np.abs(x) < HALF, (np.abs(x) > HALF + 1 / 24) & (np.abs(x) < .71)
    if inside.sum() * np.median(np.diff(t)) < .6 * 2 * HALF or min((x[beside] < 0).sum(), (x[beside] > 0).sum()) * np.median(np.diff(t)) < .15: return None
    k = beside.copy()
    for _ in range(3): p = np.polyfit(x[k], y[k], 2); r = y - np.polyval(p, x); k = beside & (np.abs(r) < 4 * 1.4826 * np.median(np.abs(r[k])))
    return -r[inside].mean()

out = []
for s in (3, 30, 97):
    name, t, y = light(s); far = [dip(t, y, c) for c in np.arange(t[0], t[-1], .07) if abs((c - T0 + P / 2) % P - P / 2) > .4]; far = np.array([v for v in far if v is not None]); mid, err = np.median(far), 1.4826 * np.median(np.abs(far - np.median(far)))
    for n in range(int(np.ceil((t[0] - T0) / P)), int((t[-1] - T0) // P) + 1):
        v = dip(t, y, T0 + n * P); v is not None and out.append(dict(sector=s, column=name, mid_btjd=round(T0 + n * P, 3), depth_ppm=round(float(v - mid)), error_ppm=round(float(err)), other_moments=len(far)))
d, e = (np.array([v[k] for v in out], float) for k in ('depth_ppm', 'error_ppm')); w = e**-2; m = (w * d).sum() / w.sum(); res = dict(dips=out, depth_ppm=round(float(m)), error_ppm=round(float(w.sum()**-.5)), sigma=round(float(m * w.sum()**.5), 1), chi2=round(float((w * (d - m)**2).sum()), 1), degrees_of_freedom=len(d) - 1)
json.dump(res, open(os.path.join(HERE, 'qlp_check.json'), 'w'), indent=1); [print(v) for v in out]; print({k: v for k, v in res.items() if k != 'dips'})
