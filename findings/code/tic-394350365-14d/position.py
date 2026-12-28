#!/usr/bin/env python3
"""TIC 394350365: where on the detector is light missing during the dips? From the raw pixels of all sectors (same files as make_light_curve.py).
(1) difference image of every dip, fitted with the star image of the same pixels moved by (east, north); (2) shift of the photocentre inside the dips.
usage: python3 position.py [--data FOLDER]   (about 5 minutes; writes position.json; needs numpy, scipy and astropy)"""
import json, os, warnings
import numpy as np
from astropy.wcs import WCS
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import map_coordinates, spline_filter
from make_light_curve import BAD, HERE, load

warnings.filterwarnings('ignore'); P, T0, LENGTH, SHARE_B = 14.3188, 2493.972, 1.7 / 24, .131; G = np.arange(-45, 45.1, 1.5)
# Gaia DR4 positions (2016.0) and motions (mas/yr) of the two stars, and of the two nearest other stars
A, B, C1, C2 = (151.7796872, -82.8368854, -315.97, 176.20), (151.7857725, -82.8363193, -308.72, 166.48), (151.7304663, -82.8400646, -8.26, 5.15), (151.8651089, -82.8371724, -4.69, 2.58)

def place(star, year, w): d = star[1] + star[3] / 3.6e6 * (year - 2016); return np.array(w.all_world2pix(star[0] + star[2] / 3.6e6 * (year - 2016) / np.cos(np.radians(d)), d, 0), float)

def main():
    Z, num, W, per, where = np.zeros((len(G), len(G))), np.zeros(2), np.zeros((2, 2)), [], []
    for s in (11, 12, 13, 38, 39, 65, 66, 93):
        h = load(s, 1); d = h[1].data; w = WCS(h[2].header); t, F = np.asarray(d['TIME'], float), np.asarray(d['FLUX'], float); ok = ((np.asarray(d['QUALITY'], int) & BAD) == 0) & np.isfinite(t); t, F = t[ok], F[ok]; pc = np.stack([np.asarray(d['POS_CORR1'], float)[ok], np.asarray(d['POS_CORR2'], float)[ok]], 1); pc = np.nan_to_num(pc)
        g = np.isfinite(F).all(0); year = 2015 + (np.median(t) + 2457000 - 2457023.5) / 365.25; a, b, c1, c2 = (place(x, year, w) for x in (A, B, C1, C2)); one = 10 / 3600; e0 = np.array(w.all_world2pix(A[0], A[1], 0)); J = np.array([(np.array(w.all_world2pix(A[0] + one / np.cos(np.radians(A[1])), A[1], 0)) - e0) / 10, (np.array(w.all_world2pix(A[0], A[1] + one, 0)) - e0) / 10]).T; K = np.linalg.inv(J)
        yy, xx = np.mgrid[:F.shape[1], :F.shape[2]]; r = np.hypot(xx - a[0], yy - a[1]); star, sky = r < 2.6, g & (r >= 2.6); F = F - np.median(F[:, sky], 1)[:, None, None]; f = F[:, star].sum(1); x, y = (F * xx)[:, star].sum(1) / f, (F * yy)[:, star].sum(1) / f; M = np.median(F, 0); soft = spline_filter(np.where(g, M, 0.), order=3); near = g & (r < 3.6)
        for n in range(-70, 110):
            e = T0 + n * P; i = np.abs(t - e) < .42 * LENGTH; o = (np.abs(t - e) > .65 * LENGTH) & (np.abs(t - e) < 3.2 * LENGTH)
            if i.sum() < 15 or (o & (t < e)).sum() < 15 or (o & (t > e)).sum() < 15: continue
            k = i | o; X = np.column_stack([np.ones(k.sum()), t[k] - e, pc[k] - pc[k].mean(0), i[k]])
            def step(v):
                v = v[k]; q = np.ones(len(v), bool)
                for _ in range(3): c = np.linalg.lstsq(X[q], v[q], rcond=None)[0]; z = v - X @ c; sd = z[q].std(); q = np.abs(z) < 4 * sd
                return c[-1], np.sqrt(np.linalg.pinv(X[q].T @ X[q])[-1, -1]) * sd
            D = np.array([step(F[:, v, u]) for v, u in zip(*np.where(near))]); z = np.empty_like(Z)
            for p, north in enumerate(G):
                for q, east in enumerate(G): m = J @ np.array([east, north]); T = map_coordinates(soft, [yy[near] - m[1], xx[near] - m[0]], order=3, prefilter=False, mode='nearest'); Q = np.column_stack([T, np.ones(len(T))]) / D[:, 1:]; v = -D[:, 0] / D[:, 1]; z[p, q] = ((v - Q @ np.linalg.lstsq(Q, v, rcond=None)[0])**2).sum()
            Z += z; cx, cy, ff = step(x), step(y), step(f / np.median(f)); shift = -(K @ [cx[0], cy[0]]); cov = np.linalg.inv(K @ np.diag([cx[1]**2, cy[1]**2]) @ K.T); num += cov @ shift; W += cov; per.append([s, n, round(-1e6 * ff[0]), round(1e6 * ff[1])]); where.append([K @ (v - a) for v in (b, c1, c2)]); print('sector', s, 'cycle', n, 'depth %d +- %d ppm' % tuple(per[-1][2:]), flush=True)
    b, c1, c2 = np.mean(where, 0); pa, pb = -SHARE_B * b, (1 - SHARE_B) * b; S = RectBivariateSpline(G, G, Z); at = lambda p: float(S(p[1], p[0])[0, 0]); i, j = np.unravel_index(Z.argmin(), Z.shape); w = np.exp(-(Z - Z.min()) / 2); w /= w.sum(); GE, GN = np.meshgrid(G, G); me, mn = float((w * GE).sum()), float((w * GN).sum()); d = np.array(per); dep = np.average(d[:, 2], weights=1. / d[:, 3]**2) / 1e6; m = np.linalg.solve(W, num) / dep; e = np.sqrt(np.diag(np.linalg.inv(W))) / dep; chi = lambda p: float((m - p) @ (W * dep**2) @ (m - p)); one = lambda v: round(float(v), 1)
    R = dict(dips=len(per), mean_depth_of_the_pair_ppm=round(1e6 * dep), star_B_from_A_arcsec=[one(v) for v in b], difference_image=dict(east_north_arcsec=[one(me), one(mn)], error=[one(((w * (GE - me)**2).sum())**.5), one(((w * (GN - mn)**2).sum())**.5)], misfit=dict(best=one(Z.min()), star_A=one(at(pa)), star_B=one(at(pb)), next_star_28_arcsec=one(at(pa + c1)), next_star_33_arcsec=one(at(pa + c2)))),
             photocentre=dict(east_north_arcsec=[one(v) for v in m], error=[one(v) for v in e], misfit=dict(star_A=one(chi(pa)), star_B=one(chi(pb)))), note='places are given from the common centre of light of the pair; star A lies at %.1f, %.1f and star B at %.1f, %.1f' % (*pa, *pb)); json.dump(R, open(os.path.join(HERE, 'position.json'), 'w'), indent=1); print(json.dumps(R, indent=1))

if __name__ == '__main__': main()
