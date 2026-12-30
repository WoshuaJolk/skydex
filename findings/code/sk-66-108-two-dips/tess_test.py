"""Sk -66 108: the test of its second dip in TESS pixels, against quiet moments of the same sector.
Usage: python3 tess_test.py CUTOUT.fits SECTOR OUTPUT_FOLDER      (Python 3, numpy and astropy)
CUTOUT.fits: 15 x 15 pixels from TESScut (MAST) at RA 82.3239737, Dec -66.8690334. The output folder has to exist."""
import sys, json, os, numpy as np, warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
f, sec, out = sys.argv[1:4]; P, T0 = 136.700, 2350.121; T2 = T0 + .34 * P
h = fits.open(f); d = h[1].data; w = WCS(h[2].header); t = np.array(d['TIME'], float)
ok = (d['QUALITY'] == 0) & np.isfinite(t); t = t[ok]; F = np.array(d['FLUX'][ok], 'f4'); g = np.isfinite(F).all((1, 2)); t, F = t[g], F[g]
raw = len(t); dt = np.median(np.diff(t)); n = max(1, int(round(0.0208 / dt)))   # 30-min bins, so every sector has the same step
if n > 1: k = len(t) // n * n; t = t[:k].reshape(-1, n).mean(1); F = np.median(F[:k].reshape(-1, n, *F.shape[1:]), 1)
F = F - np.percentile(F.reshape(len(F), -1), 10, axis=1)[:, None, None]
yy, xx = np.mgrid[0:F.shape[1], 0:F.shape[2]]; px = lambda r, e: [int(round(float(v))) for v in w.all_world2pix([[r, e]], 0)[0]]
sx, sy = px(82.3239740, -66.8690333); bx, by = px(82.2862271, -66.8795219); cx, cy = px(82.3349719, -66.8871400)
B = (abs(xx - bx) <= 2) & (abs(yy - by) <= 2); B[sy - 1:sy + 2, sx - 1:sx + 2] = False   # bright star's box, our star's pixels left out
def one(m, img=False):
    q = t - m; I = abs(q) < .75; L = (q < -2.2) & (q > -4.5); R = (q > 2.2) & (q < 4.5); O = L | R
    if I.sum() < 8 or O.sum() < 20: return None
    A = np.median(F[O], 0); D = A - np.median(F[I], 0)
    r = dict(mid=round(float(m), 3), n_in=int(I.sum()), left=int(L.sum()), right=int(R.sum()), star=100 * float(D[sy, sx] / A[sy, sx]), bright=100 * float(D[B].sum() / A[B].sum()), comp=100 * float(D[cy, cx] / A[cy, cx]))
    if img: r['D'] = D.tolist(); r['A'] = A.tolist()
    return r
def best(m, img=False):
    r = [x for x in (one(m + s) for s in np.arange(-1, 1.01, .25)) if x]
    if not r: return None
    b = max(r, key=lambda x: x['star']); return one(b['mid'], img)
c = (t.min() + t.max()) / 2; mids = [T2 + k * P for k in range(-9, 14) if t.min() - 1 < T2 + k * P < t.max() + 1]
near = [T0 + k * P for k in range(-9, 14)] + [T2 + k * P for k in range(-9, 14)]
res = dict(sector=int(sec), t=[float(t.min()), float(t.max())], raw_frames=raw, bins=len(t), pred=mids, star_px=[sx, sy], bright_px=[bx, by])
dip = best(mids[0], True) if mids else None; res['dip'] = dip
Q = []
for m in np.arange(t.min() + 1, t.max() - 1, 1.5):
    if min(abs(m - x) for x in near) >= 7.4:
        b = best(m)
        if b: Q.append(b)
res['quiet'] = Q
s = np.array([q['star'] for q in Q]); b = np.array([q['bright'] for q in Q])
if dip is None: v = 'NOT USABLE: too few frames at the dip'
elif len(Q) < 3 or s.std() >= 2: v = f'NOT USABLE: {len(Q)} quiet moments, scatter {s.std() if len(s) else -1:.2f} %'
elif dip['star'] >= 2 and dip['star'] > s.max(): v = 'FOR' if not (dip['bright'] > .3 and dip['bright'] > b.max()) else 'UNDECIDED (bright neighbour)'
elif dip['star'] < 1.5 and s.std() < .75: v = 'AGAINST'
else: v = 'UNDECIDED'
res['verdict'] = v; json.dump(res, open(f'{out}/tess_{sec}.json', 'w')); np.savez(f'{out}/tess_{sec}.npz', t=t, star=F[:, sy, sx], box=F[:, sy - 1:sy + 2, sx - 1:sx + 2].sum((1, 2)), bright=F[:, B].sum(1))
f1 = lambda L: [round(float(x), 2) for x in L]
print(f"S{sec} raw {raw} bins {len(t)} t {t.min():.1f}-{t.max():.1f} pred {f1(mids)} | {v}\n   dip", {k: (round(x, 2) if isinstance(x, float) else x) for k, x in (dip or {}).items() if k not in 'DA'}, '\n   quiet star', f1(s), 'sd', round(float(s.std()), 2) if len(s) else '', '\n   quiet bright', f1(b), 'comp', f1([q['comp'] for q in Q]))
