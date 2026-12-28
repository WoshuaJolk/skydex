"""How strong are a star's own lines in every single exposure of one SDSS spectrum file? Needs numpy and astropy.
usage: python measure.py spec-PLATE-MJD-FIBER.fits [more files]     (full files from data.sdss.org, DR17, with one table for each camera and exposure)
Each camera on its own: the exposures are averaged after tying them together with a smooth curve; the average minus a smooth curve through it is the star's line pattern.
Every exposure is then fitted with smooth curve x average + change x pattern. "change" = +0.10 means the pattern is 10% stronger than average in that exposure.
exposures.csv holds the output for the 212 magnetic stars (column names: exposure, middle time, change, error)."""
import sys, warnings
import numpy as np
from astropy.io import fits
warnings.filterwarnings('ignore')
STEP = 3e-4                                            # bins in log10 wavelength
CAMERA = {'b': (3850, 5880, 4, [(5565, 5590)]), 'r': (5950, 6860, 2, [(6290, 6310), (6355, 6372)])}   # range, order of the smooth curve, places with strong airglow

def lsq(A, y, v):
    N = (A * v[:, None]).T @ A; N[np.diag_indices(len(N))] *= 1 + 1e-10; return np.linalg.solve(N, (A * v[:, None]).T @ y), N

def load(name):
    E = {}
    for h in fits.open(name, memmap=False)[4:]:
        c = h.name.strip().upper()
        if c[:2] not in ('B1', 'B2', 'R1', 'R2'): continue
        o = E.setdefault(int(c.split('-')[1]), {'t': (h.header.get('TAI-BEG', 0) or 0) / 86400 + h.header.get('EXPTIME', 900) / 172800})
        o[c[0].lower()] = tuple(h.data[k].astype(float) for k in ('loglam', 'flux', 'ivar'))
    return {k: v for k, v in sorted(E.items()) if 'b' in v and 'r' in v}

def camera(spectra, cam):
    """change, error and reduced chi-square of every exposure"""
    lo, hi, deg, cut = CAMERA[cam]; k = np.arange(int(np.log10(lo) / STEP), int(np.log10(hi) / STEP) + 1); k0, n = k[0], len(k); w = 10 ** ((k + .5) * STEP)
    good = ~np.any([(w > a - 3) & (w < b + 3) for a, b in cut], 0); P = np.polynomial.legendre.legvander(2 * (np.log(w) - np.log(lo)) / (np.log(hi) - np.log(lo)) - 1, deg); Y, V = [], []
    for l, f, iv in spectra:
        j = np.floor(l / STEP).astype(int) - k0; ok = (j >= 0) & (j < n) & (iv > 0) & np.isfinite(f); s = np.bincount(j[ok], iv[ok], n)
        Y.append(np.where(s > 0, np.bincount(j[ok], (f * iv)[ok], n) / np.maximum(s, 1e-30), 0)); V.append(s * good)
    Y, V = np.array(Y), np.array(V); use = (V > 0).sum(1) > .7 * good.sum(); full = np.full((len(use), 3), np.nan)
    if use.sum() < 2: return full
    Y, V = Y[use], V[use]; S = np.ones_like(Y)
    mean = lambda: ((V * S * S).sum(0), (V * S * Y).sum(0))
    for _ in range(3):
        W, F = mean(); F = np.where(W > 0, F / np.where(W > 0, W, 1), 0)
        for i in range(len(Y)): S[i] = P @ lsq(P * F[:, None], Y[i], V[i])[0]
    for step in range(2):
        W, F = mean(); q = W > 0; F = np.where(q, F / np.where(q, W, 1), 0); D = (F - P @ lsq(P, F, W)[0]) * q; res = []
        for i in range(len(Y)):
            A = np.column_stack([P * F[:, None], D * S[i]]); c, N = lsq(A, Y[i], V[i]); r = (Y[i] - A @ c) * np.sqrt(V[i]); res.append((c[-1], np.sqrt(np.linalg.inv(N)[-1, -1]), (r ** 2).sum() / max((V[i] > 0).sum() - deg - 2, 1)))
            if step == 0:                               # single wild bins (cosmic rays) are dropped, broader changes are kept
                b = np.abs(r) > 5; near = np.zeros_like(b); near[1:] |= np.abs(r[:-1]) > 3; near[:-1] |= np.abs(r[1:]) > 3; V[i][b & ~near] = 0
    full[use] = res; return full

def both(E):
    """blue and red camera together; errors scaled to the scatter of the bins"""
    n = len(E); a, b = np.zeros(n), np.zeros(n)
    for cam in 'br':
        z = camera([E[k][cam] for k in E], cam); ok = np.isfinite(z[:, 1]) & (z[:, 1] > 0)
        if not ok.any(): continue
        m = ok.sum(); s = z[:, 1] * np.sqrt(max(np.nanmedian(z[ok, 2]) * m / max(m - 1, 1), .5)); a[ok] += z[ok, 0] / s[ok] ** 2; b[ok] += 1 / s[ok] ** 2
    return a / np.maximum(b, 1e-30), np.maximum(b, 1e-30) ** -.5

if __name__ == '__main__':
    for name in sys.argv[1:]:
        E = load(name); d, e = both(E); print(name)
        for k, x, y in zip(E, d, e): print('  exposure %d  MJD(TAI) %.5f  change %+.4f +- %.4f' % (k, E[k]['t'], x, y))
