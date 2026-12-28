"""Events within 5 deg of a position -> camera transits, with each event placed along and across the scan.
usage: maxi_transits.py EVENTDIR OUT.npz RA DEC TILE [TILE ...]
IGR J16194-2810: 244.8889 -28.1278 581 550. Empty places: 241.33 -30.51 581; 248.02 -24.11 550; 239.06 -27.31 581 549; 235.73 -24.11 549"""
import sys, os, glob, numpy as np
src, out = sys.argv[1:3]; ra0, de0 = float(sys.argv[3]), float(sys.argv[4]); tiles = sys.argv[5:]
def plane(ra, de):
    a, d, D = np.radians(ra - ra0), np.radians(de), np.radians(de0); c = np.sin(D) * np.sin(d) + np.cos(D) * np.cos(d) * np.cos(a)
    return np.degrees(np.cos(d) * np.sin(a) / c), np.degrees((np.cos(D) * np.sin(d) - np.sin(D) * np.cos(d) * np.cos(a)) / c)
TR, EV = [], []
for m0 in range(55000, 61400, 50):
    fs = [f'{src}/t{t}_{m0}.npz' for t in tiles]
    if not all(os.path.exists(f) for f in fs): continue
    z = [np.load(f) for f in fs]; g = {c: np.concatenate([q[c] for q in z]) for c in ('TIME', 'CAMERAID', 'RA', 'DEC', 'PI', 'QUAL_EVT', 'COLPHI')}
    if len(g['TIME']) == 0: continue
    x, y = plane(g['RA'].astype(float), g['DEC'].astype(float)); k = np.hypot(x, y) < 5; o = np.lexsort((g['TIME'][k], g['CAMERAID'][k])); x, y = x[k][o], y[k][o]; g = {c: v[k][o] for c, v in g.items()}
    t, cam = g['TIME'], g['CAMERAID'].astype(int)
    for q in np.split(np.arange(len(t)), np.where((np.diff(t) > 600) | (np.diff(cam) != 0))[0] + 1):
        if len(q) < 12: continue
        T0, X, Y = t[q].mean(), x[q], y[q]; s = np.linalg.lstsq(np.column_stack([np.ones(len(q)), X, Y]), t[q] - T0, rcond=None)[0]; h = np.hypot(s[1], s[2])   # seconds per degree
        if h < 8 or h > 40: continue
        ux, uy = s[1] / h, s[2] / h; al, ac = X * ux + Y * uy, -X * uy + Y * ux; w = np.argsort(np.hypot(X, Y))[:5]; p = np.sort(al); gap = np.diff(np.r_[-3.2, p[(p > -3.2) & (p < 3.2)], 3.2]).max()
        j = (np.abs(al) < 2.5) & (np.abs(ac) < 3)
        EV.append(np.column_stack([np.full(j.sum(), len(TR)), al[j], ac[j], g['PI'][q][j], g['QUAL_EVT'][q][j]]).astype(np.float32))
        TR.append((T0 + s[0], cam[q[0]], h, np.median(g['COLPHI'][q][w]), len(q), 0, p[0], p[-1], gap))
np.savez(out, tr=np.array(TR), ev=np.concatenate(EV)); print(out, len(TR), 'transits')
