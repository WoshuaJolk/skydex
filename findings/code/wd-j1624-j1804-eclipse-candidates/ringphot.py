"""Light of a faint star next to a bright one: a small circle on the star, minus the same circle at other places equally far from the bright neighbour.
usage: python -I ringphot.py PICTURES_DIR GAIA.tsv REF.tsv RA DEC NEIGHBOUR_RA NEIGHBOUR_DEC OUT.png [r=0.7] [away=1.9] [filters=J,Ks]"""
import sys, glob, os, warnings, numpy as np, pandas as pd
warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
D, G, RF = sys.argv[1:4]
RA, DE, BA, BD = map(float, sys.argv[4:8])
OUT = sys.argv[8]
o = dict((a.split('=') for a in sys.argv[9:]))
R0 = float(o.get('r', 0.7))
AW = float(o.get('away', 1.9))

def tsv(f):
    L = [l.rstrip('\n').split('\t') for l in open(f) if l.strip() and (not l.startswith('#'))]
    d = pd.DataFrame(L[3:], columns=[c.strip() for c in L[0]])
    return d.apply(lambda c: pd.to_numeric(c.str.strip(), errors='coerce') if c.name not in ('Qflg', 'Source') else c.str.strip())
g = tsv(G)
r = tsv(RF)
cd = np.cos(np.radians(DE))
res = []
P = []
for f in sorted(glob.glob(D + '/*.fits')):
    fl = os.path.basename(f).split('_')[0]
    if fl not in o.get('filters', 'J,Ks').split(','):
        continue
    hd = fits.open(f)
    best = None
    for h in hd:
        if h.data is None or h.data.ndim != 2:
            continue
        w = WCS(h.header)
        x, y = w.all_world2pix(RA, DE, 0)
        if 25 < x < h.data.shape[1] - 25 and 25 < y < h.data.shape[0] - 25:
            best = (h, w)
    if best is None:
        continue
    h, w = best
    I = h.data.astype(float)
    T = h.header.get('MJD-OBS') or hd[0].header.get('MJD-OBS')
    yr = (T - 57388.5) / 365.25
    px = np.hypot(w.wcs.cd[0, 0], w.wcs.cd[1, 0]) * 3600
    gx, gy = map(np.asarray, w.all_world2pix(g.RA_ICRS + g.pmRA.fillna(0) * yr / 3600000.0 / cd, g.DE_ICRS + g.pmDE.fillna(0) * yr / 3600000.0, 0))
    sk = np.nanmedian(I)
    n1 = 1.4826 * np.nanmedian(abs(I - sk))
    I = np.where(np.isfinite(I), I, sk)
    ff = lambda x, y: (lambda a, b: (a + ((I[b - 3:b + 4, a - 3:a + 4] - sk).clip(3 * n1, None) * np.arange(-3, 4)[None, :]).sum() / (I[b - 3:b + 4, a - 3:a + 4] - sk).clip(3 * n1, None).sum() - x, b + ((I[b - 3:b + 4, a - 3:a + 4] - sk).clip(3 * n1, None) * np.arange(-3, 4)[:, None]).sum() / (I[b - 3:b + 4, a - 3:a + 4] - sk).clip(3 * n1, None).sum() - y))(int(round(x)), int(round(y)))
    c = [ff(a, b) for a, b, m in zip(gx, gy, g.Gmag) if 14 < m < 17.5 and 12 < a < I.shape[1] - 12 and (12 < b < I.shape[0] - 12)]
    dx, dy = np.median(c, 0)
    gx = gx + dx
    gy = gy + dy
    q = (np.arange(11) - 5) / 11
    rad = R0 / px
    N = int(rad + 3)

    def ap(x, y):
        a, b = (int(round(x)), int(round(y)))
        yy, xx = np.mgrid[b - N:b + N + 1, a - N:a + N + 1]
        W = sum(((xx + u - x) ** 2 + (yy + v - y) ** 2 < rad ** 2 for u in q for v in q)) / 121
        return ((I[b - N:b + N + 1, a - N:a + N + 1] - sk) * W).sum()
    ti = int(np.argmin(np.hypot(gx - w.all_world2pix(RA, DE, 0)[0] - dx, gy - w.all_world2pix(RA, DE, 0)[1] - dy)))
    bx, by = w.all_world2pix(BA, BD, 0)
    bi = int(np.argmin(np.hypot(gx - bx - dx, gy - by - dy)))
    tx, ty, bx, by = (gx[ti], gy[ti], gx[bi], gy[bi])
    sep = np.hypot(tx - bx, ty - by)
    a0 = np.arctan2(ty - by, tx - bx)
    V = []
    for d in range(30, 331, 5):
        x, y = (bx + sep * np.cos(a0 + np.radians(d)), by + sep * np.sin(a0 + np.radians(d)))
        k = np.hypot(gx - x, gy - y) * px
        k[bi] = 99
        if k.min() < AW:
            continue
        V.append((d, ap(x, y)))
    V = np.array(V)
    ft = ap(tx, ty)
    col = [x for x in {'J': ('Jap3', 'Jmag3', 'Jmag'), 'Ks': ('Ksap3', 'Ksmag3', 'Kmag'), 'Y': ('Ymag3',), 'Z': ('Zmag3',), 'H': ('Hmag3', 'Hmag')}[fl] if x in r.columns][0]
    rx, ry = w.all_world2pix(r.RAJ2000, r.DEJ2000, 0)
    Z = []
    for i in np.where(np.isfinite(r[col]) & (r['e_' + col] < 0.05) & (r[col] > (12.8 if fl == 'J' else 12.2)))[0]:
        j = np.hypot(gx - rx[i], gy - ry[i]) * px
        k = np.argsort(j)[:2]
        if j[k[0]] > 0.5 or j[k[1]] < 3.5:
            continue
        x, y = (gx[k[0]], gy[k[0]])
        if not (22 < x < I.shape[1] - 22 and 22 < y < I.shape[0] - 22):
            continue
        z = ap(x, y) - np.median([ap(x + 3.6 / px * np.cos(t), y + 3.6 / px * np.sin(t)) for t in np.arange(0, 6.28, 0.52)])
        if z > 20 * n1:
            Z.append(r[col][i] + 2.5 * np.log10(z))
    Z = np.array(Z)
    zp = np.median(Z)
    sz = 1.4826 * np.median(abs(Z - zp))
    u = 10 ** (-0.4 * (18 - zp))
    near = V[(V[:, 0] <= 100) | (V[:, 0] >= 260)]
    bg = np.median(near[:, 1])
    sc = 1.4826 * np.median(abs(near[:, 1] - bg))
    res.append((fl, (ft - bg) / u, sc / u, (ft - np.median(V[:, 1])) / u, len(near), len(Z), sz))
    print('%s MJD %.4f: %d scale stars (scatter %.3f); star %.2f, ring %.2f with scatter %.2f (units of an 18th magnitude star, %d spots) -> %s = %.2f (+%.2f/-%.2f); with every spot %.2f' % (fl, T, len(Z), sz, ft / u, bg / u, sc / u, len(near), fl, 18 - 2.5 * np.log10((ft - bg) / u), 1.0857 * sc / max(ft - bg, 1e-09), 1.0857 * sc / max(ft - bg, 1e-09), 18 - 2.5 * np.log10(max((ft - np.median(V[:, 1])) / u, 0.001))))
    n = 161
    H = 7.5
    gg = np.linspace(-H, H, n) / px
    X, Y = np.meshgrid(gg, gg)
    P.append((fl, T, map_coordinates(I - sk, [by + Y, bx + X], order=1), n1, (tx - bx) * px, (ty - by) * px, H, [((a - bx) * px, (b - by) * px) for a, b in zip(gx, gy) if np.hypot(a - bx, b - by) * px < H * 1.3]))
d = pd.DataFrame(res, columns='f F S F2 n nz sz'.split())
for f, k in d.groupby('f'):
    m = k.F.mean()
    e = max(k.S.mean() / np.sqrt(1.5), k.F.std() / np.sqrt(len(k)))
    print('== %s mean %.3f +- %.3f of an 18th magnitude star = %.2f mag (range %.2f to %.2f); from every spot %.2f' % (f, m, e, 18 - 2.5 * np.log10(m), 18 - 2.5 * np.log10(m + e), 18 - 2.5 * np.log10(max(m - e, 0.001)), 18 - 2.5 * np.log10(max(k.F2.mean(), 0.001))))
nr = -(-len(P) // 4)
fig, ax = plt.subplots(nr, 4, figsize=(13, 3.4 * nr), squeeze=False)
ax = ax.ravel()
for a, (fl, T, z, n1, tx, ty, H, st) in zip(ax, P):
    a.imshow(np.arcsinh(z / n1 / 3), origin='lower', cmap='gray', vmin=-0.5, vmax=4.5, extent=[-H, H, -H, H])
    a.add_patch(plt.Circle((tx, ty), R0, fill=False, color='#4aa3ff', lw=1.4))
    a.add_patch(plt.Circle((0, 0), np.hypot(tx, ty), fill=False, color='#888', lw=0.6, ls=':'))
    a.set_title('%s MJD %.4f' % (fl, T), fontsize=9)
    for u, v in st:
        a.plot(u, v, '+', color='#ffb000', ms=5, mew=0.7)
    a.set_xlim(-H, H)
    a.set_ylim(-H, H)
plt.tight_layout()
plt.savefig(OUT, dpi=100)
