#!/usr/bin/env python3
"""Re-measure the motion of the objects in catalog.csv from public WISE images.

    python3 measure_motions.py                 all of them (about 15 MB and a minute or two each)
    python3 measure_motions.py J0335+3655      only this one

Needs numpy, scipy, astropy and requests. Prints the result beside the value in catalog.csv.

Method: take the time-resolved unWISE W2 images (one every half year, 2010 to 2024). Model them as
a fixed sky (one mean image for each scan direction, with small changes of level, scale, position and
sharpness allowed in each image) plus one point source that moves in a straight line at constant
brightness. Nothing about the object's colour is assumed. This is a shorter version of the search
(no star subtraction, no sharper images added), so its numbers differ a little. For objects with images
from VISTA or the Dark Energy Camera the catalog gives the motion from all telescopes together (column motion_from).
"""
import csv, os, sys, time
import numpy as np, requests
from scipy.optimize import least_squares, nnls
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import SkyCoord, get_sun, GeocentricTrueEcliptic
import astropy.units as u

URL = "https://portal.nersc.gov/project/cosmo/temp/ameisner/neo11/e{e:03d}/{d}/{t}/unwise-{t}-w{b}-img-m.fits"
HERE = os.path.dirname(os.path.abspath(__file__))
PIX, H, T0 = 2.75, 20, 2018.0            # arcsec per pixel, half width of the cutout, reference date
# point source shape (sum of three round Gaussians): peak values and widths in pixels
SHAPE = {1: ((0.18946, -0.05320, 0.01139), (1.01788, 1.29556, 2.08234)),
         2: ((0.00673, 0.11524, 0.00458), (0.47604, 1.04031, 2.58987))}
S = requests.Session()


def get(url, a, b):
    for k in range(6):
        try:
            r = S.get(url, headers={"Range": f"bytes={a}-{b}"}, timeout=60)
            if r.status_code == 404:
                return None
            if r.status_code == 206 and len(r.content) == b - a + 1:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 + 3 * k)
    sys.exit("download failed: " + url)


def load(band, tile, RA0, DE0):
    """cutouts, dates, scan direction, sky-to-pixel map"""
    im, t, g, w = [], [], [], None
    for e in range(40):
        url = URL.format(e=e, b=band, t=tile, d=tile[:3])
        raw = get(url, 0, 8639)
        if raw is None:
            if e > 23:
                break
            continue
        n = next(k for k in range(80, len(raw), 80) if raw[k:k + 8] == b"END     ") // 2880 * 2880 + 2880
        hd = fits.Header.fromstring(raw[:n].decode("ascii"))
        if w is None:
            w = WCS(hd)
            x, y = w.all_world2pix(RA0, DE0, 0)
            X0, Y0 = int(round(float(x))) - H, int(round(float(y))) - H
        nx = hd["NAXIS1"]
        a = n + Y0 * nx * 4
        px = np.frombuffer(get(url, a, a + (2 * H + 1) * nx * 4 - 1), ">f4").reshape(2 * H + 1, nx)
        if (px[:, X0:X0 + 2 * H + 1] == 0).mean() > 0.2:
            continue                     # the object lies outside the sky covered in this visit
        mjd = (hd["MJDMIN"] + hd["MJDMAX"]) / 2
        sun = get_sun(Time(mjd, format="mjd")).transform_to(GeocentricTrueEcliptic()).lon.rad
        lon = SkyCoord(RA0 * u.deg, DE0 * u.deg).transform_to(GeocentricTrueEcliptic()).lon.rad
        im.append(px[:, X0:X0 + 2 * H + 1].astype(float)); t.append(2000 + (mjd - 51544.5) / 365.25); g.append(np.sin(lon - sun) > 0)
    sky = lambda r, d: np.array(w.all_world2pix(r, d, 0)) - (X0, Y0)
    sky.back = lambda x, y: [float(q) for q in w.all_pix2world(x + X0, y + Y0, 0)]
    return np.array(im), np.array(t), np.array(g, int), sky


yy, xx = np.mgrid[:2 * H + 1, :2 * H + 1]


def shape(x, y, band):
    r2 = (xx - x) ** 2 + (yy - y) ** 2
    return sum(a * np.exp(-r2 / 2 / s ** 2) for a, s in zip(*SHAPE[band]))


def demean(c, g):
    out = np.empty_like(c)
    for k in np.unique(g):
        out[g == k] = c[g == k] - c[g == k].mean(0)
    return out


class Fit:
    def __init__(self, band, data, p0, keep=None):
        im, t, g, sky = data; self.p0 = p0
        k = np.ones(len(t), bool) if keep is None else keep
        im, t, g = im[k], t[k], g[k]
        self.band, self.t, self.g, self.sky = band, t, g, sky
        # small changes in each image: smooth background (free), scale (about 1 per cent), position (about
        # 0.04 pixel) and sharpness (about 0.06 pixel squared); the extra rows at the end hold those sizes
        u_, v_ = (xx.ravel() - H) / H, (yy.ravel() - H) / H
        R = np.array([im[g == j].mean(0) if (g == j).any() else im.mean(0) for j in (0, 1)])
        r = demean(im, g); self.r, self.sw, self.Q = [], [], []
        for e in range(len(t)):
            m = R[g[e]]; lift = np.maximum(m - np.percentile(m, 20), 0); dy, dx = np.gradient(m)
            dxx = np.roll(m, -1, 1) - 2 * m + np.roll(m, 1, 1); dyy = np.roll(m, -1, 0) - 2 * m + np.roll(m, 1, 0); dxy = np.gradient(dx, axis=0)
            B = np.stack([1e3 * q for q in (np.ones(m.size), u_, v_, u_ ** 2, u_ * v_, v_ ** 2)] + [0.01 * lift.ravel()] + [0.04 * q.ravel() for q in (dx, dy)] + [0.06 * q.ravel() for q in (dxx, dyy, dxy)], 1)
            use = (np.hypot(xx - H, yy - H) <= 14) & (m < 8000)
            s = 1.4826 * np.median(abs(r[e] - np.median(r[e])))
            for _ in range(2):
                sw = use / np.sqrt(s ** 2 + (0.02 * lift) ** 2)
                Q = np.linalg.qr(np.vstack([B * sw.ravel()[:, None], np.eye(12)]))[0]
                q = np.append(r[e].ravel() * sw.ravel(), np.zeros(12)); q = q - Q @ (Q.T @ q)
                s *= max(1.4826 * np.median(abs(q[:-12][use.ravel()])), 0.3)
            self.sw.append(sw.ravel()); self.Q.append(Q); self.r.append(q)
        self.n = sum(len(q) for q in self.r)

    def start(self):
        return self.p0

    @staticmethod
    def place(p, y):
        return p[0] + p[2] * (y - T0), p[1] + p[3] * (y - T0)

    def model(self, p, shift=None):
        """a unit source on the track p, treated exactly like the data"""
        c = []
        for e, y in enumerate(self.t):
            x, z = self.place(p, y)
            if shift is not None and shift[0][e]:
                x, z = x + shift[1], z + shift[2]
            c.append(shape(x, z, self.band))
        c = demean(np.array(c), self.g); o = []
        for e in range(len(c)):
            q = np.append(c[e].ravel() * self.sw[e], np.zeros(12)); o.append(q - self.Q[e] @ (self.Q[e].T @ q))
        return np.array(o)

    def flux(self, M):
        r = np.array(self.r); i = (M * M).sum(); return (M * r).sum() / i, i ** -0.5

    def track(self):
        r = np.array(self.r)

        def f(p):
            M = self.model(p); return (r - self.flux(M)[0] * M).ravel()
        b = min((least_squares(f, np.array([x0 + dx, y0 + dy, mx, my]), x_scale=[.1, .1, .02, .02], diff_step=1e-4)
                 for x0, y0, mx, my in [self.start()] for dx, dy in ((0, 0), (0.4, 0), (-0.4, 0))), key=lambda z: z.cost)
        p = b.x; M = self.model(p); F, e = self.flux(M); red = ((r - F * M)[:, self.core(p)] ** 2).mean()
        err = np.sqrt(np.diag(np.linalg.inv(b.jac.T @ b.jac)) * max(red, 1))
        return p, err, F, e * max(red, 1) ** .5, (r ** 2).sum() - 2 * b.cost, red

    def core(self, p):
        """pixels that the object crosses"""
        m = np.max([shape(*self.place(p, y), self.band) for y in self.t], 0); return np.append((m > 0.15 * m.max()).ravel(), np.zeros(12, bool))


if __name__ == "__main__":
    for q in csv.DictReader(open(os.path.join(HERE, "catalog.csv"))):
        if len(sys.argv) > 1 and not any(a in (q["name"], q["short_name"]) for a in sys.argv[1:]):
            continue
        ra, de, pe, pn = (float(q[k]) for k in ("ra_2018", "dec_2018", "motion_east_mas_yr", "motion_north_mas_yr"))
        data = load(2, q["wise_tile"], ra, de); x, y = data[3](ra, de); p0 = (x, y, -pe / 1e3 / PIX, pn / 1e3 / PIX)
        a = Fit(2, data, p0); p, e, F, eF, gain, red = a.track(); k = np.arange(len(a.t)) % 4 < 2
        print(f"{q['short_name']}  {len(a.t)} images, {a.t.min():.1f} to {a.t.max():.1f}")
        print(f"   motion east {-p[2] * PIX * 1e3:+.0f} +- {e[2] * PIX * 1e3:.0f}, north {p[3] * PIX * 1e3:+.0f} +- {e[3] * PIX * 1e3:.0f} mas/yr   (catalog {pe:+.0f}, {pn:+.0f})")
        print(f"   W2 {22.5 - 2.5 * np.log10(max(F, 1e-3)):.2f}   (catalog {q['W2']})   chi-square gain {gain:.0f}, reduced chi-square {red:.2f}")
        for nm, kk in (("half A", k), ("half B", ~k)):
            h = Fit(2, data, p0, keep=kk); z, ez, f, ef, gg, _ = h.track()
            print(f"   {nm}: east {-z[2] * PIX * 1e3:+.0f} +- {ez[2] * PIX * 1e3:.0f}, north {z[3] * PIX * 1e3:+.0f} +- {ez[3] * PIX * 1e3:.0f}, gain {gg:.0f}", flush=True)
