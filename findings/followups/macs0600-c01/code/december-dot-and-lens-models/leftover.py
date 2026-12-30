"""leftover.py: after cut.py and dot.py. Is anything left at the explosion's own place on 3 December 2026 in the second color of that day, F300M (3.0 micrometers)?
There is no F300M picture of the place from before the explosion. So the pictures of 29 November 2025 on both sides of that color stand in: F277W and F356W.
Two star images at fixed places (explosion, older dot) on a flat ground. Shape: the explosion itself, January 2026 minus November 2025, in F277W (for F300M a little broadened) and in each other color.
Errors: the same fit at random places around (middle deviation, so that galaxies there don't count).
This question came up after the measurement of the dot. No mark was set before. Read it as a hint."""
import numpy as np, dot as o
from scipy.ndimage import gaussian_filter, maximum_filter, shift
Z = np.load('dot.npz'); sn, old = Z['sn'], Z['old']; S = o.S; g = np.arange(-.5, .5 + S/2, S); X, Y = np.meshgrid(g, g)
NOV = ['f277w', 'f356w', 'f410m', 'f444w']; E = [('f300m', '2026-12')] + [(b, d) for b in NOV for d in ('2025-11', '2026-01')]
for e in E: o.P[e] = o.load(*e)
# 1. shift of every picture against F200W of January 2026, by compact objects
base = ('f200w', '2026-01'); a, w, sc = o.P[base]; stars = Z['stars']; OFF = {}
q = gaussian_filter(np.nan_to_num(a), 1.2); j, i = np.nonzero(q == maximum_filter(q, 9)); u, v = o.pix(w, *o.SN); k = np.hypot(i-u, j-v)*sc < 20; j, i = j[k], i[k]; n = np.argsort(-q[j, i])[:300]
ra, de = w.all_pix2world(i[n], j[n], 0); XX, YY = (o.C0[0]-ra)*3600*o.cd, (de-o.C0[1])*3600; gg = np.arange(-.3, .3+S/2, S)
def middle(e, x, y):
    c = o.cut(*e, x, y, h=.3)
    if not np.isfinite(c).all(): return None
    try: return o.centroid(c-np.nanmedian(c), gg)
    except ValueError: return None
ref = [(x, y, middle(base, x, y)) for x, y in zip(XX, YY) if np.hypot(x-o.SN[0], y-o.SN[1]) > .4]
ref = [r for r in ref if r[2] and r[2][2] > 40 and r[2][3] < .06 and np.hypot(*r[2][:2]) < .1]
for e in E:
    d = []
    for x, y, r in ref:
        m = middle(e, x, y)
        if m and m[2] > 40 and m[3] < .1 and np.hypot(*m[:2]) < .13: d.append((m[0]-r[0], m[1]-r[1]))
    d = np.array(d); md = np.median(d, 0); ok = np.hypot(*(d-md).T) < .03; md = np.median(d[ok], 0); OFF[e] = md + Z['off_f200w_2026-01']; print('%s %s: shift west %.3f north %.3f arcsec from %d objects, scatter %.3f %.3f' % (*e, *md, ok.sum(), *(1.48*np.median(abs(d[ok]-md), 0))))
C = {e: o.cut(*e, *o.SN, dx=OFF[e][0], dy=OFF[e][1]) for e in E}
# 2. shape of a star in each color from the explosion itself
D = {}
for b in NOV:
    z = C[b, '2026-01'] - C[b, '2025-11']; R = np.hypot(X-sn[0], Y-sn[1]); z = z-np.median(z[(R > .36) & (R < .48)]); z[R > .36] = 0; D[b] = shift(z, (-sn[1]/S, -sn[0]/S), order=3)
def shape(b):
    z = gaussian_filter(D['f277w'], .040*np.sqrt((3.0/2.77)**2-1)/S) if b == 'f300m' else D[b]
    return z/(z.sum()*S*S)
SH = {b: shape(b) for b in NOV+['f300m']}
def fit(z, b, r):
    c = (sn+old)/2; k = np.isfinite(z) & (np.hypot(X-c[0], Y-c[1]) < r)
    M = np.column_stack([shift(SH[b], (p[1]/S, p[0]/S), order=3)[k] for p in (sn, old)] + [np.ones(k.sum())]); return np.linalg.lstsq(M, z[k], rcond=None)[0][:2]
# 3. the place itself and random places
rng = np.random.default_rng(12); T = [('f300m', '2026-12')] + [(b, '2025-11') for b in NOV]; places = [(o.SN[0]+rng.uniform(-9, 9), o.SN[1]+rng.uniform(-9, 9)) for _ in range(700)]; out = ['filter,day,explosion_nJy,explosion_error,older_dot_nJy,older_dot_error,random_places,places_as_high']
CC = {e: [o.cut(*e, x, y, dx=OFF[e][0], dy=OFF[e][1]) for x, y in places] for e in T}
for r in (.24, .20, .28):
    N = {}; V = {}
    for e in T:
        V[e] = fit(C[e], e[0], r); N[e] = np.array([fit(c, e[0], r) if np.isfinite(c).all() else (np.nan, np.nan) for c in CC[e]])
        m = np.nanmedian(N[e], 0); s = 1.48*np.nanmedian(abs(N[e]-m), 0); print('circle %.2f, %s %s: explosion %.1f +- %.1f nJy, older dot %.1f +- %.1f, %d random places' % (r, *e, V[e][0], s[0], V[e][1], s[1], np.isfinite(N[e][:, 0]).sum()))
        if r == .24: out.append('%s,%s,%.1f,%.1f,%.1f,%.1f,%d,%d' % (e[0].upper(), e[1], V[e][0], s[0], V[e][1], s[1], np.isfinite(N[e][:, 0]).sum(), (N[e][:, 0]-m[0] >= V[e][0]).sum()))
    d = V[T[0]]-(V[T[1]]+V[T[2]])/2; nn = N[T[0]]-(N[T[1]]+N[T[2]])/2; nn = nn[np.isfinite(nn[:, 0])]; m = np.median(nn, 0); s = 1.48*np.median(abs(nn-m), 0)
    if r == .24: out.append('F300M minus the mean of F277W and F356W,2026-12 minus 2025-11,%.1f,%.1f,%.1f,%.1f,%d,%d' % (d[0], s[0], d[1], s[1], len(nn), (nn[:, 0]-m[0] >= d[0]).sum()))
    print('circle %.2f, F300M minus the mean of F277W and F356W: explosion %.1f +- %.1f, older dot %.1f +- %.1f; random places as high as the explosion: %d of %d' % (r, d[0], s[0], d[1], s[1], (nn[:, 0]-m[0] >= d[0]).sum(), len(nn)))
open('leftover.csv', 'w').write('\n'.join(out)+'\n')
