"""Light added at the star in the yearly unWISE images (3.4 and 4.6 micron).
usage: python infrared_yearly.py CUTOUT_FOLDER    (needs numpy, astropy; writes infrared_yearly.csv and infrared_stamps.csv here)
CUTOUT_FOLDER holds one file per release (allwise, neo3 to neo7, neo11), saved as <release>.tgz from
  https://unwise.me/cutout_fits?version=<release>&ra=300.982564&dec=36.394195&size=150&bands=12&file_img_m=on&file_n_m=on&file_invvar_m=on
spitzer_stars.csv: stars of the GLIMPSE360 Archive (IRSA table glimpse360a) around the star, for the flux scale.
The releases are cumulative, so the images of one year are (N2*I2 - N1*I1)/(N2 - N1). Each year minus the mean of 2014-16.
Flux: a round Gaussian of the WISE width plus a constant, fitted within 3.3 pixels (9 arcsec), scaled to Spitzer on isolated stars.
Units: Vega nanomaggies, magnitude = 22.5 - 2.5 log10(flux)."""
import sys, io, gzip, tarfile, os, csv, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore')
RA, DE = 300.982563964494, 36.39419482366603
REL = ['allwise', 'neo3', 'neo4', 'neo5', 'neo6', 'neo7', 'neo11']
folder = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__)); spitzer = here + '/spitzer_stars.csv'
mad = lambda v: 1.4826*np.nanmedian(abs(v - np.nanmedian(v)))

def read(rel):
    out = {}
    with tarfile.open(f'{folder}/{rel}.tgz') as t:
        for m in t.getmembers():
            if '.fits' not in m.name: continue
            b = t.extractfile(m).read()
            if m.name.endswith('.gz'): b = gzip.decompress(b)
            h = fits.open(io.BytesIO(b))[0]; n = os.path.basename(m.name).split('-')
            out[(n[1], n[2], '-'.join(n[3:]).split('.')[0])] = (h.data.astype(float), h.header)
    return out
A = {r: read(r) for r in REL}
tiles = set.intersection(*[{k[0] for k in A[r]} for r in REL])
def edge(t):
    im, h = A['neo7'][(t, 'w1', 'img-m')]; x, y = WCS(h).all_world2pix(RA, DE, 0)
    return min(x, y, im.shape[1]-1-x, im.shape[0]-1-y)
tile = max(tiles, key=edge); im0, hd = A['neo7'][(tile, 'w1', 'img-m')]; w = WCS(hd)
x0, y0 = map(float, w.all_world2pix(RA, DE, 0)); H, W = im0.shape; Y, X = np.mgrid[:H, :W]
print('tile', tile, 'star at pixel', round(x0, 2), round(y0, 2))

def period(a, b, band):
    I2, N2 = A[b][(tile, band, 'img-m')][0], A[b][(tile, band, 'n-m')][0]
    if a is None: return I2, N2
    I1, N1 = A[a][(tile, band, 'img-m')][0], A[a][(tile, band, 'n-m')][0]; n = N2 - N1
    return np.where(n > 3, (N2*I2 - N1*I1)/np.maximum(n, 1), np.nan), n

def flux(I, x, y, sig, r=3.3):
    q = (X-x)**2 + (Y-y)**2; k = (q < r*r) & np.isfinite(I); p = np.exp(-q[k]/2/sig**2)/(2*np.pi*sig**2)
    return np.linalg.lstsq(np.c_[p, np.ones(k.sum())], I[k], rcond=None)[0][0]

S = [{k: float(r[k] or 'nan') for k in ('ra', 'dec', 'mag3_6', 'mag4_5')} for r in csv.DictReader(open(spitzer))]
sx, sy = w.all_world2pix([s['ra'] for s in S], [s['dec'] for s in S], 0)
PER = [('2010', None, 'allwise'), ('2017', 'neo3', 'neo4'), ('2018', 'neo4', 'neo5'), ('2019', 'neo5', 'neo6'), ('2020', 'neo6', 'neo7'), ('2021-24', 'neo7', 'neo11')]
NEIGH = [w.all_world2pix(RA + a/3600/np.cos(np.radians(DE)), DE + b/3600, 0) for a, b in ((10.2, -17.4), (17.2, 23.4))]   # bright neighbours, offsets east and north in arcsec
rows, stamps = [], []; xi, yi = int(round(x0)), int(round(y0)); half = 11
for band, col, fwhm in (('w1', 'mag3_6', 6.1), ('w2', 'mag4_5', 6.4)):
    m = np.array([s[col] for s in S]); f = np.where(np.isfinite(m), 10**(.4*(22.5-m)), 0); ref, nref = period('allwise', 'neo3', band)
    iso = []                                                    # isolated Spitzer stars, 10.5 to 14.2 mag
    for i in np.where((m > 10.5) & (m < 14.2))[0]:
        if not (12 < sx[i] < W-12 and 12 < sy[i] < H-12): continue
        d = np.hypot(sx-sx[i], sy-sy[i]); near = (d > .3) & (d < 4); mid = (d >= 4) & (d < 8); wide = (d >= 8) & (d < 18)
        if f[near].sum() < .2*f[i] and f[mid].max(initial=0) < 2*f[i] and f[wide].max(initial=0) < 25*f[i]: iso.append(i)
    sig = fwhm/2.355/2.75
    rat = np.array([flux(ref, sx[i], sy[i], sig)/f[i] for i in iso]); K = np.median(rat)
    print(band, 'isolated Spitzer stars', len(iso), 'scale', round(K, 3), 'scatter', round(mad(rat)/K, 3))
    rng = np.random.default_rng(7); bright = f > 10**(.4*(22.5-11)); empty = []
    while len(empty) < 300:                                     # places at least 6 pixels from stars brighter than 11 mag and 8 from the star
        x, y = rng.uniform(12, W-12), rng.uniform(12, H-12)
        if (np.hypot(sx[bright]-x, sy[bright]-y) > 6).all() and np.hypot(x-x0, y-y0) > 8: empty.append((x, y))
    for name, a, b in PER:
        I, n = period(a, b, band); g = np.median([flux(I, sx[i], sy[i], sig)/flux(ref, sx[i], sy[i], sig) for i in iso]); D = I/g - ref
        e = np.array([flux(D, x, y, sig) for x, y in empty])/K; v = flux(D, x0, y0, sig)/K - np.nanmedian(e)
        gr = np.arange(-2, 2.01, .1); pk = max((flux(D, x0+dx, y0+dy, sig), dx, dy) for dx in gr for dy in gr) if v > 5*mad(e) else (0, np.nan, np.nan)
        if name in ('2018', '2019'):                            # control: the same distance from the two bright neighbours, at other angles
            for bx, by in NEIGH:
                r0 = np.hypot(x0-bx, y0-by); t0 = np.arctan2(y0-by, x0-bx); ring = []
                for t in np.radians(np.arange(40, 321, 20)):
                    x, y = bx + r0*np.cos(t0+t), by + r0*np.sin(t0+t)
                    if min(np.hypot(x-p, y-q) for p, q in NEIGH) > 6: ring.append(flux(D, x, y, sig)/K - np.nanmedian(e))
                print(f'   {name} {band}: {len(ring)} places {r0*2.75:.1f} arcsec from a bright neighbour: {min(ring):+.0f} to {max(ring):+.0f}')
        chg = [flux(I, sx[i], sy[i], sig)/g/flux(ref, sx[i], sy[i], sig) for i in iso]
        rows.append((band, name, round(float(np.nanmedian(n))), round(g, 4), round(v), round(mad(e)), round(np.hypot(pk[1], pk[2])*2.75, 1) if v > 5*mad(e) else '', round(1.0857*mad(np.array(chg)), 3), len(iso)))
        print(*rows[-1])
        for j in range(-half, half+1):
            for i in range(-half, half+1): stamps.append((band, name, i, j, round(D[yi+j, xi+i]/K, 1)))
csv.writer(open(f'{here}/infrared_yearly.csv', 'w'), lineterminator='\n').writerows([('band', 'years', 'exposures', 'gain', 'added_flux', 'scatter_empty_places', 'offset_from_star_arcsec', 'comparison_scatter_mag', 'comparison_stars')] + rows)
csv.writer(open(f'{here}/infrared_stamps.csv', 'w'), lineterminator='\n').writerows([('band', 'years', 'dx_pix', 'dy_pix', 'difference')] + stamps)
print('star is at', round(x0-xi, 3), round(y0-yi, 3), 'pixel from the central pixel of the stamps; orientation: x grows to the', 'west' if hd.get('CD1_1', hd.get('CDELT1', -1)) < 0 else 'east')
