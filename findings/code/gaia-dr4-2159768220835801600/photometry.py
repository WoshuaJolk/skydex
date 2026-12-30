"""Brightness of the star on every public ZTF image of 9 January to 22 July 2019, measured on the images themselves.

    uv run --with numpy,pandas,scipy,astropy,requests python photometry.py CUTOUT_FOLDER

Cut-outs (6 arcmin) that are not in the folder are fetched from IRSA, one per second (about 310 files, 160 MB).
For each image: the shape of a star is the median of the bright lone stars, each shifted to the same centre; this shape
plus a flat sky is fitted at the Gaia position of every lone star. The zero point, with a term for star colour, comes from
the comparison stars. The normal level (1.000) of each star, field and band is its median after 20 May 2019.
Writes ztf_images.csv (our star) and ztf_images_controls.csv (the same for every comparison star of G 15 to 18.2)."""
import os, sys, time, warnings
import numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import shift
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
DIR = sys.argv[1].rstrip('/') + '/'
TARGET = 2159768220835801600
QUIET = 58623.0                          # MJD of 20 May 2019
S = pd.read_csv(HERE + 'stars.csv'); X = pd.read_csv(HERE + 'exposures.csv')
it = int(np.flatnonzero(S.source_id == TARGET)[0]); G = S.G.to_numpy(); col = np.nan_to_num(S.bp_rp.to_numpy() - 1.2)
cd = np.cos(np.radians(S.dec[it])); dx = (S.ra - S.ra[it]).to_numpy() * cd * 3600; dy = (S.dec - S.dec[it]).to_numpy() * 3600
lone = np.array([not ((np.hypot(dx - dx[i], dy - dy[i]) < 8) & (np.arange(len(S)) != i) & (G < G[i] + 3)).any() for i in range(len(S))])
R = 10; yy, xx = np.mgrid[-R:R + 1, -R:R + 1]; rr = np.hypot(xx, yy)


def cutout(r):
    name = f'ztf_{r.filefracday}_{r.field:06d}_{r.filtercode}_c{r.ccdid:02d}_o_q{r.qid}_sciimg.fits'
    if not os.path.exists(DIR + name):
        import requests
        f = str(r.filefracday); u = f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/{name}?center=276.773715,61.49831&size=360arcsec&gzip=false'
        q = requests.get(u, timeout=90); time.sleep(1)
        if q.status_code != 200: return None
        open(DIR + name, 'wb').write(q.content)
    return DIR + name


def stamp(im, x, y):
    a, b = int(round(x)), int(round(y))
    return im[b - R:b + R + 1, a - R:a + R + 1], x - a, y - b


rows = []
for r in X.itertuples():
    f = cutout(r)
    if f is None: continue
    h = fits.open(f); im = h[0].data.astype(float); im[im < -300] = np.nan; ny, nx = im.shape
    x, y = WCS(h[0].header).all_world2pix(S.ra, S.dec, 0); ok = lone & (x > 14) & (x < nx - 15) & (y > 14) & (y < ny - 15)
    st = []
    for k in np.flatnonzero(ok & (G > 12.5) & (G < 16.8)):
        z, a, b = stamp(im, x[k], y[k])
        if not np.isfinite(z).all(): continue
        s = shift(z - np.median(z[rr > 8.5]), (-b, -a), order=3); st.append(s / s[rr < 6].sum())
    if len(st) < 5: continue
    P = np.median(st, 0); P[rr > 9] = 0; P /= P.sum()
    for k in np.flatnonzero(ok & (G < 18.4)):
        z, a, b = stamp(im, x[k], y[k]); Q = shift(P, (b, a), order=3); m = np.isfinite(z) & (rr < 9.5)
        if m.sum() < 270: continue
        for _ in range(3):                                    # least squares: star shape + flat sky; drop outliers far from the star
            q, z1 = Q[m], z[m]; M = np.array([[q @ q, q.sum()], [q.sum(), m.sum()]]); fl, sky = np.linalg.solve(M, [q @ z1, z1.sum()]); res = z - fl * Q - sky
            sd = 1.4826 * np.median(abs(res[m & (rr > 5)])); m = m & ~((abs(res) > 4 * sd) & (rr > 5))
        e = np.sqrt(np.linalg.inv(M)[0, 0] * sd ** 2 + max(fl, 0) / 6.2)
        rows.append((r.filefracday, r.mjd_mid, r.filtercode[1], r.field, k, fl, e, r.seeing, r.airmass, r.maglimit))
D = pd.DataFrame(rows, columns='exp mjd band field k f e seeing airmass maglimit'.split()); print(D.exp.nunique(), 'images measured')

out = []
for (b, fld), g in D.groupby(['band', 'field']):
    F = g.pivot_table(index='exp', columns='k', values='f'); t = g.groupby('exp').mjd.first().reindex(F.index); q = (t > QUIET).to_numpy()
    if q.sum() < 5: print('left out: field', fld, b, len(F), 'images, too few later ones for a normal level'); continue
    K = F.columns.to_numpy(); L = np.log(F.where(F > 0)); lev = L[q].median(); comp = (G[K] > 13.8) & (G[K] < 17.4) & (K != it)
    for _ in range(5):
        Z = []
        for e in F.index:
            d = (L.loc[e] - lev).to_numpy(); w = comp & np.isfinite(d); w &= abs(d - np.median(d[w])) < .08
            Z.append(np.linalg.lstsq(np.vstack([np.c_[np.ones(w.sum()), col[K][w]], [0, 1.]]), np.r_[d[w], 0], rcond=None)[0])
        Z = np.array(Z); T = pd.DataFrame(Z[:, :1] + Z[:, 1:] * col[K], index=F.index, columns=K); lev = lev + (L - lev - T)[q].median()
    g = g.assign(rel=[g_.f / np.exp(lev[g_.k] + T.at[g_.exp, g_.k]) for g_ in g.itertuples()], erel=[g_.e / np.exp(lev[g_.k] + T.at[g_.exp, g_.k]) for g_ in g.itertuples()])
    c = g[g.k.map(lambda k: 15 < G[k] < 17.4)]; g = g.join(c.groupby('exp').rel.agg(comp_median='median', comp_scatter=lambda v: 1.4826 * np.median(abs(v - v.median())), n_comp='size'), on='exp'); out.append(g)
D = pd.concat(out).sort_values('mjd')
D['erel'] = np.hypot(D.erel, .012)                            # 1.2 percent: scatter of bright comparison stars beyond their photon noise
c = D[D.k == it].rename(columns=dict(exp='image', rel='flux', erel='err'))
c[['image', 'mjd', 'band', 'field', 'flux', 'err', 'seeing', 'airmass', 'maglimit', 'comp_median', 'comp_scatter', 'n_comp']].round(dict(mjd=5, flux=4, err=4, seeing=2, comp_median=4, comp_scatter=4)).to_csv(HERE + 'ztf_images.csv', index=False)
c = D[(D.k != it) & D.k.map(lambda k: 15 < G[k] < 18.2)]; c = c.assign(source_id=S.source_id.to_numpy()[c.k])
for v, n in (('rel', 'ztf_images_controls.csv'), ('erel', 'ztf_images_controls_err.csv')):
    w = (c.pivot_table(index=['exp', 'mjd', 'band', 'field'], columns='source_id', values=v) * 1000).round().astype('Int64'); w.reset_index().round(dict(mjd=4)).to_csv(HERE + n, index=False)
print(len(D[D.k == it]), 'images with our star;', c.source_id.nunique(), 'comparison stars')
