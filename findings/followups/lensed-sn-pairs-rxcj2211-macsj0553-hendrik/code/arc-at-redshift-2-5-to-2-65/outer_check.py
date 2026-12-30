"""The lens model glafic v2, scaled to redshift 2.58, puts B's second image 3.9 to 4.5 arcsec south-east of the arc's middle, beyond the southern end knot (images.csv).
Is there a point in F322W2 on 31 October 2024 that was gone in 2025? Plain difference: 2024 minus the sum of four filters of 2025 that fits best.
usage: python3 outer_check.py     writes outer_check.csv where it is started; arc_distance.py must lie beside it; reads about 30 MB
Needs curl, numpy, scipy, astropy."""
import csv
import numpy as np
from scipy.ndimage import map_coordinates
import arc_distance as a
C = (88.36940, -33.70500)
g = np.arange(-5.4, 5.401, .03); X, Y = np.meshgrid(g, g)                       # arcsec west, north
SHIFT = {'f277w': (.025, .024), 'f300m': (.035, .022), 'f356w': (.029, .017), 'f410m': (.067, .019)}   # from small sources nearby, offsets.csv


def grid(P, west=0, north=0):
    d, w, s = P; x, y = w.all_world2pix(C[0] - (X + west) / 3600 / a.CD, C[1] + (Y + north) / 3600, 0)
    return map_coordinates(d, [y, x], order=1) * (.03 / s) ** 2


new = grid(a.piece('f322w2_2024_wide', a.S3 + 'jw05594/L3/t/o055/jw05594-o055_t057_nircam_clear-f322w2_i2d.fits', True, 6.5))
old = [grid(a.piece(b + '_2025_wide', a.S3 + f'jw06882/L3/t/o023/jw06882-o023_t023_nircam_clear-{b}_i2d.fits', True, 6.5), *v) for b, v in SHIFT.items()]
fit = (np.hypot(X, Y) < 4) & (np.hypot(X + .06, Y + .14) > .3) & (np.hypot(X - .40, Y - 1.71) > .3)
k = np.linalg.lstsq(np.array([o[fit] for o in old] + [np.ones(fit.sum())]).T, new[fit], rcond=None)[0]
R = new - sum(c * o for c, o in zip(k, old)) - k[-1]


def brightest(x, y, free):
    best = -9
    for i in np.arange(-free, free + .01, .03):
        for j in np.arange(-free, free + .01, .03):
            r = np.hypot(X - x - i, Y - y - j); c = r < .1; best = max(best, R[c].sum() - np.median(R[(r > .18) & (r < .3)]) * c.sum())
    return best


f = 117 / brightest(.40, 1.71, .12)                                               # B has 117 nJy
rows = [(n, x, y, round(brightest(x, y, r) * f, 1)) for n, x, y, r in (
    ('A', -.06, -.14, .12), ('B', .40, 1.71, .12), ("B's mirror place", -.68, -2.06, .3), ('southern end knot', -.80, -2.61, .15),
    ("glafic v2 at 2.58, map as it is", -1.15, -3.74, .4), ("glafic v2 at 2.58, map moved to Webb's frame", -1.32, -4.34, .4), ('empty sky', 1.6, -2.5, .4), ('empty sky', 2.2, -3.5, .4))]
with open('outer_check.csv', 'w', newline='') as h:
    w = csv.writer(h); w.writerow(['place', 'west_arcsec', 'north_arcsec', 'brightest_point_nJy']); w.writerows(rows)
for r in rows:
    print(*r)
