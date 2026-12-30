#!/usr/bin/env python3
"""Re-measure Rubin diaObject 171361125746606105 from public data (about one minute).

1. Rubin fluxes from the public Fink LSST API -> light_curve.csv, decline rate, power-law ages
2. Euclid DR1 VIS mosaic (public AWS bucket, byte ranges only) -> is the source at the position a star or a galaxy?
3. Absolute magnitudes for a range of redshifts -> luminosity.csv
Needs: numpy, scipy, astropy, requests.   Usage: python3 reproduce.py [output folder]
"""
import csv, os, re, sys, time
import numpy as np, requests
from astropy.cosmology import Planck18
from astropy.io import fits
from astropy.wcs import WCS
from concurrent.futures import ThreadPoolExecutor
from scipy import ndimage as nd
from scipy.optimize import least_squares

OBJ, RA, DEC = "171361125746606105", 63.93664, -42.12297
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
API = "https://api.lsst.fink-portal.org/api/v1/"
S3 = "https://nasa-irsa-euclid-dr1.s3.amazonaws.com/"
TILE = 102027650


def get(url, **kw):
    for k in range(5):
        try:
            r = requests.get(url, timeout=60, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if k == 4:
                raise
            time.sleep(1 + 2 * k)


def light_curve():
    pts = {}
    for end in ("sources", "fp"):          # forced photometry replaces the alert flux where it exists
        r = requests.post(API + end, json={"diaObjectId": OBJ}, timeout=60)
        r.raise_for_status()
        for x in r.json():
            pts[(round(x["r:midpointMjdTai"], 4), x["r:band"])] = (x["r:psfFlux"], x["r:psfFluxErr"])
    rows = [(t, b, f, e) for (t, b), (f, e) in sorted(pts.items())]
    t0 = rows[0][0]
    for t, b, f, e in rows:
        print(f"MJD {t:.4f} {b} {f:7.1f} +- {e:5.1f} nJy  {31.4 - 2.5 * np.log10(f):.2f} mag")
    i = [r for r in rows if r[1] == "i"]
    t, F, E = (np.array([r[k] for r in i], float) for k in (0, 2, 3))

    def chi2(m):
        a = (F * m / E**2).sum() / (m * m / E**2).sum()
        return (((F - a * m) / E) ** 2).sum()
    g = np.arange(0, .4, .001)
    c = np.array([chi2(10 ** (-.4 * k * (t - t[0]))) for k in g])
    ok = g[c < c.min() + 1]
    print(f"i-band decline {g[c.argmin()]:.3f} mag/day (68%: {ok.min():.3f}-{ok.max():.3f}), chi2 {c.min():.2f} for {len(t) - 2} dof")
    k, m = g[c.argmin()], 10 ** (-.4 * g[c.argmin()] * (t - t[0]))
    mfit = 31.4 - 2.5 * np.log10((F * m / E**2).sum() / (m * m / E**2).sum())
    with open(f"{OUT}/light_curve.csv", "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow("mjd_tai,band,flux_njy,flux_err_njy,days,mag_ab,mag_err,fit_mag".split(","))
        for tt, b, f, e in rows:
            w.writerow([tt, b, round(f, 1), round(e, 1), round(tt - t0, 3), round(31.4 - 2.5 * np.log10(f), 3), round(1.0857 * e / f, 3),
                        round(mfit + k * (tt - t0), 3) if b == "i" else ""])
    for p in (1.0, 1.2, 1.5, 2.2):
        d = np.arange(.1, 60, .05)
        c = np.array([chi2((t - t[0] + k) ** -p) for k in d])
        print(f"  power law t^-{p}: age at first detection {d[c.argmin()]:.1f} d, chi2 {c.min():.2f}")
    return 31.4 - 2.5 * np.log10(F[0])


def luminosity(m0):
    with open(f"{OUT}/luminosity.csv", "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow("redshift,abs_mag_first_detection,abs_mag_host,rest_wavelength_nm".split(","))
        for z in (.1, .2, .3, .5, .7, .96, 1.17, 1.4, 1.64, 2., 2.68):
            k = -Planck18.distmod(z).value + 2.5 * np.log10(1 + z)
            w.writerow([z, round(m0 + k, 2), round(24.5 + k, 2), round(754 / (1 + z))])
            print(f"z {z}: M = {m0 + k:.2f} at first detection, host {24.5 + k:.1f}")


def vis_cutout(h):
    x = get(S3, params={"list-type": "2", "prefix": f"dr1/MER/{TILE}/"}).text
    while "BGSUB-MOSAIC-VIS" not in x:
        tok = re.search("<NextContinuationToken>(.*?)<", x)[1]
        x = get(S3, params={"list-type": "2", "prefix": f"dr1/MER/{TILE}/", "continuation-token": tok}).text
    key = [k for k in re.findall("<Key>(.*?)</Key>", x) if "BGSUB-MOSAIC-VIS" in k and k.endswith(".fits")][0]

    def rng(a, b):
        return get(S3 + key, headers={"Range": f"bytes={a}-{b}"}).content
    raw = rng(0, 28799)
    n = (raw.find(b"END" + b" " * 77) // 2880 + 1) * 2880
    H = fits.Header.fromstring(raw[:n].decode("latin1"))
    w = WCS(H).celestial
    px, py = (int(round(float(v))) for v in w.world_to_pixel_values(RA, DEC))
    nx, bp, m = H["NAXIS1"], abs(H["BITPIX"]) // 8, 2 * h + 1

    def rows(r):
        a, b = r
        d = rng(n + ((py - h + a) * nx + px - h) * bp, n + ((py - h + b - 1) * nx + px + h + 1) * bp - 1)
        d += b"\0" * ((nx - m) * bp)
        return np.frombuffer(d, ">f4" if bp == 4 else ">f8").reshape(b - a, nx)[:, :m]
    step = 60
    with ThreadPoolExecutor(8) as ex:
        A = np.concatenate(list(ex.map(rows, [(a, min(m, a + step)) for a in range(0, m, step)])))
    return A.astype(float), H["MAGZERO"]


def shape(h=700):
    A, zp = vis_cutout(h)
    A = np.nan_to_num(A - np.nanmedian(A[A != 0]))
    s = 1.48 * np.median(abs(A))
    yy, xx = np.mgrid[-10:11, -10:11]
    st = lambda x, y: A[y - 10:y + 11, x - 10:x + 11]
    ap = lambda S, dx, dy, r: S[np.hypot(xx - dx, yy - dy) < r].sum()

    def cen(S):
        dx = dy = 0.
        for _ in range(20):
            g = np.exp(-((xx - dx) ** 2 + (yy - dy) ** 2) / 4.5) * S
            if g.sum() <= 0:
                break
            a, b = dx + 1.4 * ((g * xx).sum() / g.sum() - dx), dy + 1.4 * ((g * yy).sum() / g.sum() - dy)
            if np.hypot(a, b) > 4:
                break
            dx, dy = a, b
        return dx, dy
    lab, n = nd.label(nd.gaussian_filter(A, 1) > 3 * s)
    K = []
    for y, x in nd.maximum_position(A, lab, range(1, n + 1)):
        if min(x, y) > 15 and max(x, y) < 2 * h - 15:
            S = st(x, y); d = cen(S); F = ap(S, *d, 6)
            if F > 0 and 18.5 < zp - 2.5 * np.log10(F) < 22.5:
                K.append((ap(S, *d, 2) / F, x, y, *d, F))
    top = np.percentile([k[0] for k in K], 97)
    stars = [k for k in K if k[0] > top - .06]
    P = sum(nd.shift(st(k[1], k[2]) / k[5], (-k[4], -k[3]), order=3) for k in stars) / len(stars)
    S = st(h, h); d = cen(S); F = ap(S, *d, 6); conc = ap(S, *d, 2) / F
    print(f"Euclid VIS {zp - 2.5 * np.log10(F):.2f} mag in 0.6 arcsec; light within 0.2 arcsec: {conc:.2f}; {len(stars)} stars: {ap(P, 0, 0, 2) / ap(P, 0, 0, 6):.2f}")
    rng, C = np.random.default_rng(2), []
    while len(C) < 1500:
        x, y = rng.integers(20, 2 * h - 20, 2)
        if lab[y - 10:y + 11, x - 10:x + 11].any():
            continue
        T = st(x, y) + F * nd.shift(P, rng.uniform(-.5, .5, 2), order=3); e = cen(T)
        C.append(ap(T, *e, 2) / ap(T, *e, 6))
    print(f"artificial stars of the same brightness: median {np.median(C):.2f}, lowest {min(C):.2f}, as extended as the source: {sum(c <= conc for c in C)} of {len(C)}")
    M, Q, u = np.hypot(xx, yy) < 8, P / P.sum(), (np.arange(84) - 41.5) / 4
    X, Y = np.meshgrid(u, u)

    def gal(p):
        a, b = (X - p[1]) * np.cos(p[5]) + (Y - p[2]) * np.sin(p[5]), -(X - p[1]) * np.sin(p[5]) + (Y - p[2]) * np.cos(p[5])
        g = np.exp(-1.678 * np.sqrt(a * a + (b / p[4]) ** 2) / p[3]).reshape(21, 4, 21, 4).mean((1, 3))
        return p[0] * nd.convolve(g / g.sum(), Q, mode="constant")
    r1 = least_squares(lambda p: ((S - p[0] * nd.shift(Q, (p[2], p[1]), order=3)) / s)[M], [F, *d])
    r2 = min((least_squares(lambda p: ((S - gal(p)) / s)[M], [F, *d, r, .7, a], x_scale=[F, 1, 1, 1, 1, 1],
              bounds=([0, -4, -4, .05, .1, -4], [1e4, 4, 4, 12, 1, 8])) for r in (1, 3) for a in (0, .8, 1.6, 2.4)), key=lambda r: r.cost)
    print(f"chi2 point source {2 * r1.cost:.0f}, exponential disc {2 * r2.cost:.0f} ({M.sum()} pixels); half-light radius {r2.x[3] / 10:.2f} arcsec, axis ratio {r2.x[4]:.2f}")


if __name__ == "__main__":
    luminosity(light_curve())
    shape()
