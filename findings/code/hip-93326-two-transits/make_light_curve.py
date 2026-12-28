#!/usr/bin/env python3
"""HIP 93326 (TIC 350883383): makes light_curve_dips.csv and light_curve_other.csv from the raw TESS full-frame images.

Downloads small cut-outs from the public TESScut service (about 0.8 GB): the star in every sector that saw it, and 14 bright neighbours in the
two sectors with a dip (40 and 54). In those two sectors it takes out what the neighbours on the same detector share: image motion and common noise.
Two versions are written: flux_blind, cleaned without knowing about the dips, and flux, for which the dips were left out of the cleaning fit (used for
the measurements). The other sectors hold the star's own raw light only.     usage: python3 make_light_curve.py [--data FOLDER]
Needs numpy and astropy."""
import argparse, csv, io, os, urllib.request, zipfile
from multiprocessing import Pool
import numpy as np
from astropy.io import fits

STAR, SECTORS, DIPS, HALF = (285.13082, 22.26513), (40, 53, 54, 80, 81), {40: 2416.7624, 54: 2773.66}, 0.18        # dips: sector and middle (BJD_TDB - 2457000), only used to leave them out of 'flux'
NEIGHBOURS = [('TYC1597-905-1', 285.365735, 22.213366), ('TYC1597-1037-1', 285.261298, 22.068698), ('TYC1597-621-1', 284.874288, 22.278473),
              ('TYC1597-827-1', 285.438481, 22.235811), ('TYC2122-63-1', 285.249846, 22.559572), ('TYC1597-1721-1', 285.461923, 22.124759),
              ('TYC1597-887-1', 285.499126, 22.163904), ('TYC2122-1493-1', 285.180058, 22.627003), ('TYC1597-781-1', 284.781199, 22.439268),
              ('TYC1597-949-1', 284.703702, 22.203680), ('TYC2122-1573-1', 284.765424, 22.500888), ('TYC2122-539-1', 285.441713, 22.571604),
              ('TYC1597-889-1', 284.733734, 22.471940), ('TYC1597-1625-1', 285.553739, 22.037755)]
HERE = os.path.dirname(os.path.abspath(__file__)); ap = argparse.ArgumentParser(); ap.add_argument('--data', default=os.path.join(HERE, 'data')); arg = ap.parse_args(); mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))

def images(name, ra, dec, sector, size):
    f = os.path.join(arg.data, '%s_s%04d.fits' % (name, sector))
    if not os.path.exists(f):
        os.makedirs(arg.data, exist_ok=True); u = 'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=%.6f&dec=%.6f&y=%d&x=%d&units=px&sector=%d' % (ra, dec, size, size, sector)
        z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(u, timeout=300).read())); open(f, 'wb').write(z.read([n for n in z.namelist() if n.endswith('.fits')][0]))
    h = fits.getheader(f, 0); d = fits.getdata(f, 1); return (h['CAMERA'], h['CCD']), d['TIME'].astype(float), d['FLUX'].astype(float), d['QUALITY']

def measure(F):
    """Brightness in an aperture that follows the star's image, minus the local sky; and the centre of light within 2.6 pixels."""
    m = np.median(F, 0); m = m - np.percentile(m, 15); ny, nx = m.shape; Y, X = np.mgrid[:ny, :nx]; cy, cx = np.unravel_index(np.argmax(np.where(np.hypot(X - nx // 2, Y - ny // 2) < 2.6, m, -1)), m.shape); ap = np.zeros(m.shape, bool); ap[cy, cx] = True
    for _ in range(6):
        g = ap.copy(); g[1:] |= ap[:-1]; g[:-1] |= ap[1:]; g[:, 1:] |= ap[:, :-1]; g[:, :-1] |= ap[:, 1:]; ap = g & (m > .06 * m[cy, cx])
    r = np.hypot(X - cx, Y - cy); sky = (r > 3.5) & (m < np.percentile(m[r > 3.5], 45)); b = np.median(F[:, sky], 1); y = (F[:, ap] - b[:, None]).sum(1); w = np.clip(F - b[:, None, None], 0, None) * (r < 2.6); s = w.sum((1, 2))
    return y / np.median(y), (w * X).sum((1, 2)) / s, (w * Y).sum((1, 2)) / s, b

def sector(s):
    det, t, F, q = images('target', *STAR, s, 15); ok = np.isfinite(t) & (q & 703 == 0) & np.isfinite(F).all((1, 2)) & (F.sum((1, 2)) > 0); t, F = t[ok], F[ok]
    k = max(1, int(round(.0208 / np.median(np.diff(t))))); seg = np.r_[0, np.cumsum(np.diff(t) > .3)]; I = []                     # half-hour means, never across a pause
    for g in np.unique(seg): i = np.where(seg == g)[0]; n = len(i) // k; I += [(g, x) for x in i[:n * k].reshape(n, k)] if n >= 40 else []
    G = np.array([a for a, _ in I]); idx = np.array([b for _, b in I]); T = t[idx].mean(1)
    def halfhour(v, tv):
        j = np.clip(np.searchsorted(tv, t[idx]), 0, len(tv) - 1); z = v[j]; md = np.median(z, 1)[:, None]; g = np.abs(z - md) < 4 * mad(np.diff(v)) / 2**.5; return np.where(g.any(1), (z * g).sum(1) / np.maximum(g.sum(1), 1), md[:, 0])
    y1, *rest = measure(F); y, x0, y0, b = [halfhour(v, t) for v in (y1, *rest)]
    if s not in DIPS: print('sector', s, len(T), 'half hours', flush=True); return s, [[s, int(G[i]), '%.4f' % T[i], '%.5f' % y[i]] for i in range(len(T))], []
    L, MX, MY = [], [], []
    for name, ra, dec in NEIGHBOURS:
        d2, tn, Fn, _ = images(name, ra, dec, s, 11)
        if d2 != det: continue
        ok = np.isfinite(tn) & np.isfinite(Fn).all((1, 2)) & (Fn.sum((1, 2)) > 0); a = [halfhour(v, tn[ok]) for v in measure(Fn[ok])]
        if mad(np.diff(a[0])) / 2**.5 < 8e-4: L.append(a[0]); MX.append(a[1] - np.median(a[1])); MY.append(a[2] - np.median(a[2]))
    mx, my = np.median(MX, 0), np.median(MY, 0); out = {}; z = lambda v: (v - v.mean()) / v.std()
    for version in ('blind', 'masked'):
        o = np.full(len(T), np.nan)
        for g in np.unique(G):
            j = G == g; tg = T[j]; u = (tg - tg.mean()) / (np.ptp(tg) / 2); slow = np.array([np.exp(-.5 * ((tg - c) / .7)**2) for c in np.arange(tg[0], tg[-1], 1.)]).T
            R = np.array([l[j] - np.convolve(np.pad(l[j], 24, mode='edge'), np.ones(49) / 49, 'valid') for l in L]); R = np.clip(R / np.array([mad(r) for r in R])[:, None], -5, 5); shared = np.linalg.svd(R - R.mean(1)[:, None], full_matrices=False)[2][:3]
            X, Y = z(mx[j]), z(my[j]); A = np.column_stack([np.ones(j.sum()), u, slow, X, Y, X * X, Y * Y, X * Y, z(b[j]), z(b[j])**2, *shared]); keep = np.ones(j.sum())
            if version == 'masked': keep[np.abs(tg - DIPS[s]) < HALF] = 0
            V = keep.copy(); damp = np.diag(np.r_[0, 0, np.full(A.shape[1] - 2, 1e-3)])
            for _ in range(4): c = np.linalg.solve((A * V[:, None]).T @ A + damp, A.T @ (V * y[j])); r = y[j] - A @ c; sd = 1.4826 * np.median(np.abs(r[V > 0])); V = keep * (r < 3.5 * sd) * (r > -6 * sd)
            o[j] = 1 + r - np.median(r[keep > 0])
        out[version] = o
    print('sector', s, len(T), 'half hours,', len(L), 'neighbours, scatter %.0f ppm' % (mad(np.diff(out['blind'])) / 2**.5 * 1e6), flush=True)
    k = max(1, int(round(.00694 / np.median(np.diff(t))))); near = np.where(np.abs(t - DIPS[s]) < .8)[0]; seg = np.r_[0, np.cumsum(np.diff(t[near]) > .012)]; fine = []      # ten-minute light around the dip: same cleaning, read between the half hours
    for g in np.unique(seg):
        i = near[seg == g]
        for q in range(0, len(i) - k + 1, k): a = i[q:q + k]; c = t[a].mean(); h = np.argmin(np.abs(T - c)); w = G == G[h]; fine.append([s, '%.5f' % c, '%.6f' % (y1[a].mean() - np.interp(c, T[w], (y - out['masked'])[w]))]) if abs(T[h] - c) < .02 else 0
    return s, [[s, int(G[i]), '%.5f' % T[i], '%.6f' % y[i], '%.6f' % out['blind'][i], '%.6f' % out['masked'][i], '%.5f' % x0[i], '%.5f' % y0[i], '%.5f' % mx[i], '%.5f' % my[i]] for i in range(len(T))], fine

if __name__ == '__main__':
    with Pool(int(os.environ.get('JOBS', 5))) as p: R = p.map(sector, SECTORS)
    for name, head, sel in (('light_curve_dips.csv', 'sector part time_btjd raw_flux flux_blind flux star_x star_y field_x field_y', lambda s: s in DIPS), ('light_curve_other.csv', 'sector part time_btjd raw_flux', lambda s: s not in DIPS)):
        w = csv.writer(open(os.path.join(HERE, name), 'w', newline='')); w.writerow(head.split()); [w.writerows(r) for s, r, _ in R if sel(s)]
    w = csv.writer(open(os.path.join(HERE, 'light_curve_10min.csv'), 'w', newline='')); w.writerow('sector time_btjd flux'.split()); [w.writerows(f) for *_, f in R]
