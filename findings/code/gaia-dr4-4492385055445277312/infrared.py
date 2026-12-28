"""3.4 micron (W1) of the star in four periods. The unWISE coadds are cumulative; pictures of single periods come from
later = (n_b*I_b - n_a*I_a)/(n_b - n_a). All CatWISE stars of the cut-out are fitted together (fixed places, one round profile measured on the deepest
coadd), and field stars of similar brightness give the zero point and the noise.

    uv run --with numpy,pandas,scipy,astropy python infrared.py COADDS OUT
COADDS/<version>/ holds the cut-outs (w1 img-m and n-m, 130 pixels) of versions allwise, neo5, neo6, neo7, neo11 from https://unwise.me/cutout_fits (ra=264.914946, dec=10.108459). Writes OUT/unwise_periods.csv and OUT/unwise_field.csv"""
import numpy as np, pandas as pd, glob, sys, os
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
c = pd.read_csv(os.path.dirname(os.path.abspath(__file__)) + '/catwise.csv'); V = ['allwise', 'neo5', 'neo6', 'neo7', 'neo11']; I, n = {}, {}
for v in V:
    with fits.open(glob.glob(f'{sys.argv[1]}/{v}/*-w1-img-m.fits')[0]) as h: I[v] = h[0].data.astype(float); hd = h[0].header
    with fits.open(glob.glob(f'{sys.argv[1]}/{v}/*-w1-n-m.fits.gz')[0]) as h: n[v] = h[0].data.astype(float)
part = lambda a, b: (n[b]*I[b] - n[a]*I[a])/np.where(n[b] > n[a], n[b] - n[a], np.nan); S = [('2019', 'neo5', 'neo6'), ('2020', 'neo6', 'neo7'), ('2021-24', 'neo7', 'neo11'), ('2020-24', 'neo6', 'neo11')]; P = {'2014-18': part('allwise', 'neo5')}; P.update({l: part(a, b) for l, a, b in S})
ny, nx = I['neo5'].shape; c['x'], c['y'] = WCS(hd).all_world2pix(np.c_[c.ra, c.dec], 0).T; c = c[c.x.between(-3, nx + 2) & c.y.between(-3, ny + 2) & (c.w1 < 18.2)].reset_index(drop=True); jj, ii = np.mgrid[:ny, :nx]


def profile(p, r2): s, t, a = p; return (1 - a)*np.exp(-r2/2/s**2)/(2*np.pi*s**2) + a*np.exp(-r2/2/t**2)/(2*np.pi*t**2)
def design(p): return np.stack([np.where(r2 < 144, profile(p, r2), 0).ravel() for r2 in ((ii - a)**2 + (jj - b)**2 for a, b in zip(c.x, c.y))] + [np.ones(nx*ny), (ii.ravel() - nx/2)/nx, (jj.ravel() - ny/2)/ny], 1)
def solve(A, y, k=slice(None)): M = A[k].T@A[k]; return np.linalg.solve(M + 1e-9*np.eye(len(M))*np.trace(M)/len(M), A[k].T@y[k])


D = I['neo11']; sd = 1.4826*np.median(np.abs(D - np.median(D))); w = 1/np.sqrt(sd**2 + (.03*np.clip(D, 0, None))**2).ravel()
def res(p): A = design(p)*w[:, None]; return np.clip(D.ravel()*w - A@solve(A, D.ravel()*w), -5, 5)


A = design(least_squares(res, [1., 2.2, .2], bounds=([.6, 1.3, 0], [1.8, 6, .8]), diff_step=1e-2, max_nfev=8).x)*w[:, None]; F = pd.DataFrame({k: solve(A, np.nan_to_num(v).ravel()*w, np.isfinite(v).ravel())[:len(c)] for k, v in P.items()})
m = 22.5 - 2.5*np.log10(F['2014-18'].clip(lower=1e-3)); t = c.sep.idxmin(); near = np.array([np.sort(np.hypot(c.x - a, c.y - b))[1]*2.75 for a, b in zip(c.x, c.y)])
k = c.x.between(4, nx - 5) & c.y.between(4, ny - 5) & (near > 7) & (c.sep > 1) & (m - m[t]).abs().lt(.5); out = []; keep = pd.DataFrame(dict(ra=c.ra, dec=c.dec, w1=c.w1))[k]
for l, a, b in S:
    r = F[l]/F['2014-18'] - 1; z = r[k].median(); q = r[k] - z; d = r[t] - z; keep['change_percent_' + l] = (100*q).round(1)
    out.append((l, int(n[b][ny//2, nx//2] - n[a][ny//2, nx//2]), round(100*d, 1), round(148.26*np.median(np.abs(q)), 1), int((q <= d).sum()), len(q)))
print('star: W1 %.2f in 2014-18; nearest CatWISE source %.1f arcsec away' % (m[t], near[t])); o = pd.DataFrame(out, columns='period exposures star_change_percent field_scatter_percent field_stars_that_fell_as_much field_stars'.split()); print(o.to_string(index=False)); o.to_csv(sys.argv[2] + '/unwise_periods.csv', index=False); keep.to_csv(sys.argv[2] + '/unwise_field.csv', index=False)
