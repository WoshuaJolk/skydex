"""TESS full-frame images -> tess.csv: the light of the star alone, in bins of 30 minutes.
python tess_photometry.py CUTOUT_FOLDER NEIGHBOURS.csv
CUTOUT_FOLDER holds s<sector>.npz, cut from the public cubes (17 x 17 pixels round the star: pix[row, column, time] in e/s, c0 and r0 = column and row of the first pixel,
TSTART, TSTOP, BARYCORR, DQUALITY). They are 160 MB and not attached. NEIGHBOURS.csv: Gaia DR4 stars within 200 arcsec (ra, dec, phot_g_mean_mag, bp_rp; the star itself first).
Per sector: (1) the median picture is fitted with all Gaia stars (one image shape, a shift, one flux scale, a sloping background); (2) in every frame the star's image, the
neighbours' picture and a sloping background are fitted together; (3) the star's flux is divided by the light expected from its Gaia brightness and colour, 239 e/s."""
import sys, glob, re, numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.special import erf
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
from tess_stars2px import tess_stars2px_function_entry as t2p
D, NB = sys.argv[1:3]; N = pd.read_csv(NB); ra, de = N.ra.values, N.dec.values; col = N.bp_rp.fillna(1.1).values
T = N.phot_g_mean_mag.values - .00522555*col**3 + .0891337*col**2 - .633923*col + .0324473   # Stassun et al. 2019
F = 10**(-.4*(T - 20.44)); print('star: T %.2f, %.0f e/s' % (T[0], F[0]))
a, d = np.radians(ra[0]), np.radians(de[0]); star = np.array([np.cos(d)*np.cos(a), np.cos(d)*np.sin(a), np.sin(d)])
yy, xx = np.mgrid[0:17, 0:17].astype(float); X, Y = xx - 8, yy - 8; box = (abs(X) <= 5) & (abs(Y) <= 5); near = (abs(X) <= 3) & (abs(Y) <= 3)
def g(x, y, s): h = lambda z: .5*(erf((z + .5)/s/2**.5) - erf((z - .5)/s/2**.5)); return h(xx - x)*h(yy - y)
def image(p, x, y): return (1 - p[1])*g(x, y, p[0]) + p[1]*g(x, y, p[0] + p[2])
rows = []
for f in sorted(glob.glob(D + '/s*.npz'), key=lambda q: int(re.search(r's(\d+)\.npz', q)[1])):
    s = int(re.search(r's(\d+)\.npz', f)[1]); z = np.load(f); t0 = (z['TSTART'] + z['TSTOP'])/2; ex = float(np.median(z['TSTOP'] - z['TSTART'])); pix = z['pix'].astype(float)
    ok = (z['DQUALITY'] == 0) & (t0 > 0) & np.isfinite(pix).all((0, 1)) & (pix[8, 8] != 0); pix = pix[:, :, ok]; t0 = t0[ok]; bc = z['BARYCORR'][ok]
    e = get_body_barycentric('earth', Time(t0 - bc + 2457000, format='jd', scale='tdb'), ephemeris='builtin').xyz.to_value('AU'); t = t0 - bc + star@e*499.004784/86400 + 2457000   # time at the Sun's barycentre for the star, not the detector centre
    dark = np.argsort(np.median(pix, 2).ravel())[:60]; med = np.median(pix, 2); bg = np.median(pix.reshape(289, -1)[dark] - med.ravel()[dark][:, None], 0)
    k = (bg < 30) & (bg - np.median(bg) < 6*1.4826*np.median(abs(bg - np.median(bg))) + 8); pix = pix[:, :, k]; t = t[k]; bg = bg[k]; med = np.median(pix - bg, 2)
    q = t2p(np.arange(len(ra)), ra, de, trySector=s); pos = {int(i): (c - int(z['c0']), r - int(z['r0'])) for i, c, r in zip(q[0], q[6], q[7])}; I = [i for i in pos if -4 < pos[i][0] < 21 and -4 < pos[i][1] < 21]
    def scene(p, only=None): return sum(F[i]*image(p[2:], pos[i][0] + p[0], pos[i][1] + p[1]) for i in I if only is None or (i == 0) == only)
    def fit(p, full=False):
        A = np.c_[scene(p)[box], np.ones(box.sum()), X[box], Y[box]]; w = 1/np.hypot(20, .05*(med[box] - med.min())); c = np.linalg.lstsq(A*w[:, None], med[box]*w, rcond=None)[0]; return c if full else (med[box] - A@c)*w
    b = min((least_squares(fit, [dx, 0, .6, .15, 1.], bounds=([-2, -1, .3, 0, .4], [2, 1, 1.5, .6, 3]), loss='soft_l1') for dx in (-1, 0, 1)), key=lambda r: r.cost); p = b.x; zp = fit(p, True)[0]
    me = image(p[2:], pos[0][0] + p[0], pos[0][1] + p[1]); A = np.c_[me[near], scene(p, False)[near]/100, np.ones(near.sum()), X[near], Y[near]]; y = np.linalg.lstsq(A, pix[near] - bg, rcond=None)[0][0]/(zp*F[0])
    n = max(1, int(round(.0208/ex))); u = np.arange(len(t)) if n == 1 else np.floor((t - t[0])/(n*ex) + 1e-6).astype(int); r = y - pd.Series(y).rolling(max(5, int(.5/ex)), center=True, min_periods=3).median().values; good = abs(r) < 5*1.4826*np.median(abs(r))
    B = pd.DataFrame(dict(u=u, t=t, y=y))[good].groupby('u').agg(t=('t', 'mean'), y=('y', 'mean'), n=('t', 'size')); B = B[B.n >= .7*n]
    rows += [(s, round(v.t, 6), round(v.y, 5), int(v.n), round(n*ex*86400)) for v in B.itertuples()]
    print(f'sector {s}: {len(t)} frames of {ex*86400:.0f} s, shift {p[0]:+.2f} {p[1]:+.2f} pixel, width {p[2]:.2f}, flux scale {zp:.3f}, star in the median picture {np.median(y[good]):.3f} of the expected light, {len(B)} bins', flush=True)
pd.DataFrame(rows, columns=['sector', 'bjd_tdb', 'flux_of_expected', 'frames', 'exposure_s']).to_csv('tess.csv', index=False, lineterminator='\n')
