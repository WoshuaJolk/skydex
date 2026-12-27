"""How stand_ins.csv was made (needs the SDSS files of the magnetic stars and of other white dwarfs on the same plates).
A stand-in is steady by construction: a neighbour's exposures, divided by that neighbour's own average, multiplied by the magnetic star's average spectrum and topped up with noise to the magnetic
star's level. It carries the magnetic star's lines, and the neighbour's faults of calibration, sky and noise. It is measured exactly like the star (measure.py).
usage: python stand_ins.py MAGNETIC_STAR.fits NEIGHBOUR.fits [NEIGHBOUR.fits ...]     neighbours: same plate and night, signal-to-noise at least 0.7 of the star's"""
import sys
import numpy as np
from measure import CAMERA, STEP, load, both

def binned(spectra, cam):
    lo, hi, _, _ = CAMERA[cam]; k = np.arange(int(np.log10(lo) / STEP), int(np.log10(hi) / STEP) + 1); n = len(k); Y, V = [], []
    for l, f, iv in spectra:
        j = np.floor(l / STEP).astype(int) - k[0]; ok = (j >= 0) & (j < n) & (iv > 0) & np.isfinite(f); s = np.bincount(j[ok], iv[ok], n); V.append(s); Y.append(np.where(s > 0, np.bincount(j[ok], (f * iv)[ok], n) / np.maximum(s, 1e-30), 0))
    return (k + .5) * STEP, np.array(Y), np.array(V)

def average(Y, V, l):
    P = np.polynomial.legendre.legvander(2 * (l - l[0]) / (l[-1] - l[0]) - 1, 5); S = np.ones_like(Y)
    for _ in range(3):
        W = (V * S * S).sum(0); F = np.where(W > 0, (V * S * Y).sum(0) / np.maximum(W, 1e-30), 0)
        for i in range(len(Y)): q = np.sqrt(V[i]); S[i] = P @ np.linalg.lstsq(P * F[:, None] * q[:, None], Y[i] * q, rcond=None)[0]
    return F, np.where(S > 0, S, 1)

def stand_in(star, mate, rng):
    keys = [k for k in star if k in mate]; keys = keys if len(keys) == len(star) else list(mate)
    if len(keys) != len(star): return None
    out = {k: {'t': mate[k]['t']} for k in keys}
    for cam in 'br':
        l, YA, VA = binned([star[k][cam] for k in star], cam); FA, SA = average(YA, VA, l); _, YB, VB = binned([mate[k][cam] for k in keys], cam); FB, SB = average(YB, VB, l)
        for i, k in enumerate(keys):
            ok = (FB > 0) & (VB[i] > 0) & (VA[i] > 0) & (FA != 0); g = np.where(ok, FA / np.where(ok, FB, 1), 0) / SB[i] * SA[i]; v = np.where(ok, VB[i] / np.maximum(g * g, 1e-30), 0)
            more = np.where(ok, np.maximum(1 / np.maximum(VA[i], 1e-30) - 1 / np.maximum(v, 1e-30), 0), 0); y = YB[i] * g + rng.standard_normal(len(g)) * np.sqrt(more)
            out[k][cam] = (l, y, np.where(ok, 1 / np.maximum(1 / np.maximum(v, 1e-30) + more, 1e-30), 0))
    return out

if __name__ == '__main__':
    star = load(sys.argv[1]); rng = np.random.default_rng(1); print('star    ', np.round(both(star)[0], 3))
    for name in sys.argv[2:]:
        s = stand_in(star, load(name), rng); print('stand-in', 'number of exposures differs' if s is None else np.round(both(s)[0], 3))
