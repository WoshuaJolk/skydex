"""two_spots.py : is any 12-micrometer light left at Fresh_022 and Fresh_185 once the bright neighbor is taken into account? Reads stars.csv, pictures.csv and spot-shapes.csv, writes at-12.csv. Needs numpy and scipy, a few seconds.
The camera's real spot shape (spot-shapes.csv: the middle of 24 ordinary stars of the same picture) is set at the star's place and at the neighbor's and both are fitted together.
The same is done with 19 other places as far from the neighbor as the star is. No limit was fixed before."""
import csv, os
import numpy as np
from scipy.ndimage import shift
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); START = {'Fresh_022': (11.3, 5.8), 'Fresh_185': (10.0, 13.3)}; I, S = {}, {}        # START: neighbor east and north of the star, arcseconds
for n, T in (('pictures.csv', I), ('spot-shapes.csv', S)):
    for r in csv.reader(open(os.path.join(HERE, n))):
        if r[0] in START: T.setdefault(r[0], []).append([float(v) for v in r[2:]])
out = csv.writer(open(os.path.join(HERE, 'at-12.csv'), 'w', newline=''), lineterminator='\n'); out.writerow('name,neighbor,neighbor_east,neighbor_north,at_the_star,other_places_middle,other_places_scatter,other_places_highest'.split(','))
for r in csv.DictReader(open(os.path.join(HERE, 'stars.csv'))):
    n = r['name']
    if n not in START: continue
    im, shape, px = np.array(I[n]), np.array(S[n]), float(r['arcsec_per_pixel']); x, y = float(r['x']) + float(r['shift_x_arcsec']) / px, float(r['y']) + float(r['shift_y_arcsec']) / px
    Y, X = np.mgrid[:61, :61]; d = np.hypot(X - x, Y - y) * px; ring = (d > 30) & (d < 41); ground = np.median(im[ring]); sd = 1.4826 * np.median(abs(im[ring] - ground)); gx, gy = x - START[n][0] / px, y + START[n][1] / px
    at = lambda a, b: shift(shape, (b - 30, a - 30), order=3, mode='constant')
    def fit(a, b):
        m = (np.hypot(X - gx, Y - gy) * px < 16) | (np.hypot(X - a, Y - b) * px < 8); one = at(a, b)[m]
        return least_squares(lambda p: (p[0] * one + p[1] * at(p[2], p[3])[m] + p[4] - (im[m] - ground)) / sd, [sd, 20 * sd, gx, gy, 0]).x
    p = fit(x, y); far, t = np.hypot(gx - x, gy - y), np.arctan2(y - gy, x - gx); o = np.array([fit(gx + far * np.cos(t + k * np.pi / 10), gy + far * np.sin(t + k * np.pi / 10))[0] for k in range(1, 20)])
    out.writerow([n] + ['%.2f' % v for v in (p[1], -(p[2] - x) * px, (p[3] - y) * px, p[0], np.median(o), 1.48 * np.median(abs(o - np.median(o))), o.max())])
