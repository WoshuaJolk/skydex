"""MACS J0553.4-3342 at redshift 2.58: do the public lens maps bring A and B, and the two end knots, to one spot in the
far galaxy? Where do they put further images, and how long are the delays?

python3 lens_check.py FOLDER     FOLDER holds six public files of RELICS (about 80 MB together), from
    https://archive.stsci.edu/hlsps/relics/macs0553m33/models/glafic/v2/  and  .../models/lenstool/ :
    hlsp_relics_model_model_macs0553m33_{glafic_v2,lenstool_v1}_{psi,x-arcsec-deflect,y-arcsec-deflect}.fits
Writes far_galaxy.csv, images.csv and delays.csv into the folder where it is started. Needs numpy, scipy and astropy.
Known answer: the page gives A and B 0.23 arcsec apart at redshift 2 and 0.11 at 3 for glafic v2, 0.7 to 0.9 for Lenstool v1.

Every place goes through the map's own sky projection first; angles, deflections and the potential are then
all read in the map's own pixels. Mixing in angles measured another way spoils the delays by days, because a
mismatch of only 0.001 arcseconds is multiplied by a deflection of 40 to 90 arcseconds.
The maps lie in the frame of RELICS's Hubble pictures. Webb's place + (-0.08 west, +0.33 north) is Hubble's place.
"""
import csv, os, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.integrate import quad
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import fsolve

CENTER = (88.36940, -33.70500)
COS = np.cos(np.radians(CENTER[1]))
ZL, LIGHT = .412, 299792.458                                            # redshift of the cluster; km/s
POINTS = {'A': (88.369421, -33.705040), 'B': (88.369265, -33.704526),
          'northern knot': (88.3692959, -33.7043710), 'southern knot': (88.3696681, -33.7057263)}
MIRROR = (-.677, -2.057)                                                # B's mirror place, from twin_check.py
FRAMES = {'as it is': (0, 0), 'moved': (-.08, .33)}


def distance(z):                                                        # Mpc along the line of sight; flat, H0 = 70, matter 0.3
    return LIGHT / 70 * quad(lambda u: 1 / np.sqrt(.3 * (1 + u) ** 3 + .7), 0, z)[0]


def sky(west, north):
    return CENTER[0] - west / 3600 / COS, CENTER[1] + north / 3600


class Map:
    def __init__(self, folder, model):
        name = lambda k: os.path.join(folder, f'hlsp_relics_model_model_macs0553m33_{model}_{k}.fits')
        self.w = WCS(fits.getheader(name('psi'))).celestial
        self.step = abs(self.w.pixel_scale_matrix[1, 1]) * 3600
        self.x0, self.y0 = (float(v) for v in self.w.all_world2pix(*CENTER, 0))
        n = int(13 / self.step); i, j = round(self.x0) - n, round(self.y0) - n
        gy, gx = ((np.arange(2 * n + 1) + k - c) * self.step for k, c in ((j, self.y0), (i, self.x0)))
        cut = lambda k: RectBivariateSpline(gy, gx, np.array(fits.getdata(name(k), memmap=True)[j:j + 2 * n + 1, i:i + 2 * n + 1], float))
        self.psi, self.ax, self.ay = cut('psi'), cut('x-arcsec-deflect'), cut('y-arcsec-deflect')

    def place(self, ra, dec):                                           # arcseconds from CENTER in the map's own pixels
        px, py = self.w.all_world2pix(ra, dec, 0); return np.array([(float(px) - self.x0) * self.step, (float(py) - self.y0) * self.step])

    def back(self, q):                                                  # and back to arcseconds on the sky
        ra, dec = self.w.all_pix2world(q[0] / self.step + self.x0, q[1] / self.step + self.y0, 0)
        return -(float(ra) - CENTER[0]) * 3600 * COS, (float(dec) - CENTER[1]) * 3600


class Lens:
    def __init__(self, m, move, z):
        self.m, self.move = m, move
        self.f = 1 - distance(ZL) / distance(z)                         # the maps are for a source at infinity
        self.days = distance(ZL) * distance(z) / (distance(z) - distance(ZL)) * 3.0856775814913673e19 / LIGHT / 86400 / 206264.806 ** 2

    def source(self, q):
        y, x = q[1] + self.move[1], q[0] + self.move[0]
        return np.array([q[0] - self.f * float(self.m.ax.ev(y, x)), q[1] - self.f * float(self.m.ay.ev(y, x))])

    def magnification(self, q, h=.03):
        return 1 / np.linalg.det([(self.source((q[0] + h, q[1])) - self.source((q[0] - h, q[1]))) / 2 / h, (self.source((q[0], q[1] + h)) - self.source((q[0], q[1] - h))) / 2 / h])

    def delay(self, p, q):                                              # days by which light at p comes before light at q
        b = (self.source(p) + self.source(q)) / 2
        t = lambda r: ((np.asarray(r) - b) ** 2).sum() / 2 - self.f * float(self.m.psi.ev(r[1] + self.move[1], r[0] + self.move[0]))
        return self.days * (t(q) - t(p))

    def images(self, p):                                                # every image of the source behind p on the arc
        b, out = self.source(p), []
        for u in np.arange(-4.5, 4.6, .45):
            for v in np.arange(-6.5, 6.6, .45):
                q, _, ok, _ = fsolve(lambda r: self.source(r) - b, (u, v), full_output=True)
                if ok == 1 and np.hypot(*(self.source(q) - b)) < 1e-6 and np.hypot(*q) < 7 and all(np.hypot(*(q - o)) > .05 for o in out): out.append(q)
        return sorted(out, key=lambda q: np.hypot(*(q - p)))


apart, images, delays = [], [], []
for model in ('glafic_v2', 'lenstool_v1'):
    m = Map(sys.argv[1], model); at = {k: m.place(*v) for k, v in POINTS.items()}; mirror = m.place(*sky(*MIRROR))
    for frame, move in FRAMES.items():
        for z in (2.0, 2.5, 2.58, 2.65, 3.0, 3.25):
            lens = Lens(m, move, z); found = {}; far = {k: lens.source(p) for k, p in at.items()}
            apart.append((model, frame, z, f"{np.hypot(*(far['A'] - far['B'])):.2f}", f"{np.hypot(*(far['northern knot'] - far['southern knot'])):.2f}"))
            if z not in (2.5, 2.58, 2.65): continue
            for k, p in at.items():
                found[k] = lens.images(p)
                for q in found[k]: images.append((model, frame, z, k, *(f'{v:.2f}' for v in m.back(q)), f'{lens.magnification(q):.1f}'))
            pairs = [('A', 'B', at['A'], at['B']), ('B', "B's mirror place", at['B'], mirror), ('northern knot', 'southern knot', at['northern knot'], at['southern knot'])]
            pairs += [('B', "B's second image in this map", at['B'], q) for q in found['B'][1:]]
            for a, b, p, q in pairs: delays.append((model, frame, z, a, b, *(f'{v:.2f}' for v in m.back(q)), f'{lens.delay(p, q):.1f}'))
for name, head, rows in (('far_galaxy.csv', ['lens_map', 'frame', 'source_redshift', 'A_to_B_arcsec', 'end_knots_arcsec'], apart),
                         ('images.csv', ['lens_map', 'frame', 'source_redshift', 'point', 'image_west_arcsec', 'image_north_arcsec', 'magnification'], images),
                         ('delays.csv', ['lens_map', 'frame', 'source_redshift', 'first', 'second', 'second_west_arcsec', 'second_north_arcsec', 'days_first_before_second'], delays)):
    with open(name, 'w', newline='') as f: q = csv.writer(f); q.writerow(head); q.writerows(rows)
    print(name); [print('  ', *r) for r in rows]
