#!/usr/bin/env python3
"""Re-measure the moving object WISEU J081601.54-194048.8 from public WISE images.

Needs numpy, scipy, astropy and requests. Downloads about 20 MB, takes a few minutes, and writes
motion_check.csv in the current directory.

Method: for each band take the time-resolved unWISE images (one every half year, 2010 to 2024).
Model them as a fixed sky (one mean image for each scan direction, with small changes of level,
scale and position allowed in each image) plus one point source that moves in a straight line at
constant brightness. The known Gaia motion of the bright star beside the object is removed first.
Nothing about the object's colour is assumed. This is a shorter version of the analysis in the entry
(no fit of the zero point of each image to Gaia, no parallax), so its numbers differ a little.
"""
import csv, io, sys, time
import numpy as np, requests
from scipy.optimize import least_squares, nnls
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import SkyCoord, get_sun, GeocentricTrueEcliptic
import astropy.units as u

URL = "https://portal.nersc.gov/project/cosmo/temp/ameisner/neo11/e{e:03d}/123/1232m197/unwise-1232m197-w{b}-img-m.fits"
RA0, DE0 = 124.00645, -19.68024          # place of the object at 2018.0
START = (0.2, -0.7)                      # rough motion to start from, arcsec a year (east, north)
STAR = (124.0034436, -19.6772696, -1.005, 2.818)   # Gaia DR3 5707543183088207104: place in 2016, motion in mas a year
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


def load(band):
    """cutouts, dates, scan direction, sky-to-pixel map"""
    im, t, g, w = [], [], [], None
    for e in range(40):
        url = URL.format(e=e, b=band)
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
        print(f"  W{band} image {len(t):2d}: {t[-1]:.2f}", flush=True)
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
    def __init__(self, band, keep=None, track=None):
        im, t, g, sky = DATA[band]
        k = np.ones(len(t), bool) if keep is None else keep
        im, t, g = im[k], t[k], g[k]
        self.band, self.t, self.g, self.sky = band, t, g, sky
        # take out the star's own small motion
        ra, de, pr, pd = STAR
        at = lambda y: sky(ra + pr / 3.6e6 * (y - 2016) / np.cos(np.radians(de)), de + pd / 3.6e6 * (y - 2016))
        st = np.array([shape(*at(y), band) for y in t])
        mv = np.array([shape(*self.place(track or self.start(), y), band) for y in t])
        near = np.hypot(xx - at(2016)[0], yy - at(2016)[1]) < 5
        A = np.stack([st.mean(0)[near], mv.mean(0)[near], np.ones(near.sum()), -np.ones(near.sum())], 1)
        f = nnls(A, im.mean(0)[near])[0]
        im = im - f[0] * (st - st.mean(0))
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
        x, y = DATA[self.band][3](RA0, DE0)
        return x, y, -START[0] / PIX, START[1] / PIX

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


DATA = {}
if __name__ == "__main__":
    for b in (2, 1):
        DATA[b] = load(b)
    a = Fit(2); p = a.track()[0]; a = Fit(2, track=tuple(p)); p, e, F, eF, gain, red = a.track()
    E, N, eE, eN = -p[2] * PIX, p[3] * PIX, e[2] * PIX, e[3] * PIX
    print(f"\nW2 images {len(a.t)}, {a.t.min():.1f} to {a.t.max():.1f}")
    print("place at 2018.0: RA %.6f  Dec %.6f" % tuple(a.sky.back(p[0], p[1])))
    print(f"motion  east {E:+.3f} +- {eE:.3f}   north {N:+.3f} +- {eN:.3f} arcsec a year   total {np.hypot(E, N):.3f}")
    print(f"W2 = {22.5 - 2.5 * np.log10(F):.2f} (Vega), flux {F:.0f} +- {eF:.0f}; chi-square gain over an empty sky {gain:.0f}; reduced chi-square {red:.2f}")
    b1 = Fit(1, track=tuple(p)); dx, dy = b1.sky(RA0, DE0) - a.sky(RA0, DE0); M1 = b1.model((p[0] + dx, p[1] + dy, p[2], p[3]))
    F1, e1 = b1.flux(M1); r1 = ((np.array(b1.r) - F1 * M1)[:, b1.core(p)] ** 2).mean(); e1 *= max(r1, 1) ** .5; top = max(F1, 0) + 2 * e1
    print(f"W1 flux at the same moving place {F1:.0f} +- {e1:.0f}; W1 - W2 > {-2.5 * np.log10(top / F):.1f} (2 sigma)")
    k = np.arange(len(a.t)) % 4 < 2
    for nm, kk in (("half A", k), ("half B", ~k)):
        h = Fit(2, keep=kk, track=tuple(p)); q, eq, f, ef, gg, _ = h.track()
        print(f"{nm}: east {-q[2] * PIX:+.3f} +- {eq[2] * PIX:.3f}  north {q[3] * PIX:+.3f} +- {eq[3] * PIX:.3f}  flux {f:.0f} +- {ef:.0f}  gain {gg:.0f}")
    # position in each calendar year, with the brightness held fixed
    x0, y0 = p[:2]; rows = []; r = np.array(a.r)
    for yr in np.unique(np.floor(a.t)):
        s = np.floor(a.t) == yr; f = lambda q: ((r - F * a.model(p, (s, q[0], q[1]))) / max(red, 1) ** .5).ravel()
        z = least_squares(f, [0., 0.], diff_step=1e-3, x_scale=.1); c = np.sqrt(np.diag(np.linalg.inv(z.jac.T @ z.jac))); tm = a.t[s].mean(); X, Y = a.place(p, tm)
        rows.append([round(tm, 3), int(s.sum()), round(-(X + z.x[0] - x0) * PIX, 3), round((Y + z.x[1] - y0) * PIX, 3), round(c[0] * PIX, 3), round(c[1] * PIX, 3)])
    with open("motion_check.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow("year n_images east_arcsec north_arcsec err_east err_north".split()); w.writerows(rows)
    print("\n  year   images   east    north  (arcsec from the 2018.0 place)")
    for q in rows:
        print(f"{q[0]:8.2f} {q[1]:5d} {q[2]:+9.2f} {q[3]:+8.2f}  +- {q[4]:.2f}, {q[5]:.2f}")
