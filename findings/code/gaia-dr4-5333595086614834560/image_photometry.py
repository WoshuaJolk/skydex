"""Measures the star T and its neighbour N (3.4 arcsec north) on CCD images (DECam, Mosaic-2) and on digitised Schmidt plates (SuperCOSMOS).

    python image_photometry.py ccd GAIA_FIELD.parquet IMAGE.fits ...       T and N apart, circle of 1.2 arcsec
    python image_photometry.py plate BAND YEAR GAIA_FIELD.parquet PLATE.fits.gz     T and N together (the plates do not separate them)

The brightness scale is Johnson-Cousins made from the Gaia magnitudes of the field stars, so i images are given on the I scale."""
import sys, os, warnings
import numpy as np, pandas as pd, sep
from astropy.io import fits
from astropy.wcs import WCS
from scipy.spatial import cKDTree
warnings.simplefilter('ignore'); sep.set_extract_pixstack(3000000)
T, N = 5333595086614834560, 5333595086595451904; RA0, DE0 = 173.976232, -63.273092; C0 = np.cos(np.radians(DE0))


def field(path, faint, half):
    g = pd.read_parquet(path); x = (g.phot_bp_mean_mag - g.phot_rp_mean_mag); g = g[x.notna() | g.source_id.isin([T, N])]; x = g.phot_bp_mean_mag - g.phot_rp_mean_mag; G = g.phot_g_mean_mag; g = g.assign(
        c=x, B=G + 0.01448 + 0.6874*x + 0.3604*x**2 - 0.06718*x**3 + 0.006061*x**4, V=G + 0.02704 - 0.01424*x + 0.2156*x**2 - 0.01426*x**3,
        R=G + 0.02275 - 0.3961*x + 0.1243*x**2 + 0.01396*x**3 - 0.003775*x**4, I=G - 0.01753 - 0.76*x + 0.0991*x**2, X=(g.ra - RA0)*C0*3600, Y=(g.dec - DE0)*3600)
    return g[(G < faint) & (abs(g.X) < half) & (abs(g.Y) < half)].fillna({'pmra': 0, 'pmdec': 0}).reset_index(drop=True)


def places(g, year): return RA0 + (g.X + g.pmra/1e3*(year - 2017.5))/3600/C0, DE0 + (g.Y + g.pmdec/1e3*(year - 2017.5))/3600


def ccd(gaia, files):
    g = field(gaia, 20.3, 230); m = g.I.values; t = cKDTree(g[['X', 'Y']].values)
    iso = np.array([not any(k != i and m[k] < m[i] + 3 for k in t.query_ball_point(t.data[i], 4.5)) for i in range(len(g))]); j, n = [int(np.flatnonzero(g.source_id == s)[0]) for s in (T, N)]
    for f in files:
        H = fits.open(f, ignore_missing_end=True); h0 = H[0].header
        for q in H:
            if q.data is None or q.data.ndim != 2 or 'CRVAL1' not in q.header: continue
            key = lambda k: h0.get(k, q.header.get(k)); yr = 2000 + (float(key('MJD-OBS')) - 51544.5)/365.25; w = WCS(q.header); D = np.ascontiguousarray(np.nan_to_num(q.data.astype(float))); ny, nx = D.shape
            x, y = w.all_world2pix(*places(g, yr), 0, quiet=True, maxiter=60)
            if not (40 < x[j] < nx - 40 and 40 < y[j] < ny - 40): continue
            ps = abs(np.linalg.det(w.pixel_scale_matrix))**.5*3600; a, b = [slice(max(0, int(v[j] - 260/ps)), int(v[j] + 260/ps)) for v in (y, x)]; S = np.ascontiguousarray(D[a, b]); x, y = x - b.start, y - a.start; ny, nx = S.shape
            S = S - sep.Background(S, bw=64, bh=64).back(); inn = (x > 40) & (y > 40) & (x < nx - 40) & (y < ny - 40); o = sep.extract(S, 5, err=1.4826*np.median(abs(S)), minarea=6); to = cKDTree(np.c_[o['x'], o['y']])
            cal = iso & inn & (m > 14.2) & (m < 18) & (g.c > .6) & (g.c < 2) & (g.source_id != T) & (g.source_id != N); P = np.c_[x, y]; u = np.c_[np.ones(len(P)), (P - P[j])/500]
            sh = np.zeros(2); rad = 12.
            for _ in range(8): d, i = to.query(P[cal] + sh); k = d < rad; sh = np.median(np.c_[o['x'], o['y']][i[k]] - P[cal][k], axis=0); rad = max(3., rad*.6)
            Q = P + sh
            for _ in range(4): d, i = to.query(Q[cal]); k = d < 2.; cf = np.linalg.lstsq(u[cal][k], np.c_[o['x'], o['y']][i[k]] - P[cal][k], rcond=None)[0]; Q = P + u@cf
            F, E, _ = sep.sum_circle(S, *np.where(inn[:, None], Q, 100.).T, 1.2/ps, bkgann=(5.5/ps, 8.5/ps)); z = np.where((F > 0) & inn, m + 2.5*np.log10(np.where(F > 0, F, 1)), np.nan); v = cal & np.isfinite(z)
            peak = np.array([S[int(round(b_)), int(round(a_))] if ok else 0 for (a_, b_), ok in zip(Q, inn)]); v &= peak < .5*S.max()
            for _ in range(8): c2 = np.polyfit(g.c[v] - 1.1, z[v], 1); r = z - np.polyval(c2, g.c - 1.1); s = 1.4826*np.median(abs(r[v])); v &= abs(r) < 3.5*s + .01
            mg = lambda i, c: np.polyval(c2, c - 1.1) - 2.5*np.log10(F[i]); print(f"{os.path.basename(f)[:34]:34s} {key('FILTER')[:1]} {yr:.3f} T {mg(j, 1.1):.2f} N {mg(n, 2.1):.2f}  ({v.sum()} field stars, scatter {s:.3f}, place {np.median(d[k])*ps:.2f} arcsec)"); break


def plate(gaia, band, year, f):
    g = field(gaia, 20.6, 330); m = g[band].values; h = fits.open(f)[0]; I = np.ascontiguousarray(h.data.astype(float)); H = fits.Header()
    for k in ('CRVAL1', 'CRVAL2', 'CRPIX1', 'CRPIX2', 'CD1_1', 'CD1_2', 'CD2_1', 'CD2_2', 'CTYPE1', 'CTYPE2'): H[k] = h.header[k]
    w = WCS(H); D = I - sep.Background(I, bw=64, bh=64).back(); o = sep.extract(D, 3, err=1.4826*np.median(abs(D - np.median(D))), minarea=6); to = cKDTree(np.c_[o['x'], o['y']]); P = np.c_[w.all_world2pix(*places(g, year), 0)]; P = P.T if P.shape[0] == 2 else P
    t = cKDTree(g[['X', 'Y']].values); fl = 10**(-.4*m); j = int(np.flatnonzero(g.source_id == T)[0]); near = [t.query_ball_point(p, 4.5) for p in t.data]; wide = [t.query_ball_point(p, 9.) for p in t.data]
    tot = np.array([-2.5*np.log10(fl[k].sum()) for k in near]); clean = np.array([fl[a].sum() > .8*fl[b].sum() for a, b in zip(near, wide)]) & (m < tot + .8); br = clean & (m > 12) & (m < 16.5); u = np.c_[np.ones(len(P)), (P - P[j])/400]; Q = P.copy(); rad = 6.
    for _ in range(9): d, i = to.query(Q[br]); k = d < rad; cf = np.linalg.lstsq(u[br][k], np.c_[o['x'], o['y']][i[k]] - P[br][k], rcond=None)[0]; Q = P + u@cf; rad = max(1.5, rad*.7)
    xy = np.array([(Q[a]*fl[a, None]).sum(0)/fl[a].sum() for a in near]); ny, nx = D.shape; ok = (xy > 25).all(1) & (xy[:, 0] < nx - 25) & (xy[:, 1] < ny - 25); px = abs(np.linalg.det(w.pixel_scale_matrix))**.5*3600
    for r in (3., 4., 5.):
        F = np.where(ok, sep.sum_circle(D, *np.where(ok[:, None], xy, 100.).T, r/px, bkgann=(9/px, 14/px))[0], np.nan)
        def read(i): c = np.flatnonzero(clean & (F > 0) & (np.arange(len(F)) != i) & (np.arange(len(F)) != j)); c = c[np.argsort(abs(np.log(F[c]/F[i])))[:40]]; return np.median(tot[c]), 1.4826*np.median(abs(tot[c] - np.median(tot[c])))
        a, s = read(j); c = np.flatnonzero(clean & (F > 0) & (abs(tot - a) < .7)); e = np.array([tot[i] - read(i)[0] for i in c]); print(f'{os.path.basename(f)} {year} {band}: T+N {a:.2f} +- {s:.2f} in {r:.0f} arcsec; Gaia mean of the sum {tot[j]:.2f}, brighter by {tot[j] - a:+.2f}; {len(c)} like stars differ by {1.4826*np.median(abs(e - np.median(e))):.2f}, at most {np.sort(abs(e))[-2:].round(2)}')


if __name__ == '__main__':
    if sys.argv[1] == 'ccd': ccd(sys.argv[2], sys.argv[3:])
    else: plate(sys.argv[4], sys.argv[2], float(sys.argv[3]), sys.argv[5])
