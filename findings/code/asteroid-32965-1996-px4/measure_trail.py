"""Width of the asteroid's trail in the KiDS i-band image of 23 May 2019 against stars trailed by computer in the same way (needs the images; shows the method behind trail_profile.csv).
usage: measure_trail.py I_2019.fits I_2017.fits trail_stars.csv
Images: cut-outs of KiDS field KIDS_206.6_-3.5 (ESO archive), 2520 pixels wide, 0.2 arcsec per pixel, centred so that the asteroid is near pixel (1592, 1324). STARS.csv: trail_stars.csv, x, y and peak (in units of the sky noise) of 40 clean single stars.
The picture of 2017 (asteroid not there) is subtracted to remove the galaxy beside the trail."""
import sys, numpy as np, pandas as pd
from astropy.io import fits
from scipy.ndimage import map_coordinates, shift
from scipy.optimize import least_squares
def load(f): d = fits.open(f)[0].data.astype(float); return d - np.nanmedian(d)
d, old = load(sys.argv[1]), load(sys.argv[2]); noise = 1.4826 * np.nanmedian(np.abs(d)); d, old = d / noise, old / noise; stars = pd.read_csv(sys.argv[3])
# start and end of the trail in each of the five exposures (pixels), from the ephemeris
seg = np.array([[1574.92, 1320.51, 1580.86, 1321.74], [1581.99, 1321.97, 1587.94, 1323.20], [1589.04, 1323.43, 1595.00, 1324.66], [1596.10, 1324.89, 1602.04, 1326.12], [1603.14, 1326.34, 1609.08, 1327.58]])
u0 = seg[0, :2]; e = seg[-1, 2:] - u0; e /= np.hypot(*e); n = np.array([-e[1], e[0]]); v = np.arange(-30, 30.01, .25)
def profile(img, o, a=0, b=20): U, V = np.meshgrid(np.arange(a, b, .25), v); return map_coordinates(img, [o[1] + U * e[1] + V * n[1], o[0] + U * e[0] + V * n[0]], order=3).mean(1)
def width(p, centre=False):
    k = np.abs(v) < 9; m = lambda q: q[0] * (1 + ((v - q[1]) / q[2])**2)**-q[3] + q[4]
    r = least_squares(lambda q: (m(q) - p)[k], [p.max(), 0, 2.2, 2.5, 0], bounds=([0, -5, .5, 1.1, -50], [1e6, 5, 10, 15, 50])).x; return r[1] if centre else r[2] * 2 * np.sqrt(2**(1 / r[3]) - 1) * .2
ALL, PART = (0, 34.75), (0, 20)   # the whole trail, and its first 20 of 35 pixels, the end away from the galaxy (used for the page and for trail_profile.csv)
W, P = [], []
for s in stars.itertuples():
    xi, yi = int(round(s.x)), int(round(s.y)); H = 75; c = d[yi - H:yi + H + 1, xi - H:xi + H + 1]; out = np.zeros_like(c)
    for g in seg:
        for t in (np.arange(8) + .5) / 8: out += shift(c, (g[1] + (g[3] - g[1]) * t - u0[1], g[0] + (g[2] - g[0]) * t - u0[0]), order=3, mode='nearest')
    o = (H + s.x - xi, H + s.y - yi); W.append([width(profile(out / 40, o, *k)) for k in (PART, ALL)])
    if s.peak > 400: q = profile(out / 40, o, *PART); P.append(q / q.max())   # the brighter stars, for the profile
W = np.array(W); A = [width(profile(d - old, u0, *k)) for k in (PART, ALL)]
for i, k in enumerate(('first 20 pixels', 'whole trail')): print('%s: width across the motion: asteroid %.3f arcsec, %d stars trailed alike %.3f +- %.3f' % (k, A[i], len(W), np.median(W[:, i]), W[:, i].std()))
q = profile(d - old, u0 + width(profile(d - old, u0, *PART), centre=True) * n, *PART)   # centred on the trail
P = np.array(P); k = np.abs(v) <= 20; lo, hi = np.percentile(P, [16, 84], axis=0); print(len(P), 'stars in the profile')
pd.DataFrame(dict(across_arcsec=(v * .2).round(2), asteroid=(q / q.max()).round(5), trailed_stars=np.median(P, 0).round(5), stars_low=lo.round(5), stars_high=hi.round(5)))[k].to_csv('trail_profile.csv', index=False)
