"""Brightness of every star on every ZTF cut-out: all Gaia stars of the picture are fitted together, places fixed from Gaia,
one elliptical Moffat profile per picture, flat sky plus gradient. Then one zero point per picture from constant stars, tied to Pan-STARRS.

    uv run --with numpy,pandas,scipy,astropy,pyarrow python star_fit.py CUTOUTS OUT [PROCESSES]

CUTOUTS holds the public ZTF science images (cut-outs of 110 arcsec, field 385, CCD 15, quadrant 2, filters g and r) named as at IRSA:
  https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/YYYY/MMDD/FFFFFF/ztf_<filefracday>_000385_<zg|zr>_c15_o_q2_sciimg.fits?center=285.922037,-6.515517&size=110arcsec&gzip=false
The pictures used are listed in ztf_images.csv (column image = filefracday). OUT gets ztf_images.csv and ztf_control_stars.csv."""
import numpy as np, pandas as pd, sys, glob, os, warnings
from multiprocessing import Pool
from astropy.io import fits
from astropy.wcs import WCS
from scipy import sparse
from scipy.optimize import least_squares
warnings.simplefilter('ignore')
T, N = 4205710316447046656, 4205710320763031424          # the star, its neighbour
H = 9; COS = np.cos(np.radians(-6.5155)); HERE = os.path.dirname(os.path.abspath(__file__))
g = pd.read_csv(HERE + '/field_stars.csv'); s = g[g.G < 20.6].reset_index(drop=True)
col = s.bp_rp.clip(0.3, 4).fillna(1.8); GUESS = {'g': (s.G + .45*col + .05).values, 'r': (s.G + .05).values}
oy, ox = np.mgrid[-H:H+1, -H:H+1]


def profile(ix, iy, px, py, a, b, t, be):
    X = ox[None] + (ix - px)[:, None, None]; Y = oy[None] + (iy - py)[:, None, None]; ct, st = np.cos(t), np.sin(t)
    return (be - 1)/(np.pi*a*b)*(1 + ((X*ct + Y*st)/a)**2 + ((-X*st + Y*ct)/b)**2)**(-be)


def one(path):
    with fits.open(path) as h:
        k = next(x for x in h if x.data is not None); im = k.data.astype(float); hd = k.header
    ny, nx = im.shape; band = path.split('_z')[-1][0]; jd = float(hd['OBSJD']); yr = 2000 + (jd - 2451545)/365.25
    x, y = WCS(hd).all_world2pix(np.c_[s.ra + (yr - 2016)*s.pmra.fillna(0)/3.6e6/COS, s.dec + (yr - 2016)*s.pmdec.fillna(0)/3.6e6], 0).T
    im[im < -200] = np.nan; bad = ~np.isfinite(im)
    S = np.where((x > -H) & (x < nx + H - 1) & (y > -H) & (y < ny + H - 1))[0]; x, y = x[S], y[S]
    sky = np.nanmedian(im); sd = 1.4826*np.nanmedian(np.abs(im[im < sky] - sky)); gain = float(hd.get('GAIN', 6.2)); zp = float(hd.get('MAGZP', 26.2)); fw = float(hd.get('SEEING', 2.0))
    bad |= np.nan_to_num(im, nan=1e9) > .8*float(hd.get('SATURATE', 5e4)); d = np.where(bad, 0, im - sky).ravel(); rel = 10**(-.4*(GUESS[band][S] - zp))
    W = np.where(bad.ravel(), 0, 1/(sd**2 + np.clip(d, 0, None)/gain + (.02*np.clip(d, 0, None))**2)); sq = np.sqrt(W)
    ix, iy = np.round(x).astype(int), np.round(y).astype(int); JX, JY = ix[:, None, None] + ox[None], iy[:, None, None] + oy[None]
    ins = (JX >= 0) & (JX < nx) & (JY >= 0) & (JY < ny); J = np.where(ins, JY*nx + JX, 0)
    model = lambda q: profile(ix, iy, x + q[0], y + q[1], abs(q[2]) + .3, abs(q[3]) + .3, q[4], 1.3 + abs(q[5]))*ins
    res = lambda q: (np.bincount(J.ravel(), (model(q)*rel[:, None, None]*q[6]).ravel(), minlength=nx*ny) + q[7]*sd - d)*sq
    fit = lambda q, n: least_squares(res, q, loss='soft_l1', x_scale=[.1, .1, .2, .2, .5, .5, .1, .1], max_nfev=n).x
    q = fit([0, 0, fw*.9, fw*.9, .3, 1.7, 1, 0], 25)
    for turn in range(2):                              # solve all brightnesses, then the profile once more with them
        P = model(q); yy, xx = np.divmod(np.arange(nx*ny), nx)
        A = sparse.csr_matrix((P[ins], (J[ins], np.repeat(np.arange(len(x)), ins.reshape(len(x), -1).sum(1)))), shape=(nx*ny, len(x)))
        B = sparse.hstack([A, sparse.csr_matrix(np.c_[np.ones(nx*ny), xx/nx - .5, yy/ny - .5])]).tocsr(); BW = B.multiply(W[:, None]).tocsr()
        M = (B.T @ BW).toarray(); M[np.diag_indices(len(M))] += 1e-9; f = np.linalg.inv(M) @ (BW.T @ d)
        if turn == 0: rel = np.clip(f[:-3], 0, None); q[6] = 1; q = fit(q, 15)
    seen = np.array([ins[i].mean()*(1 - (W[J[i][ins[i]]] == 0).mean()) if ins[i].any() else 0 for i in range(len(x))])
    return pd.DataFrame(dict(source_id=s.source_id.values[S], flux=f[:-3], seen=seen, image=os.path.basename(path)[4:18], band=band, mjd=round(jd - 2400000.5, 5), zp=zp))


def job(p):
    try: return one(p)
    except Exception as e: print('skipped', os.path.basename(p), repr(e)[:80], flush=True)


if __name__ == '__main__':
    F = sorted(f for f in glob.glob(sys.argv[1] + '/*_sciimg.fits') if '_zg_' in f or '_zr_' in f); out = sys.argv[2]
    with Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 1) as P: d = pd.concat([x for x in P.imap_unordered(job, F, chunksize=2) if x is not None])
    d = d[d.seen > .95].sort_values(['band', 'mjd', 'source_id']); ps = g.set_index('source_id')[['ps_g', 'ps_r']]; I, C = [], []
    for b in 'gr':
        q = d[d.band == b].copy(); q['m'] = q.zp - 2.5*np.log10(q.flux.where(q.flux > 0)); a = q.groupby('source_id').m.agg(['median', 'count']); n = q.image.nunique()
        M = q[q.source_id.isin(a.index[(a['count'] > .9*n) & a['median'].between(15, 18.7)].difference([T, N]))].pivot(index='image', columns='source_id', values='m')
        for _ in range(8):                             # constant stars: those whose scatter about the common zero point stays small
            mu = M.median(); z = M.sub(mu).median(axis=1); mu = M.sub(z, axis=0).median(); r = M.sub(mu).sub(z, axis=0); M = M[r.columns[1.4826*r.abs().median() < .035]]
        z = M.sub(mu[M.columns]).median(axis=1); c = (ps.ps_g - ps.ps_r).reindex(M.columns); y = ps['ps_' + b].reindex(M.columns) - mu[M.columns]; k = y.notna() & c.notna() & ((y - y.median()).abs() < .2)
        for _ in range(3): p = np.polyfit(c[k], y[k], 1); e = y - np.polyval(p, c); k &= e.abs() < 3*1.4826*e[k].abs().median()
        print(b, 'pictures', n, 'constant stars', M.shape[1], 'colour term %.3f' % p[0], 'scatter against Pan-STARRS %.3f' % e[k].std(), flush=True)
        colour = (ps.ps_g - ps.ps_r).reindex(q.source_id).fillna(.9).values
        q['ujy'] = 10**(-.4*(q.zp - q.image.map(z) + np.polyval(p, colour) - 23.9))*q.flux; q['year'] = (2000 + (q.mjd - 51544.5)/365.25).astype(int)
        t = q[q.source_id.isin([T, N])].pivot(index=['band', 'image', 'mjd'], columns='source_id', values='ujy').reset_index(); t.columns = ['band', 'image', 'mjd', 'star_ujy', 'neighbour_ujy']; I.append(t.dropna())
        u = q[~q.source_id.isin([T, N])].groupby(['source_id', 'year']).ujy.agg(['median', 'count']).unstack(); u = u[(u['count'].min(axis=1) >= 10) & (u['count'].notna().all(axis=1))]['median']
        u = (23.9 - 2.5*np.log10(u.where(u > 0))).dropna(); u = u[u.median(axis=1).between(17, 20.9)]; u.insert(0, 'band', b); C.append(u.reset_index())
    I = pd.concat(I); I.round(3).to_csv(out + '/ztf_images.csv', index=False); C = pd.concat(C).round(4); C.to_csv(out + '/ztf_control_stars.csv', index=False); print(len(I), 'pictures,', len(C), 'control rows')
