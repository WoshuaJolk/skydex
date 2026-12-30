"""The same star in a second campaign.   second.py GAIA CAMP TARGET[,TARGET2]   -> cut-out data/cubes/extra/<gaia>_<camp>_<target>.npz, dip grid grids_extra/<same name>
prints only the quality of the light, no dips"""
import os; [os.environ.setdefault(k, '1') for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')]
import sys, gzip, io, numpy as np, pandas as pd; H = './'; sys.path[:0] = [H + 'faint', H]; import phot, heads, stars, around, offs
from astropy.io import fits
D = 'data/'; [os.makedirs(D + x, exist_ok=True) for x in ('cubes/extra', 'grids_extra')]
def neighbours(gaia, ra, dec, c, h):
    q = D + f'lists/around_{gaia}.csv'
    if not os.path.exists(q): around.around([(gaia, ra, dec)], q)
    A = pd.read_csv(q, dtype={'gaia': str, 'star': str}); y = stars.EPOCH[c] - 2016; A = A.assign(ra=A.ra + A.pmra.fillna(0) / 3.6e6 * y / np.cos(np.radians(A.dec)), dec=A.dec + A.pmdec.fillna(0) / 3.6e6 * y); x, yy = heads.pix(h, A.ra.values, A.dec.values); A['x'], A['y'] = x, yy; return A
def off_(c, target, ra, dec, cd):
    """predicted offset and width of the images; middle values when this campaign has not been measured yet"""
    try: return offs.model(c)(target, ra, dec, cd)
    except FileNotFoundError: return (0., 0., .5)
def cube(gaia, ra, dec, g, c, target, part=None):
    part = part or f'{c:02d}'; f = D + f'cubes/extra/{gaia}_{c:02d}_{target}.npz'; h = heads.head(target, part); A = neighbours(gaia, ra, dec, c, h); m = A[A.gaia == gaia].iloc[0]
    if not os.path.exists(f):
        with fits.open(io.BytesIO(gzip.decompress(heads.get(heads.url(target, part), timeout=90)))) as z: d = z[1].data; np.savez_compressed(f, t=np.asarray(d['TIME'], float), cube=np.asarray(d['FLUX'], 'f4'), q=np.asarray(d['QUALITY'], 'i4'), p1=np.asarray(d['POS_CORR1'], 'f4'), p2=np.asarray(d['POS_CORR2'], 'f4'), ap=z[2].data > 0, xy=np.array([m.x, m.y]), txy=np.array([0., 0.]), g=float(g), target=target)
    with np.load(f) as z: Z = {k: z[k] for k in z.files}
    O = [(float(a), float(b), float(q)) for a, b, q, i in zip(A.x, A.y, A.g, A.gaia) if i != gaia and np.isfinite(q)]; return Z, O, off_(c, target, ra, dec, h["cd"])
if __name__ == '__main__':
    gaia, c = sys.argv[1], int(sys.argv[2]); n = pd.read_csv('data/neighbours.csv', dtype={'gaia': str}); r = n[n.gaia == gaia].iloc[0]
    for tg in map(int, sys.argv[3].split(',')):
        Z, O, off = cube(gaia, r.ra, r.dec, r.g, c, tg); ny, nx = Z['ap'].shape; print(f'C{c} patch of EPIC {tg}: {nx} x {ny}, star at x {Z["xy"][0]:.2f} y {Z["xy"][1]:.2f}, exposures {len(Z["t"])}', flush=True)
        if not (-.5 < Z['xy'][0] < nx - .5 and -.5 < Z['xy'][1] < ny - .5): print('   not on this patch'); continue
        S = phot.Star(Z, O, off); M = S.grid(); np.savez_compressed(D + f'grids_extra/{gaia}_{c:02d}_{tg}.npz', **{f'm{i}': np.array(m[:3]) for i, m in enumerate(M)}, **{f'x{i}': m[3] for i, m in enumerate(M)}); e = M[2][3][1]; e = e[e > 0]
        print(f'   own light found {S.Ffit / S.F:.2f} of Gaia\'s, level {S.level:.2f}, seen {S.seen}, width {S.w:.2f}, error of a 2.4-h dip {1e6 / np.sqrt(np.median(e)):.0f} ppm, scatter of S {1.4826 * np.median(abs(M[2][3][0][M[2][3][1] > 0] / np.sqrt(e))):.2f}, days {M[0][2]:.1f} to {S.L[-1][0][-1]:.1f}', flush=True)
