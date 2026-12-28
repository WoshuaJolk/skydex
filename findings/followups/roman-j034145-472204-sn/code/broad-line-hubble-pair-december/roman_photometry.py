"""Step 2. Aperture photometry of the object and its neighbours in every cut-out of step 1, at the fixed places of roman_sources.csv.
Usage: roman_photometry.py CUTOUT_DIR OUT.csv [radius in pixels of 0.11 arcsec, default 2.5]. Output in nJy, sky subtracted, not corrected for light outside the aperture."""
import csv, glob, os, sys
import numpy as np

RA0, DE0 = 55.530321, -47.202655                                                # star A by its Hubble F814W coordinates
CD = np.cos(np.radians(DE0))


def basis(a, b):
    return np.stack([np.ones_like(a), a, b, a*a, a*b, b*b], 1)


def load(path):
    """image in nJy, bad pixels, and a function from arcsec east and north of (RA0, DE0) to pixels"""
    q = np.load(path)
    d = q['data'].astype(float)*float(q['njy'])
    bad = ((q['dq'].astype(np.int64) & 7) > 0) | ~np.isfinite(d)
    e, n = (q['ra'].ravel() - RA0)*3600*CD, (q['dec'].ravel() - DE0)*3600
    cx = np.linalg.lstsq(basis(e, n), q['gx'].ravel() - float(q['c0']), rcond=None)[0]
    cy = np.linalg.lstsq(basis(e, n), q['gy'].ravel() - float(q['r0']), rcond=None)[0]
    return d, bad, lambda e, n: (basis(e, n)@cx, basis(e, n)@cy), str(q['start'])[:19], float(q['pa'])


def aperture(d, bad, x, y, r, r1=7., r2=12., k=13):
    i, j = int(np.floor(y + .5)), int(np.floor(x + .5))
    if i < k or j < k or i >= d.shape[0] - k or j >= d.shape[1] - k:
        return np.nan
    s, b = d[i-k:i+k+1, j-k:j+k+1], bad[i-k:i+k+1, j-k:j+k+1]
    yy, xx = np.mgrid[i-k:i+k+1, j-k:j+k+1]
    rad = np.hypot(xx - x, yy - y)
    if b[rad < 1.3].any() or (b & (rad < r + .7)).sum() > 2:
        return np.nan
    v = np.sort(s[(rad > r1) & (rad < r2) & ~b])                                # sky ring, clipped more tightly on the bright side
    for _ in range(4):
        m, sd = np.median(v), 1.48*np.median(abs(v - np.median(v)))
        v = v[(v > m - 3*sd) & (v < m + 2*sd)]
    sub = (np.arange(5) - 2)/5
    w = np.mean([np.hypot(xx + p - x, yy + q - y) <= r for p in sub for q in sub], axis=0)
    return float((np.where(b, 0, s - np.median(v))*w).sum())


if __name__ == '__main__':
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roman_sources.csv')) as f:
        src = list(csv.DictReader(f))
    e, n = (np.array([float(r[k]) for r in src]) for k in ('east_arcsec', 'north_arcsec'))
    radius = float(sys.argv[3]) if len(sys.argv) > 3 else 2.5
    with open(sys.argv[2], 'w', newline='') as f:
        out = csv.writer(f)
        out.writerow(['exposure', 'filter', 'epoch', 'start_utc', 'roll_deg'] + [r['source'] for r in src])
        for path in sorted(glob.glob(os.path.join(sys.argv[1], '*.npz'))):
            name = os.path.basename(path)[:-4]
            d, bad, to_px, start, roll = load(path)
            v = [aperture(d, bad, a, b, radius) for a, b in zip(*to_px(e, n))]
            out.writerow([name, name[-4:], {'03': 0, '05': 1, '06': 2}[name[6:8]], start, round(roll, 2)] + ['' if np.isnan(q) else round(q, 1) for q in v])
