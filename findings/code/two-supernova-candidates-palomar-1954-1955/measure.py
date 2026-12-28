#!/usr/bin/env python3
"""Measure the two objects on the 1950s Palomar plates and on later images.

    python3 measure.py [work_folder]     needs numpy, scipy, astropy, requests, sep

Plates: Digitized Sky Survey (STScI). Comparison stars: Pan-STARRS1 g and r (VizieR II/349),
turned into B and R with the Tonry et al. 2012 relations. Writes measurements.csv.
"""
import csv, io, os, sys, warnings
import numpy as np, requests, sep
from astropy.io import fits
from astropy.wcs import WCS
warnings.simplefilter('ignore')
OBJ = {'NGC 337A': (15.3987, -7.5806), 'NGC 3344': (160.9063, 24.8708)}
# a 60 arcmin image centred 0.45 deg east brings up the neighbouring plates of 1955-03-24
PLATES = [('NGC 337A', 'poss1_red', 0, 16), ('NGC 337A', 'poss1_blue', 0, 16), ('NGC 337A', 'poss2ukstu_blue', 0, 16), ('NGC 337A', 'poss2ukstu_red', 0, 16),
          ('NGC 3344', 'poss1_red', .45, 60), ('NGC 3344', 'poss1_blue', .45, 60), ('NGC 3344', 'poss1_red', 0, 16), ('NGC 3344', 'poss1_blue', 0, 16),
          ('NGC 3344', 'poss2ukstu_blue', 0, 16), ('NGC 3344', 'poss2ukstu_red', 0, 16)]


def cached(path, get):
    if not os.path.exists(path):
        b = get()
        with open(path, 'wb') as f: f.write(b)
    return path


def plate(name, survey, east, size):
    ra, dec = OBJ[name]
    def get():
        r = requests.get('https://archive.stsci.edu/cgi-bin/dss_search', timeout=180, params=dict(
            v=survey, r=ra + east / np.cos(np.radians(dec)), d=dec, e='J2000', h=size, w=size, f='fits', c='none'))
        r.raise_for_status(); assert r.content[:6] == b'SIMPLE', r.content[:200]; return r.content
    return fits.open(cached(f'{name.replace(" ", "")}_{survey}_{east}.fits', get))[0]


def stars(name):
    ra, dec = OBJ[name]
    u = f'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/349/ps1&-c={ra}{dec:+}&-c.rm=11&-out.max=50000&-out=RAJ2000,DEJ2000,gmag,rmag&rmag=14..20.5'
    C = []
    for l in open(cached(f'ps1_{name.replace(" ", "")}.tsv', lambda: requests.get(u, timeout=120).content)):
        try: v = [float(x) for x in l.rstrip('\n').split('\t')]
        except ValueError: continue
        if len(v) == 4: C.append(v)
    return np.array(C)


def measure(name, survey, east, size):
    h = plate(name, survey, east, size); d = np.ascontiguousarray(h.data.astype(float)); w = WCS(h.header); ra, dec = OBJ[name]
    if east:                                                     # work near the object only
        x, y = map(int, w.all_world2pix(ra, dec, 0)); s = int(480 / 1.0 / (np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600))
        x0, y0 = max(0, x - s), max(0, y - s); d = np.ascontiguousarray(d[y0:y + s, x0:x + s]); w = w[y0:y0 + d.shape[0], x0:x0 + d.shape[1]]
    sc = np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600; b = sep.Background(d, bw=64, bh=64); d = d - b.back()
    S = sep.extract(d, 2.5, err=b.globalrms, minarea=4); C = stars(name); g, r = C[:, 2], C[:, 3]; c = g - r
    ref = g + .212 + .556 * c + .034 * c * c if 'blue' in survey else r - .138 - .131 * c
    X, Y = w.all_world2pix(C[:, 0], C[:, 1], 0); D = np.hypot(S['x'][:, None] - X, S['y'][:, None] - Y) * sc; j = D.argmin(1)
    k = (D.min(1) < 3) & np.array([(np.hypot(X - X[q], Y - Y[q]) * sc < 12).sum() < 2 for q in j])
    dx, dy = np.median((S['x'] - X[j])[k]), np.median((S['y'] - Y[j])[k]); k &= np.hypot(S['x'] - X[j] - dx, S['y'] - Y[j] - dy) * sc < 1.2
    rp = max(3 / sc, 1.8); ap = lambda x, y, f=1.: sep.sum_circle(d, x, y, rp * f, bkgann=(6 / sc, 11 / sc))[0]
    tx, ty = w.all_world2pix(ra, dec, 0); tx, ty = float(tx + dx), float(ty + dy); f = ap(S['x'], S['y'])
    k &= (f > 0) & (c[j] > -.3) & (c[j] < 1.6); m = -2.5 * np.log10(np.maximum(f, 1))
    rng = np.random.default_rng(0); t, q = rng.uniform(0, 6.28, 300), rng.uniform(9, 45, 300) / sc
    N = ap(tx + q * np.cos(t), ty + q * np.sin(t)); sd = 1.4826 * np.median(abs(N - np.median(N))); ft = float(ap([tx], [ty])[0])
    out = dict(galaxy=name, plate=survey, date=str(h.header.get('DATE-OBS'))[:10], signal_to_noise=round(ft / sd, 1))
    lim = -2.5 * np.log10(3 * sd); mt = -2.5 * np.log10(max(ft, 3 * sd)); kk = k & (abs(m - mt) < 1.5); A = np.c_[m, np.ones(len(m))]
    for _ in range(5):
        z = np.linalg.lstsq(A[kk], ref[j][kk], rcond=None)[0]; rs = ref[j] - A @ z; kk = k & (abs(m - mt) < 1.5) & (abs(rs) < 2.5 * max(.1, rs[kk].std()))
    out.update(mag=round(mt * z[0] + z[1], 2), is_limit=bool(ft < 3 * sd), star_scatter=round(rs[kk].std(), 2), stars=int(kk.sum()))
    if ft > 5 * sd:
        xw, yw, _ = sep.winpos(d, [tx], [ty], 1.2 / sc); cc = lambda x, y: ap(x, y, .55) / ap(x, y); cs = cc(S['x'][kk], S['y'][kk])
        out.update(offset_arcsec=round(float(np.hypot(xw[0] - tx, yw[0] - ty)) * sc, 2), concentration=round(float(cc(xw, yw)[0]), 2), star_concentration=round(float(np.median(cs)), 2), star_concentration_scatter=round(float(cs.std()), 2))
    return out


if __name__ == '__main__':
    if len(sys.argv) > 1: os.makedirs(sys.argv[1], exist_ok=True); os.chdir(sys.argv[1])
    F = ['galaxy', 'plate', 'date', 'mag', 'is_limit', 'star_scatter', 'stars', 'signal_to_noise', 'offset_arcsec', 'concentration', 'star_concentration', 'star_concentration_scatter']
    R = [measure(*p) for p in PLATES]
    with open('measurements.csv', 'w', newline='') as f: w = csv.DictWriter(f, F); w.writeheader(); w.writerows(R)
    print(open('measurements.csv').read())
