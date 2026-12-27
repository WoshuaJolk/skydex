"""The images of 24 July 2010 (Hubble programme 11570, visit 20; WFC3 F555W, F814W, F160W), written by an AI agent.
python year_2010.py <folder of cut-outs> [star list]
Cut-outs: 24 arcsec squares of the archive products named below, centred on the source. Star list: stars_2010.csv (the default; first row = the source).
1. F555W and F814W are single short exposures full of cosmic rays. Light in small circles at the listed places, divided by the same in the images of January 2013 (same camera), scaled by neighbours.
2. F160W: all listed stars, stars seen only in the infrared and a smooth sky are fitted together. Writes hubble_2010.csv and stars_2010.csv."""
import csv, glob, os, sys, warnings; warnings.filterwarnings('ignore')
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, maximum_filter
from scipy.optimize import least_squares, minimize
from scipy.special import erf
RA, DEC = 50.527596, -15.410719; D = sys.argv[1]; LIST = sys.argv[2] if len(sys.argv) > 2 else 'stars_2010.csv'
T = [r for r in csv.DictReader(open(LIST)) if r['F814W_2019_microJy']]; C = lambda k: np.array([float(r[k]) for r in T])
E = np.c_[C('east_arcsec'), C('north_arcsec')]; F = {(b, y): C(f'{b}_{y}_microJy') for b in ('F555W', 'F814W') for y in ('2005', '2019')}; mean = {b: .5 * (F[b, '2005'] + F[b, '2019']) for b in ('F555W', 'F814W')}
JAN2013 = {'F555W': 1.5230, 'F814W': 1.6467}      # the source on 3 January 2013, measurement 1 (hubble_visits.csv)
rows = []; mad = lambda q: 1.48 * np.median(np.abs(q - np.median(q)))


def read(o):
    h = fits.open(max(glob.glob(f'{D}/{o}*.fits'), key=os.path.getsize)); s = h['SCI']; g = lambda k: s.header.get(k, h[0].header.get(k)); w = WCS(s.header)
    zp = -2.5 * np.log10(g('PHOTFLAM')) - 5 * np.log10(g('PHOTPLAM')) - 2.408; return np.nan_to_num(np.array(s.data, float)) * 10 ** (-.4 * (zp - 23.9)), w, np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600


def pixel(w, e, k): u, v = w.wcs_world2pix(RA + np.asarray(e) / 3600 / np.cos(np.radians(DEC)), DEC + np.asarray(k) / 3600, 0); return np.asarray(u, float), np.asarray(v, float)


def circle(im, e, r):
    S, w, px = im; u, v = map(float, pixel(w, *e)); i, j = round(v), round(u); m = 22
    if min(i, j) < m + 1 or i >= S.shape[0] - m - 1 or j >= S.shape[1] - m - 1: return np.nan
    Z = S[i - m:i + m + 1, j - m:j + m + 1]; Y, X = np.mgrid[i - m:i + m + 1, j - m:j + m + 1]; q = np.hypot(X - u, Y - v) * px; return ((Z - np.median(Z[(q > .35) & (q < .8)])) * np.clip((r - q) / px + .5, 0, 1)).sum()


def centre(im, e):
    S, w, px = im; u, v = map(float, pixel(w, *e)); i, j = round(v), round(u); s = S[i - 3:i + 4, j - 3:j + 4]; y, x = np.mgrid[-3:4, -3:4]
    r = least_squares(lambda p: (p[0] * np.exp(-((x - p[1]) ** 2 + (y - p[2]) ** 2) / 2 / p[3] ** 2) + p[4] - s).ravel(), [s.max(), u - j, v - i, 1, 0]).x; return (j + r[1] - u) * px, (i + r[2] - v) * px


for b in ('F555W', 'F814W'):
    A, B = read(f'hst_11570_20_wfc3_uvis_{b.lower()}_ib1f20'), read(f'hst_12880_75_wfc3_uvis_{b.lower()}_ic1375'); f = mean[b]; alone = np.array([np.sort(np.where(f > .2 * f[j], np.hypot(*(E - E[j]).T), 9))[1] > .25 for j in range(len(E))])
    g = np.nonzero(alone & (f > .45) & (f < 5) & (np.abs(np.log(F[b, '2005'] / F[b, '2019'])) < .12) & (np.hypot(*E.T) > .6) & (np.abs(E) < 11).all(1))[0]
    q = np.array([circle(A, E[j], .12) / circle(B, E[j], .12) for j in g]); q = q[np.isfinite(q) & (q > 0)]; k = np.median(q); s = circle(A, E[0], .12) / circle(B, E[0], .12) / k; v, e = s * JAN2013[b], s * JAN2013[b] * mad(q) / k; rows.append([b, 'circle, against January 2013', f'{v:.3f}', f'{e:.3f}', f'hst_11570_20_wfc3_uvis_{b.lower()}_ib1f20'])
    c = np.array([centre(A, E[j]) for j in g]); d = np.array(centre(A, E[0])) - np.median(c, 0); P = np.random.default_rng(1).uniform(-10.5, 10.5, (1500, 2)); share = np.mean([circle(A, p, .12) >= circle(A, E[0], .12) for p in P])
    print(f'{b} July 2010: {v:.2f} +- {e:.2f} microJy, AB {23.9 - 2.5 * np.log10(v):.2f}, {s:.2f} times January 2013; {len(q)} neighbours; place against neighbours {1000 * d[0]:.0f}, {1000 * d[1]:.0f} mas (scatter {1000 * mad(c[:, 0]):.0f}, {1000 * mad(c[:, 1]):.0f}); random places as bright {100 * share:.1f} per cent')

Z, W, px = read('hst_11570_20_wfc3_ir_f160w_ib1f20'); n = Z.shape[0]; yy, xx = np.mgrid[:n, :n]; knots = np.arange(-10, n + 20, 16); tent = np.clip(1 - np.abs(np.arange(n)[:, None] - knots) / 16, 0, None)
SKY = sp.csr_matrix(np.einsum('ia,jb->ijab', tent, tent).reshape(n * n, -1)); SKY = SKY[:, np.asarray((SKY != 0).sum(0)).ravel() > 0]; inner = (np.abs(xx - n / 2 + .5) < 82) & (np.abs(yy - n / 2 + .5) < 82)


def stars(u, v, P):
    """Star images: two round Gaussians, integrated over the pixels"""
    def one(c, s): b = np.rint(c).astype(int)[:, None] + np.arange(-6, 7); return b, .5 * (erf((b + .5 - c[:, None]) / s / 2 ** .5) - erf((b - .5 - c[:, None]) / s / 2 ** .5))
    (bx, X1), (by, Y1) = one(u, P[0]), one(v, P[0]); X2, Y2 = one(u, P[1])[1], one(v, P[1])[1]; V = (1 - P[2]) * Y1[:, :, None] * X1[:, None] + P[2] * Y2[:, :, None] * X2[:, None]; r = by[:, :, None] * n + bx[:, None]
    ok = (by[:, :, None] >= 0) & (by[:, :, None] < n) & (bx[:, None] >= 0) & (bx[:, None] < n); return sp.csr_matrix((V[ok], (r[ok], np.broadcast_to(np.arange(len(u))[:, None, None], V.shape)[ok])), shape=(n * n, len(u)))


def solve(p):
    a = np.r_[E, extra]; u, v = pixel(W, a[:, 0] + p[0], a[:, 1] + p[1]); A = sp.hstack([stars(u, v, (abs(p[2]), abs(p[3]), np.clip(p[4], 0, .9))), SKY]).tocsr(); m = len(u); N = (A.T @ A).tocsc() + sp.diags(np.r_[np.full(m, .02), np.full(A.shape[1] - m, 1e-6)])
    x = sla.spsolve(N, A.T @ Z.ravel()); return x, Z - (A @ x).reshape(n, n), A, N, u, v


extra = np.zeros((0, 2)); p = np.array([.04, -.015, .63, 1.09, .7]); step = [.03, .03, .05, .1, .05]
for turn in range(3):
    p = minimize(lambda q: 1e4 * np.mean(np.clip(np.abs(solve(q)[1][inner]), 0, .12) ** 2), p, method='Nelder-Mead', options=dict(maxiter=80, xatol=.003, fatol=1e-4, initial_simplex=np.vstack([p] + [p + np.eye(5)[k] * step[k] for k in range(5)]))).x; R = solve(p)[1]
    if turn == 2: break
    q = gaussian_filter(R, .8); y, x_ = np.nonzero((q == maximum_filter(q, 3)) & (q > 6 * mad(q))); w = W.wcs_pix2world(np.c_[x_, y], 0); e = np.c_[(w[:, 0] - RA) * 3600 * np.cos(np.radians(DEC)) - p[0], (w[:, 1] - DEC) * 3600 - p[1]]; old = np.r_[E, extra]
    extra = np.r_[extra, e[np.array([np.hypot(*(old - k).T).min() > .12 for k in e], bool) & (np.hypot(*e.T) > .25)]]
x, R, A, N, u, v = solve(p); P = (abs(p[2]), abs(p[3]), np.clip(p[4], 0, .9)); lu = sla.splu(N.tocsc()); a = np.r_[E, extra]; blank = []
for q in np.random.default_rng(3).uniform(-10, 10, (900, 2)):        # what the fit gives at places without a star
    if np.hypot(*(a - q).T).min() < .12 or np.hypot(*q) < .4: continue
    t = stars(*pixel(W, [q[0] + p[0]], [q[1] + p[1]]), P).toarray().ravel(); B = A.T @ t; blank.append((t @ Z.ravel() - B @ lu.solve(A.T @ Z.ravel())) / (t @ t + .02 - B @ lu.solve(B)))
blank = np.array(blank); img = R + (stars(u[:1], v[:1], P) @ x[:1]).reshape(n, n); i, j = round(v[0]), round(u[0]); S = slice(i - 3, i + 4), slice(j - 3, j + 4)
r = least_squares(lambda q: (q[0] * stars(u[:1] + q[1], v[:1] + q[2], P).toarray().reshape(n, n) + q[3] - img)[S].ravel(), [x[0], 0, 0, 0]).x; q = np.hypot(xx - u[0], yy - v[0]) * px; ring = ((img - np.median(img[(q > .5) & (q < .9)])) * np.clip((.4 - q) / px + .5, 0, 1)).sum()
for name, val in (('fit of all stars', x[0]), ('the same, place left free', r[0]), ('circle of 0.4 arcsec, neighbours removed', ring)): rows.append(['F160W', name, f'{val:.3f}', f'{mad(blank):.3f}', 'hst_11570_20_wfc3_ir_f160w_ib1f20'])
print(f'F160W July 2010: fit {x[0]:.2f}, place left free {r[0]:.2f} (moves by {1000 * r[1] * px:.0f}, {1000 * r[2] * px:.0f} mas), circle of 0.4 arcsec {ring:.2f} microJy; {len(blank)} blank places: middle {np.median(blank):.3f}, scatter {mad(blank):.3f}, as bright as the source: {(blank >= x[0]).sum()}; {len(E)} listed stars and {len(extra)} seen only in the infrared')
w = csv.writer(open('hubble_2010.csv', 'w')); w.writerow('filter how flux_microJy error_microJy archive_product'.split()); w.writerows(rows)
w = csv.writer(open('stars_2010.csv', 'w')); w.writerow('east_arcsec north_arcsec F555W_2005_microJy F555W_2019_microJy F814W_2005_microJy F814W_2019_microJy F160W_2010_microJy'.split())
for k in range(len(a)): w.writerow([f'{a[k, 0]:.4f}', f'{a[k, 1]:.4f}'] + ([f'{F[b, y][k]:.4f}' for b in ('F555W', 'F814W') for y in ('2005', '2019')] if k < len(E) else [''] * 4) + [f'{x[k]:.4f}'])
