"""Measures the star and its field stars on cut-outs of digitised Harvard plates (DASCH DR7).

    python harvard_photometry.py CUTOUT_FOLDER GAIA_FIELD.parquet PLATE_LIST.csv OUT.npz

CUTOUT_FOLDER: files <plate>_<mosaic>_<solution>.fits.gz, from the public "cutout" service of DASCH (centre RA 173.976232, Dec -63.273092).
GAIA_FIELD: Gaia DR4 stars within 15 arcmin (source_id, ra, dec, pmra, pmdec, phot_g/bp/rp_mean_mag).
PLATE_LIST: the DASCH light-curve table of the place (series, plate_number, mosaic_number, solution_number, date_jd).

For each plate: find the stars, fit a smooth map to the Gaia places moved to the plate's date (the target is left out), fit the height of a star image at every
Gaia place, whether something is seen there or not, and divide by the scatter of the same fit at 500 empty places. The result is the "signal" of each star."""
import sys, os, glob, warnings
import numpy as np, pandas as pd, sep
from astropy.io import fits
from astropy.wcs import WCS
from scipy.spatial import cKDTree
warnings.simplefilter('ignore')
T, N = 5333595086614834560, 5333595086595451904          # the star; its neighbour 3.4 arcsec north
RA0, DE0 = 173.976232, -63.273092; C0 = np.cos(np.radians(DE0))


def blue(G, x):  # Johnson B from Gaia G and BP-RP (relation of the Gaia documentation)
    return G + 0.01448 + 0.6874*x + 0.3604*x**2 - 0.06718*x**3 + 0.006061*x**4


def field(path):
    g = pd.read_parquet(path); x = g.phot_bp_mean_mag - g.phot_rp_mean_mag; g['c'] = x; g['B'] = blue(g.phot_g_mean_mag, x)
    g['X'] = (g.ra - RA0)*C0*3600; g['Y'] = (g.dec - DE0)*3600
    g = g[(np.hypot(g.X, g.Y) < 900) & ((g.B < 18.7) | g.source_id.isin([T, N]))].fillna({'pmra': 0, 'pmdec': 0}).reset_index(drop=True)
    t = cKDTree(g[['X', 'Y']].values); B = g.B.values
    # isolated: nothing within 12 arcsec that is bright enough to matter, and no very bright star (blue 11 or brighter) within 40 arcsec
    g['iso'] = [not any(k != i and B[k] < B[i] + 1.5 for k in t.query_ball_point(t.data[i], 12)) and not any(k != i and B[k] < 11 for k in t.query_ball_point(t.data[i], 40)) for i in range(len(g))]
    return g


def light(D, x, y, sg):
    """height of a round Gaussian (sigma sg pixels) fitted at fixed places, above the median of a ring around each place"""
    q = np.arange(-9, 10); xx, yy = np.meshgrid(q, q); xi, yi = np.rint(x).astype(int), np.rint(y).astype(int); J = D[yi[:, None, None] + yy, xi[:, None, None] + xx]
    d = np.hypot(xx - (x - xi)[:, None, None], yy - (y - yi)[:, None, None]); ring = np.where((d > 5) & (d < 8.5), J, np.nan); b = np.nanmedian(ring.reshape(len(x), -1), axis=1)
    G = np.exp(-d**2/2/sg**2)*(d < 2.2*sg); return (G*(J - b[:, None, None])).sum((1, 2))/(G**2).sum((1, 2))


def measure(path, year, g):
    h = [q for q in fits.open(path) if q.data is not None][0]; I = np.squeeze(h.data).astype(float); I[~np.isfinite(I)] = np.nanmedian(I); w = WCS(h.header).celestial
    I -= np.median(I)
    if abs(np.percentile(I, .2)) > np.percentile(I, 99.8): I = -I
    I = np.ascontiguousarray(I); D = I - sep.Background(I, bw=48, bh=48).back(); s = 1.4826*np.median(abs(D - np.median(D)))
    o = sep.extract(D, 2., err=s, minarea=5); P = np.c_[g.X + g.pmra/1e3*(year - 2017.5), g.Y + g.pmdec/1e3*(year - 2017.5)]
    br = np.flatnonzero((g.B > 11) & (g.B < 15.2) & g.iso & (g.source_id != T)); tr = cKDTree(P[br])
    x0, y0 = w.all_world2pix(RA0 + P[:, 0]/3600/C0, DE0 + P[:, 1]/3600, 0); q = np.c_[x0, y0]; O = np.c_[o['x'], o['y']]; to = cKDTree(O); u = P/500
    A = np.c_[np.ones(len(P)), u, u[:, :1]**2, u[:, :1]*u[:, 1:], u[:, 1:]**2]; cur = q.copy(); rad = 5.
    for _ in range(9):
        d, i = to.query(cur[br]); k = d < rad
        if k.sum() < 12: return None
        n = 3 if rad > 3 else 6; cf = np.linalg.lstsq(A[br][k][:, :n], O[i[k]] - q[br][k], rcond=None)[0]; cur = q + A[:, :n]@cf; rad = max(1.2, rad*.7)
    d, i = to.query(cur[br]); k = d < 1.2; place = np.median(d[k])*1.44; fw = np.median(2.355*np.sqrt(o['a']*o['b'])[i[k]]); sg = max(.8, .85*fw/2.355)
    ny, nx = D.shape; inn = (cur[:, 0] > 22) & (cur[:, 1] > 22) & (cur[:, 0] < nx - 22) & (cur[:, 1] < ny - 22); F = np.full(len(P), np.nan); F[inn] = light(D, cur[inn, 0], cur[inn, 1], sg)
    rg = np.random.default_rng(7); far = cKDTree(cur[g.B < 18.0]); e = rg.uniform((25, 25), (nx - 25, ny - 25), (9000, 2)); e = e[far.query(e)[0]*1.44 > 9][:500]
    E = light(D, e[:, 0], e[:, 1], sg); z = np.median(E); n = 1.4826*np.median(abs(E - z))
    j = int(np.flatnonzero(g.source_id == T)[0]); H = 4; a, b = cur[j]; ai, bi = int(round(a)), int(round(b)); J = D[bi-H:bi+H+1, ai-H:ai+H+1]; yy, xx = np.mgrid[-H:H+1, -H:H+1]
    W = np.clip(J, 0, None)*np.exp(-((xx - a + ai)**2 + (yy - b + bi)**2)/2/(fw/2)**2); cx, cy = (W*xx).sum()/W.sum() - a + ai, (W*yy).sum()/W.sum() - b + bi
    return (F - z)/n, place, fw*1.44, cx*1.44, cy*1.44, np.percentile((E - z)/n, 99)


if __name__ == '__main__':
    cut, gaia, plates, out = sys.argv[1:5]; g = field(gaia); L = pd.read_csv(plates, dtype=str); L['k'] = L.series + L.plate_number.str.zfill(5) + '_' + L.mosaic_number + '_' + L.solution_number; L = L.drop_duplicates('k').set_index('k')
    M, R = [], []
    for f in sorted(glob.glob(cut + '/*.fits.gz')):
        k = os.path.basename(f)[:-8]; jd = float(L.loc[k, 'date_jd']); yr = 2000 + (jd - 2451545)/365.25
        try: v = measure(f, yr, g)
        except Exception as e: print(k, repr(e)[:80]); continue
        if v is None: print(k, 'too few stars for the map'); continue
        M.append(v[0]); R.append((k, round(jd, 3), round(yr, 4), *[round(float(q), 2) for q in v[1:]]))
    p = pd.DataFrame(R, columns='plate jd year place_scatter fwhm dx dy empty_top1'.split()); o = np.argsort(p.jd.values, kind='stable')
    np.savez_compressed(out, plate=np.array(list(p.plate), dtype='U20')[o], info=p.drop(columns='plate').to_numpy(float)[o], M=np.array(M, 'f4')[o], source_id=g.source_id.values, B=g.B.values, c=g.c.values, iso=g.iso.values); print(len(p), 'plates measured,', len(g), 'stars')
