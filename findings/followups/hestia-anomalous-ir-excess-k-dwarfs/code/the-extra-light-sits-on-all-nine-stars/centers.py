"""centers.py [FOLDER] : where does the extra light at 12 micrometers sit? Reads stars.csv and pictures.csv, writes centers.csv (and chart.csv for the nine). Needs numpy and scipy, takes a few seconds.

1. The star's own light: its brightness at 3.4 micrometers and the color of plain stars in the same picture give its share at 12 micrometers.
2. That share is taken off at the star's place (Gaia's, moved to 2010, plus the shift of the picture), and a round bell curve is fitted to what is left.
3. The error (in one direction) has two parts: how far the ground pulls a light of this strength (the same light set at 16 places around the star), and the scatter of the ordinary stars that gave the shift.
"on the star": less than 0.6 arcseconds away with an error of at most 0.25. "beside": more than 0.6 arcseconds and more than three errors. Else "can't tell".
4. farthest: the largest true distance that would still look as close as measured in 5 of 100 cases. Where the measured distance is smaller than the error lets one expect, we give what a middling measurement would allow."""
import csv, os, sys
import numpy as np
from scipy.optimize import brentq, least_squares
from scipy.stats import ncx2
SHARP1, SHARP3, RADIUS = 6.1 * 1.1, 6.5 * 1.1, 6       # width of a point of light at 3.4 and 12 micrometers (arcseconds), radius of the fit (pixels)

def fit(im, x, y, width, fixed=None, radius=9):
    "round bell curve of fixed width on a flat ground; fixed: a light (height, x, y) to take off first. Gives height, x, y, ground and their errors"
    Y, X = np.mgrid[:im.shape[0], :im.shape[1]]; r = np.hypot(X - x, Y - y); ring = np.isfinite(im) & (r > 10) & (r < 19); ground = np.median(im[ring]); sd = 1.4826 * np.median(abs(im[ring] - ground))
    s = width / 2.3548; m = np.isfinite(im) & (r < radius); G = lambda p: p[0] * np.exp(-((X[m] - p[1]) ** 2 + (Y[m] - p[2]) ** 2) / 2 / s ** 2); z = im[m] - ground - (G(fixed) if fixed is not None else 0)
    p = least_squares(lambda p: (G(p) + p[3] - z) / sd, [max(z.max(), sd), x, y, 0], bounds=([0, x - 6, y - 6, -np.inf], [np.inf, x + 6, y + 6, np.inf])); return p.x, np.sqrt(np.diag(np.linalg.pinv(p.jac.T @ p.jac) * 4))
def pull(im, x, y, px, height):
    "error from the ground: the same light at 16 places 20 pixels away"
    Y, X = np.mgrid[:im.shape[0], :im.shape[1]]; w = SHARP3 / px; R = []
    for t in np.arange(16) * np.pi / 8:
        a, b = x + 20 * np.cos(t), y + 20 * np.sin(t)
        try: q, _ = fit(im + height * np.exp(-((X - a) ** 2 + (Y - b) ** 2) / 2 / (w / 2.3548) ** 2), a, b, w, radius=RADIUS); R.append(np.hypot(q[1] - a, q[2] - b) * px)
        except Exception: R.append(9.)
    return float(np.median(R)) / 1.1774
def extra(im, x, y, px, magnitude, color, zero, shift, scatter):
    "place of the extra light to the east and north of the star, its error, its strength in errors, the star's own share"
    x, y = x + shift[0] / px, y + shift[1] / px; w = SHARP3 / px; q, _ = fit(im, x, y, w, radius=RADIUS); own = 10 ** (-.4 * (magnitude - color - zero)) / (2 * np.pi * (w / 2.3548) ** 2)
    share = min(own / q[0], .95) if q[0] > 0 else .95; k, e = fit(im, x, y, w, fixed=[q[0] * share, x, y], radius=RADIUS)
    return -(k[1] - x) * px, (k[2] - y) * px, float(np.hypot(pull(im, x, y, px, k[0]), scatter)), float(k[0] / e[0]), float(share)
def word(distance, error): return 'on the star' if distance < .6 and error <= .25 else 'beside' if distance > .6 and distance > 3 * error else "can't tell"
def farthest(distance, error):
    d = max(distance, 1.1774 * error); return float(brentq(lambda D: ncx2.cdf((d / error) ** 2, 2, (D / error) ** 2) - .05, 1e-6, d + 6 * error))

if __name__ == '__main__':
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)); I = {}
    for r in csv.reader(open(os.path.join(folder, 'pictures.csv'))):
        if r[0] != 'name': I.setdefault(r[0], []).append([float(v) for v in r[2:]])
    out = csv.writer(open(os.path.join(folder, 'centers.csv'), 'w', newline=''), lineterminator='\n'); out.writerow('name,east_arcsec,north_arcsec,distance_arcsec,error_arcsec,farthest_arcsec,strength_in_errors,star_share_at_12um,answer'.split(',')); chart = []
    for r in csv.DictReader(open(os.path.join(folder, 'stars.csv'))):
        f = lambda k: float(r[k]); e, n, err, strength, share = extra(np.array(I[r['name']]), f('x'), f('y'), f('arcsec_per_pixel'), f('magnitude_3_4um_in_picture'), f('color_of_plain_stars'), f('zero_point'), (f('shift_x_arcsec'), f('shift_y_arcsec')), f('shift_scatter_arcsec'))
        d = float(np.hypot(e, n)); out.writerow([r['name'], '%.4f' % e, '%.4f' % n, '%.4f' % d, '%.4f' % err, '%.4f' % farthest(d, err), '%.1f' % strength, '%.2f' % share, word(d, err)])
        chart.append([r['name'], '%.2f' % d, '%.2f' % err, '%.2f' % farthest(d, err)])
    stars = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stars-list.csv'); own = {}
    for r in csv.DictReader(open(stars)): own[r['name']] = -2.5 * np.log10(10 ** (-.4 * float(r['w3'])) - 10 ** (-.4 * (float(r['w1']) - .05)))        # magnitude of the extra light; plain stars are 0.05 brighter there than at 3.4 micrometers
    if all(c[0] in own for c in chart):
        w = csv.writer(open(os.path.join(folder, 'chart.csv'), 'w', newline=''), lineterminator='\n'); w.writerow(['magnitude_of_extra_light', 'distance', 'error', 'farthest', 'could_hide', 'star']); w.writerows(sorted(['%.2f' % own[c[0]], *c[1:], '2.00', c[0]] for c in chart))
