"""MAXI/GSC: source strength per 2 days from a fit of the image within 5.5 deg: cubic background plus a point source (sigma 0.70 deg) at the position of
IGR J16194-2810, 4-10 keV, 0.5 deg cells, Poisson weights from the model. All of this was fixed before the eclipse window was looked at.
usage: maxi_image_fit.py EVENTDIR OUT.npz        (positions after the first are empty places)"""
import sys, glob, numpy as np, healpy as hp
src, out = sys.argv[1:3]; ra0, de0 = 244.88893, -28.12778; cd = np.cos(np.radians(de0)); TILES = [581, 550]; CELL, RMAX, SIG, DEG, CHUNK = 0.5, 5.5, 0.70, 3, 2.
bx = np.arange(-6, 6.01, CELL); nb = len(bx) - 1; g = np.arange(-6, 6, 0.05) + 0.025; GX, GY = np.meshgrid(g, g, indexing='ij'); on = np.isin(hp.ang2pix(8, ra0 + GX / cd, de0 + GY, lonlat=True), TILES)
near = lambda p: np.hypot(GX - p[0], GY - p[1]) < 1
pos = [(0., 0.)] + [p for p in ((-3, 0), (-2.1, -2.1), (0, -3), (2.2, 2.2), (0, 3), (-2.2, 2.2), (3, 0), (2.2, -2.2)) if (on & near(p)).sum() / near(p).sum() > 0.9]
inn = on & (np.hypot(GX, GY) < RMAX); H = lambda w: np.histogram2d(GX[inn], GY[inn], [bx, bx], weights=w[inn])[0].ravel() * 0.05 ** 2
A = H(np.ones_like(GX)); B = [H(GX ** i * GY ** j) for i in range(DEG + 1) for j in range(DEG + 1 - i)]; nbk = len(B)
B += [H(np.exp(-((GX - p[0]) ** 2 + (GY - p[1]) ** 2) / 2 / SIG ** 2) / (2 * np.pi * SIG ** 2)) for p in pos]; ok = A > 0.02; M, A = np.stack(B, 1)[ok], A[ok]
o = [[], [], []]
for f in sorted(glob.glob(f'{src}/t581_*.npz') + glob.glob(f'{src}/t550_*.npz')):
    z = np.load(f)
    if len(z['TIME']) == 0: continue
    x, y = ((z['RA'].astype(float) - ra0 + 180) % 360 - 180) * cd, z['DEC'].astype(float) - de0; k = (z['PI'] >= 80) & (z['PI'] < 200) & (z['QUAL_EVT'] == 2) & (np.hypot(x, y) < RMAX)
    for q, v in zip(o, (z['TIME'][k] / 86400 + 51544., x[k], y[k])): q.append(v)
t, x, y = (np.concatenate(q) for q in o); c = np.floor(t / CHUNK).astype(int); c0 = c.min(); n = c.max() - c0 + 1; cell = np.floor((x + 6) / CELL).astype(int) * nb + np.floor((y + 6) / CELL).astype(int)
N = np.bincount((c - c0) * nb * nb + cell, minlength=n * nb * nb).reshape(n, -1)[:, ok].astype(float); tm = np.bincount(c - c0, t, minlength=n) / np.maximum(1, np.bincount(c - c0, minlength=n)); R = []
for h, tt in zip(N, tm):
    s = h.sum()
    if s < 400: continue
    m = s * A / A.sum()
    for _ in range(3): W = 1 / np.maximum(m, 0.2); F = M.T @ (M * W[:, None]); p = np.linalg.solve(F, M.T @ (W * h)); m = np.maximum(M @ p, 0.05 * s * A / A.sum())
    R.append(np.r_[tt, s, ((h - M @ p) ** 2 / m).sum() / (len(h) - len(p)), p[nbk:], np.sqrt(np.diag(np.linalg.inv(F)))[nbk:]])
np.savez(out, r=np.array(R), pos=np.array(pos)); print(len(R), 'chunks', pos)
