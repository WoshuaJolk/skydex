#!/usr/bin/env python3
"""TIC 235271735: do other stars on the same TESS detector dim at the same two moments? That would point to a fault of the camera.
Takes stars of TESS magnitude 9.0 to 11.5 within 1.2 degrees, nearest first, that have MIT's Quick-Look light in the sector on the same camera and chip (up to 25), and measures each at the moments of the two dips
in the same way as the star itself: mean of the raw light within 2.5 hours of the moment against a parabola through the light 4 to 18 hours away. The error is the scatter of the same measurement at other moments.
usage: python3 compare_stars.py [--data FOLDER]    (about 40 MB from MAST; writes compare_stars.json; needs numpy and astropy)"""
import json, os, urllib.parse, urllib.request, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from astropy.io import fits
from make_light_curve import CUBES, HERE, MIDDLES, TIC, arg, ten_minutes

warnings.filterwarnings('ignore'); RA, DEC = 103.058024, 11.028088; mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))

def stars():
    f = os.path.join(arg.data, 'compare_stars_list.json')
    if not os.path.exists(f):
        q = dict(service='Mast.Catalogs.Filtered.Tic.Position', format='json', params=dict(columns='ID,Tmag,ra,dec', filters=[dict(paramName='Tmag', values=[dict(min=9.0, max=11.5)])], ra=RA, dec=DEC, radius=1.2)); b = urllib.request.urlopen('https://mast.stsci.edu/api/v0/invoke', data=('request=' + urllib.parse.quote(json.dumps(q))).encode(), timeout=280).read(); open(f, 'wb').write(b)
    d = json.load(open(f))['data']; return [int(x['ID']) for x in sorted(d, key=lambda x: np.hypot((x['ra'] - RA) * np.cos(np.radians(DEC)), x['dec'] - DEC)) if int(x['ID']) != TIC]

def light(tic, sector):
    f = os.path.join(arg.data, 'c%d_%d.fits' % (sector, tic)); t = '%016d' % tic
    if not os.path.exists(f):
        try: b = urllib.request.urlopen('https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:HLSP/qlp/s%04d/%s/hlsp_qlp_tess_ffi_s%04d-%s_tess_v01_llc.fits' % (sector, '/'.join((t[:4], t[4:8], t[8:12], t[12:])), sector, t), timeout=60).read()
        except OSError: return None
        open(f, 'wb').write(b)
    h = fits.getheader(f, 0); d = fits.getdata(f, 1); return ((h['CAMERA'], h['CCD']), np.asarray(d['TIME'], float), np.asarray(d['SAP_FLUX'], float), np.asarray(d['QUALITY'], int))

def depth(t, f, e, lo=4., hi=18., half=2.5):
    h = (t - e) * 24; i = np.abs(h) < hi; h, y = h[i], f[i]; o = np.abs(h) > lo
    if (h[o] < 0).sum() < 50 or (h[o] > 0).sum() < 50: return np.nan
    for _ in range(3): c = np.polyfit(h[o], y[o], 2); r = 1e6 * (y / np.polyval(c, h) - 1); o = (np.abs(h) > lo) & (np.abs(r) < 4 * mad(r[o]))
    i = np.abs(h) < half; return -r[i].mean() if i.sum() > .7 * 12 * half else np.nan

if __name__ == '__main__':
    R = {}; L = stars()
    for s, m in MIDDLES.items():
        rows = []
        for a in range(0, 60, 10):                                    # two connections at a time; stops at 25 stars
            with ThreadPoolExecutor(2) as ex: got = list(ex.map(lambda k: light(k, s), L[a:a + 10]))
            for g in got:
                if g is None or g[0] != CUBES[s][:2] or len(rows) >= 25: continue
                k = ((g[3] & 8191) == 0) & np.isfinite(g[1]) & np.isfinite(g[2]); t, y = ten_minutes(g[1][k], g[2][k])[:2]; t = (t + .5) / 144; d = depth(t, y, m); v = np.array([depth(t, y, e) for e in np.arange(t[0] + .5, t[-1] - .5, .2) if abs(e - m) > 1.1]); v = v[np.isfinite(v)]
                if np.isfinite(d) and len(v) > 30: rows.append((d, mad(v)))
            if len(rows) >= 25: break
        r = np.array(rows); R['sector %d' % s] = dict(stars=len(r), median_depth_ppm=round(float(np.median(r[:, 0]))), scatter_ppm=round(float(mad(r[:, 0]))), median_error_ppm=round(float(np.median(r[:, 1]))), dips_of_1200_ppm_and_3_errors=int(((r[:, 0] > 1200) & (r[:, 0] > 3 * r[:, 1])).sum()), depths_ppm=[round(float(x)) for x in r[:, 0]], errors_ppm=[round(float(x)) for x in r[:, 1]])
        print('sector', s, {k: v for k, v in R['sector %d' % s].items()}, flush=True)
    json.dump(R, open(os.path.join(HERE, 'compare_stars.json'), 'w'), indent=1)
