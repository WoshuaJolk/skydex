#!/usr/bin/env python3
"""HD 80960 (TIC 423274720): makes light_curve.csv from the raw TESS full-frame images.

Downloads small cut-outs of the star and of 12 bright neighbours on the same detector (public TESScut service, sectors 8, 35, 62, 89
and 99, about 1.3 GB), measures brightness and centre of light, and takes out what the neighbours share: image motion and common noise.
Two versions are written: flux_blind, cleaned without knowing about any dip (used for the period search), and flux, for which the
dips themselves were left out of the cleaning fit (used for the measurements).     usage: python3 make_light_curve.py [--data FOLDER]
Needs numpy and astropy."""
import argparse, csv, io, os, urllib.request, zipfile
from multiprocessing import Pool
import numpy as np
from astropy.io import fits

HERE = os.path.dirname(os.path.abspath(__file__)); ap = argparse.ArgumentParser(); ap.add_argument('--data', default=os.path.join(HERE, 'data')); arg = ap.parse_args()
STAR, SECTORS, P0, T0 = (140.58188, -22.58825), (8, 35, 62, 89, 99), 14.31932, 2817.0088        # period and mid-time are only used to leave the dips out of 'flux'
NEIGHBOURS = [('TYC6588-353-1', 140.629508, -22.519027), ('TYC6041-101-1', 140.473157, -22.494523), ('TYC6588-38-1', 140.402737, -22.516562),
              ('TYC6588-244-1', 140.642747, -22.766929), ('TYC6588-311-1', 140.445679, -22.742763), ('TYC6041-132-1', 140.775055, -22.469623),
              ('TYC6588-370-1', 140.759535, -22.877631), ('TYC6587-281-1', 140.205421, -22.679729), ('TYC6041-154-1', 140.286022, -22.283173),
              ('TYC6588-136-1', 140.632901, -23.005813), ('TYC6041-217-1', 140.841392, -22.231088), ('TYC6588-696-1', 140.808833, -23.000499)]
mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))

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
    y, x0, y0, b = [halfhour(v, t) for v in measure(F)]; L, MX, MY = [], [], []
    for name, ra, dec in NEIGHBOURS:
        d2, tn, Fn, _ = images(name, ra, dec, s, 11)
        if d2 != det: continue
        ok = np.isfinite(tn) & np.isfinite(Fn).all((1, 2)) & (Fn.sum((1, 2)) > 0); a = [halfhour(v, tn[ok]) for v in measure(Fn[ok])]
        if mad(np.diff(a[0])) / 2**.5 < 6e-4: L.append(a[0]); MX.append(a[1] - np.median(a[1])); MY.append(a[2] - np.median(a[2]))
    mx, my = np.median(MX, 0), np.median(MY, 0); out = {}; z = lambda v: (v - v.mean()) / v.std()
    for version in ('blind', 'masked'):
        o = np.full(len(T), np.nan)
        for g in np.unique(G):
            j = G == g; tg = T[j]; u = (tg - tg.mean()) / (np.ptp(tg) / 2); slow = np.array([np.exp(-.5 * ((tg - c) / .7)**2) for c in np.arange(tg[0], tg[-1], 1.)]).T
            R = np.array([l[j] - np.convolve(np.pad(l[j], 24, mode='edge'), np.ones(49) / 49, 'valid') for l in L]); R = np.clip(R / np.array([mad(r) for r in R])[:, None], -5, 5); shared = np.linalg.svd(R - R.mean(1)[:, None], full_matrices=False)[2][:3]
            X, Y = z(mx[j]), z(my[j]); A = np.column_stack([np.ones(j.sum()), u, slow, X, Y, X * X, Y * Y, X * Y, z(b[j]), z(b[j])**2, *shared]); keep = np.ones(j.sum())
            if version == 'masked': keep[np.abs((tg - T0 + P0 / 2) % P0 - P0 / 2) < .12] = 0
            W = keep.copy(); damp = np.diag(np.r_[0, 0, np.full(A.shape[1] - 2, 1e-3)])
            for _ in range(4): c = np.linalg.solve((A * W[:, None]).T @ A + damp, A.T @ (W * y[j])); r = y[j] - A @ c; sd = 1.4826 * np.median(np.abs(r[W > 0])); W = keep * (r < 3.5 * sd) * (r > -6 * sd)
            o[j] = 1 + r - np.median(r)
        out[version] = o
    print('sector', s, len(T), 'half hours,', len(L), 'neighbours, scatter %.0f ppm' % (mad(np.diff(out['blind'])) / 2**.5 * 1e6), flush=True)
    return [[s, int(G[i]), '%.5f' % T[i], '%.6f' % y[i], '%.6f' % out['blind'][i], '%.6f' % out['masked'][i], '%.5f' % x0[i], '%.5f' % y0[i], '%.5f' % mx[i], '%.5f' % my[i]] for i in range(len(T))]

if __name__ == '__main__':
    with Pool(int(os.environ.get('JOBS', 5))) as p: rows = p.map(sector, SECTORS)
    w = csv.writer(open(os.path.join(HERE, 'light_curve.csv'), 'w', newline='')); w.writerow('sector part time_btjd raw_flux flux_blind flux star_x star_y field_x field_y'.split()); [w.writerows(r) for r in rows]
