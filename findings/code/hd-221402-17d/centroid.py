#!/usr/bin/env python3
"""HD 221402: does the missing light come from the star or from the star next to it?
NASA's two-minute files give the middle of the light inside the star's mask (MOM_CENTR) and the movement of the whole image, measured from many other stars (POS_CORR). If a star beside the target lost the light,
the middle of the light would move away from it during the dips, by the depth times the distance. At every dip the middle of the light is described by a smooth curve (polynomial of order 2, which reaches
1.5 times the length of the dip to both sides) plus two factors times the image movement, fitted outside the dip only; what is left during the dip is the movement. The same at all moments without dips gives the errors.
Reach and order are those of halves.py. Pixels are turned into arcseconds with the headers of the raw images (CUBES in make_light_curve.py).
usage: python3 centroid.py [--data FOLDER]     (after make_light_curve.py and analyze.py; writes centroid.json; needs numpy and astropy)"""
import json, os
import numpy as np
from make_light_curve import BAD, CUBES, HERE, TWO_MINUTE, official_file

R = json.load(open(os.path.join(HERE, 'results.json'))); P, MID, LENGTH = R['period_d'][0], R['mid_time_bjd_tdb'][0] - 2457000, 4.5 / 24; REACH, ORDER = 1.5, 2; STEP = 1 / 144.
NEIGHBOUR = 'Gaia DR3 6534858161806944000', (-1.1, 4.8)          # name; arcsec east and north of the star

def sector(s):
    """Means over 10 minutes: time, light, middle of the light (two columns) and image movement (two columns)."""
    d = official_file(s)[1].data; A = np.stack([np.asarray(d[k], float) for k in ('TIME', 'PDCSAP_FLUX', 'MOM_CENTR1', 'MOM_CENTR2', 'POS_CORR1', 'POS_CORR2')]); k = ((np.asarray(d['QUALITY'], int) & BAD) == 0) & np.isfinite(A.sum(0))
    u, v = np.unique(np.floor(A[0][k] / STEP).astype(int), return_inverse=True); A = np.stack([np.bincount(v, a[k]) / np.bincount(v) for a in A]); A[1] = 1e6 * (A[1] / np.median(A[1]) - 1); return A

def step(A, c):
    """Change of the light (ppm) and of the middle of the light (pixels) during LENGTH around c."""
    k = np.abs(A[0] - c) < REACH * LENGTH; x = A[0][k] - c; inside, out = np.abs(x) < .47 * LENGTH, np.abs(x) > .62 * LENGTH
    if inside.sum() * STEP < .56 * LENGTH or min((x[out] < 0).sum(), (x[out] > 0).sum()) * STEP < .7 * (REACH - .62) * LENGTH: return None
    X = np.vander(x / (REACH * LENGTH), ORDER + 1); Z = np.column_stack([X, *(A[j][k] - A[j][k].mean() for j in (4, 5))]); r = []
    for j, D in ((1, X), (2, Z), (3, Z)):
        y = A[j][k]; use = out.copy()
        for _ in range(3): q = y - D @ np.linalg.lstsq(D[use], y[use], rcond=None)[0]; use = out & (np.abs(q) < 4 * 1.4826 * np.median(np.abs(q[use])))
        r.append(q[inside].mean())
    return np.array(r)

if __name__ == '__main__':
    rows, moves = [], []
    for s in TWO_MINUTE:
        A = sector(s); J = np.linalg.inv(np.array(CUBES[s][7], float)); t = A[0]; n = np.arange(np.ceil((t[0] - MID) / P), (t[-1] - MID) // P + 1)          # J: arcsec (east, north) per pixel
        far = [q for q in (step(A, c) for c in np.arange(t[0] + .1, t[-1] - .1, LENGTH / 2) if abs((c - MID + P / 2) % P - P / 2) > (.5 + REACH) * LENGTH) if q is not None]
        if len(far) < 20 or not len(n): continue
        far = np.array(far); mid = np.median(far, 0); robust = lambda a: 1.4826 * np.median(np.abs(a), 0); D = (far[:, 1:] - mid[1:]) @ J.T; V = np.cov(np.clip(D, -4 * robust(D), 4 * robust(D)).T); e_light = float(robust(far[:, 0] - mid[0]))
        for k in n:
            q = step(A, MID + k * P)
            if q is None: continue
            m = J @ (q[1:] - mid[1:]); moves.append((m, V)); rows.append(dict(sector=s, mid_btjd=round(float(MID + k * P), 3), depth_ppm=round(float(mid[0] - q[0])), error_ppm=round(e_light), moved_east_mas=round(1e3 * float(m[0]), 2), moved_north_mas=round(1e3 * float(m[1]), 2), errors_mas=[round(1e3 * float(V[j, j])**.5, 2) for j in (0, 1)], other_moments=len(far)))
    w = np.array([r['error_ppm'] for r in rows], float)**-2; depth = float((w * [r['depth_ppm'] for r in rows]).sum() / w.sum()) * 1e-6; I = sum(np.linalg.inv(V) for m, V in moves); S = np.linalg.inv(I); M = S @ sum(np.linalg.inv(V) @ m for m, V in moves); place, E = -M / depth, S / depth**2
    chi = lambda z: round(float((np.array(z) - place) @ np.linalg.inv(E) @ (np.array(z) - place)), 1)
    out = dict(dips=rows, mean_depth_ppm=round(1e6 * depth), moved_mas=[round(1e3 * float(v), 2) for v in M], errors_mas=[round(1e3 * float(S[j, j])**.5, 2) for j in (0, 1)], chi2_of_single_movements=[round(float(sum((m - M) @ np.linalg.inv(V) @ (m - M) for m, V in moves)), 1), 2 * len(rows) - 2],
               missing_light_east_north_arcsec=[round(float(v), 1) for v in place], errors_arcsec=[round(float(E[j, j])**.5, 1) for j in (0, 1)], chi2_star=[chi((0, 0)), 2], neighbour=NEIGHBOUR[0], chi2_neighbour=[chi(NEIGHBOUR[1]), 2])
    json.dump(out, open(os.path.join(HERE, 'centroid.json'), 'w'), indent=1); [print(r) for r in rows]; print({k: v for k, v in out.items() if k != 'dips'})
