#!/usr/bin/env python3
"""Re-measure the quasar J0355-1330 (Gaia DR4 5111150037318929280) from public data (a few minutes).

1. Gaia DR4 mean BP/RP spectrum (LSDB copy at data.lsdb.io), calibrated with GaiaXPy -> gaia_spectrum.csv
2. Every SPHEREx level-2 image at the position (IRSA public bucket, byte ranges only): brightness of the
   quasar and of a nearby star, by point-source fit and by circular aperture     -> spherex_photometry.csv
3. Redshift from the H-alpha line, checks on the nearby star, luminosity            -> printed
4. Legacy Survey DR10: is there extra light around the point source? Compared with 60 stars of similar flux.
Needs: numpy, scipy, pandas, astropy, astropy-healpix, pyarrow, requests, gaiaxpy.   Usage: python3 reproduce.py [output folder]
"""
import csv, io, os, sys, time, types, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests
import pyarrow.parquet as pq
from astropy.io import fits
from astropy.wcs import WCS
from astropy.cosmology import FlatLambdaCDM
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import shift
from scipy.optimize import curve_fit
from scipy.special import erf

warnings.filterwarnings("ignore")
SID, RA, DEC = 5111150037318929280, 58.98268, -13.50921
STAR = (58.97330, -13.50605)                                      # comparison star, 35 arcsec away, W1 = 11.88
NEIGHBOURS = [STAR, (58.98242, -13.51305), (58.97830, -13.50591)]  # AllWISE sources fitted together with the quasar
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
S3 = "https://nasa-irsa-spherex.s3.amazonaws.com/"
HATS = "https://data.lsdb.io/hats/"
MJY = (6.15 / 206265) ** 2 * 1e9                                  # MJy/sr per 6.15 arcsec pixel -> mJy
BAD = sum(1 << b for b in (1, 2, 6, 7, 9, 10, 11, 14, 17))        # SPHEREx flag bits that spoil a pixel
S = requests.Session()
S.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=32))


def get(url, **kw):
    for k in range(6):
        try:
            r = S.get(url, timeout=60, **kw)
            if r.status_code in (200, 206):
                return r
        except requests.RequestException:
            pass
        time.sleep(1 + 2 * k)
    raise IOError(url)


def rng(url, a, n):
    return get(url, headers={"Range": f"bytes={a}-{a + n - 1}"}).content


class Remote(io.RawIOBase):
    """Read-only file over HTTP byte ranges."""
    def __init__(self, url):
        self.u, self.p, self.n = url, 0, int(S.head(url, timeout=60).headers["Content-Length"])
    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.p
    def seek(self, o, w=0):
        self.p = o if w == 0 else self.p + o if w == 1 else self.n + o
        return self.p
    def read(self, k=-1):
        k = self.n - self.p if k is None or k < 0 else min(k, self.n - self.p)
        d = rng(self.u, self.p, k) if k > 0 else b""
        self.p += k
        return d


# ---------------------------------------------------------------- 1. Gaia
def gaia_spectrum():
    name = "gaia_dr4_xp_continuous_mean_spectrum"
    parts = pd.read_csv(io.StringIO(get(f"{HATS}{name}/{name}/partition_info.csv").text))
    o, p = next((o, p) for o, p in parts[["Norder", "Npix"]].values if (SID >> 35) >> (2 * (12 - o)) == p)
    f = pq.ParquetFile(Remote(f"{HATS}{name}/{name}/dataset/Norder={o}/Dir={p // 10000 * 10000}/Npix={p}.parquet"))
    j = f.schema_arrow.names.index("source_id")
    for g in range(f.num_row_groups):
        s = f.metadata.row_group(g).column(j).statistics
        if s.min <= SID <= s.max:
            t = f.read_row_group(g).to_pandas()
            t = t[t.source_id == SID]
            if len(t):
                break
    for m in ("hdfs", "hdfs.ext", "hdfs.ext.avro"):                # Hadoop reader imported by GaiaXPy, not used here
        sys.modules.setdefault(m, types.ModuleType(m))
    sys.modules["hdfs"].InsecureClient = sys.modules["hdfs.ext.avro"].AvroReader = object
    from gaiaxpy import calibrate
    cols = [c for c in t.columns if c.startswith(("bp_", "rp_"))] + ["source_id"]
    t = t[cols].reset_index(drop=True)
    if "bp_coefficient_correlations" not in t:                     # correlations live in a separate table; only the flux is used
        t["bp_coefficient_correlations"] = [np.zeros(len(c) * (len(c) - 1) // 2) for c in t.bp_coefficients]
        t["rp_coefficient_correlations"] = [np.zeros(len(c) * (len(c) - 1) // 2) for c in t.rp_coefficients]
    for b in ("bp", "rp"):
        t[b + "_n_parameters"] = t[b + "_n_relevant_bases"] = [len(c) for c in t[b + "_coefficients"]]
    s, x = calibrate(t, release="dr4", save_file=False, truncation=False)
    f_lam = np.asarray(s.flux.iloc[0], float) * 100                # W/m2/nm -> erg/s/cm2/Angstrom
    mjy = f_lam * (x * 10) ** 2 / 2.99792458e18 * 1e26
    d = pd.DataFrame(dict(wavelength_um=x / 1000, flux_mjy=mjy))
    d[(x >= 400) & (x <= 985)].round(5).to_csv(f"{OUT}/gaia_spectrum.csv", index=False)
    return d


# ---------------------------------------------------------------- 2. SPHEREx
def header(b, o=0):
    for i in range(o, len(b) - 79, 80):
        if b[i:i + 80].rstrip() == b"END":
            e = o + ((i - o) // 2880 + 1) * 2880
            return fits.Header.fromstring(b[o:e]), e
    return None, None


def size(h):
    if h["NAXIS"] == 0:
        return 0
    n = abs(h["BITPIX"]) // 8 * int(np.prod([h[f"NAXIS{i + 1}"] for i in range(h["NAXIS"])])) + h.get("PCOUNT", 0)
    return (n + 2879) // 2880 * 2880


WAVE = {}


def wavelength(url, pos, det, x, y):
    if det not in WAVE:
        while True:
            b = rng(url, pos, 14400)
            h, e = header(b)
            if h.get("EXTNAME") == "WCS-WAVE":
                t = fits.open(io.BytesIO(rng(url, 0, 2880) + b[:e] + rng(url, pos + e, size(h))))[1].data[0]
                X, Y = np.ravel(t["X"]).astype(float), np.ravel(t["Y"]).astype(float)
                V = np.array(t["VALUES"], float).reshape(len(Y), len(X), 2)
                WAVE[det] = RegularGridInterpolator((Y, X), V, bounds_error=False, fill_value=None)
                break
            pos += e + size(h)
    return WAVE[det]((y + 1, x + 1))


def measure(url, R=8):
    b = rng(url, 0, 34560)
    h0, a = header(b)
    h, d0 = header(b, a)
    nx, ny, N, w = h["NAXIS1"], h["NAXIS2"], 2 * R + 1, WCS(h)
    det, out = int(url.split("_spx")[0][-1]), {}
    for who, first in (("quasar", (RA, DEC)), ("star", STAR)):
        pos = [first] + [p for p in NEIGHBOURS + [(RA, DEC)] if p != first]
        c = np.array(w.all_world2pix([p[0] for p in pos], [p[1] for p in pos], 0)).T
        x0, y0 = int(round(c[0][0])) - R, int(round(c[0][1])) - R
        if x0 < 0 or y0 < 0 or x0 + N > nx or y0 + N > ny:
            return None
        plane = lambda q: np.frombuffer(rng(url, q + y0 * nx * 4, N * nx * 4), ">f4").reshape(N, nx)[:, x0:x0 + N].astype(float)
        D = plane(d0)
        # flag plane: tile-compressed, one tile per row
        fl0 = d0 + size(h)
        fb = rng(url, fl0, 34560)
        hf, fd = header(fb)
        rows = np.frombuffer(rng(url, fl0 + fd + y0 * 8, N * 8), ">i4").reshape(N, 2)
        lo, hi = rows[:, 1].min(), (rows[:, 0] + rows[:, 1]).max()
        heap = rng(url, fl0 + fd + hf["NAXIS1"] * hf["NAXIS2"] + lo, int(hi - lo))
        hh = hf.copy()
        hh["NAXIS2"] = hh["ZNAXIS2"] = N
        hh["PCOUNT"] = len(heap)
        r2 = rows.copy()
        r2[:, 1] -= lo
        bb = h0.tostring().encode() + hh.tostring().encode() + r2.astype(">i4").tobytes() + heap
        F = np.asarray(fits.open(io.BytesIO(bb + b"\0" * (-len(bb) % 2880)))[1].data).astype("i8")[:, x0:x0 + N]
        vh = fl0 + fd + size(hf)
        hv, vd = header(rng(url, vh, 14400))
        V = plane(vh + vd)
        lam, bw = wavelength(url, vh + vd + size(hv), det, *c[0])
        cc = c - [x0, y0]
        Y, X = np.indices(D.shape)
        s = np.sqrt(max((h["PSF_FWHM"] / 2.355 / 6.15) ** 2 - 1 / 12, .05)) * np.sqrt(2)
        psf = lambda p: .25 * (erf((X - p[0] + .5) / s) - erf((X - p[0] - .5) / s)) * (erf((Y - p[1] + .5) / s) - erf((Y - p[1] - .5) / s))
        r = np.hypot(X - cc[0][0], Y - cc[0][1])
        ok = np.isfinite(D) & (V > 0) & ((F & BAD) == 0) & (r < R - 1.5)
        if ok.sum() < 50 or ok[r < 1.6].sum() < 5:
            return None
        A = np.array([psf(p)[ok] for p in cc] + [np.ones(ok.sum())]).T
        v = V[ok] + (.04 * np.clip(D[ok] - np.median(D[ok]), 0, None)) ** 2
        Q = A / np.sqrt(v)[:, None]
        I = np.linalg.pinv(Q.T @ Q)
        p = I @ Q.T @ (D[ok] / np.sqrt(v))
        bg = np.nanmedian(D[(r > 4) & (r < 7.5)])
        ap = np.nansum(np.clip(2.5 - r, 0, 1) * (D - bg))
        out.update({f"{who}_mjy": p[0] * MJY, f"{who}_err": I[0, 0] ** .5 * MJY, f"{who}_aperture_mjy": ap * MJY})
        if who == "quasar":
            out.update(mjd=h.get("MJD-AVG", h0.get("MJD-AVG")), wavelength_um=float(lam), channel_width_um=float(bw))
    return out


def spherex():
    t = get("https://irsa.ipac.caltech.edu/SIA", params=dict(COLLECTION="spherex_dr1", POS=f"circle {RA} {DEC} 0.003", RESPONSEFORMAT="CSV", MAXREC=5000)).text
    urls = sorted({S3 + v.split("/spherex/")[1] for r in list(csv.reader(io.StringIO(t)))[1:] for v in r if v.startswith("https://irsa")})
    def one(u):
        try:
            return measure(u)
        except Exception as e:
            return dict(error=repr(e)[:100])
    with ThreadPoolExecutor(12) as ex:
        R = [r for r in ex.map(one, urls) if r]
    bad = [r for r in R if "error" in r]
    D = pd.DataFrame([r for r in R if "error" not in r])
    print(f"SPHEREx: {len(urls)} images, {len(D)} usable, {len(bad)} read errors")
    D["survey_pass"] = np.where(D.mjd > D.mjd.min() + 90, 2, 1)
    first = ["mjd", "survey_pass", "wavelength_um", "channel_width_um"]
    D = D[first + [c for c in D if c not in first]].sort_values("wavelength_um")
    D.round(5).to_csv(f"{OUT}/spherex_photometry.csv", index=False)
    return D


# ---------------------------------------------------------------- 3. line and luminosity
def line(D, G):
    print("\nH-alpha line: brightness on the line (1.83-1.87 um) relative to the surroundings")
    on = D.wavelength_um.between(1.83, 1.87)
    off = D.wavelength_um.between(1.60, 1.77) | D.wavelength_um.between(1.90, 2.12)
    for c in ("quasar_mjy", "quasar_aperture_mjy", "star_mjy", "star_aperture_mjy"):
        m = D[off][c].median()
        sd = 1.4826 * (D[off][c] - m).abs().median()
        v = D[on][c]
        print(f"  {c:20s} on {np.round(v.values, 2)}  off {m:.2f} +- {sd:.2f}  ratio {v.median() / m:.2f}  excess {(v.median() - m) / sd:.1f} sigma")
    def model(X, c0, c1, a, z):
        x, bw = X
        mu, s = .65646 * (1 + z), np.hypot(.65646 * (1 + z) * 3000 / 2.998e5, bw / 2.355)
        return c0 + c1 * (x - 1.85) + a * np.exp(-.5 * ((x - mu) / s) ** 2)
    for n, k in (("pass 1", D.survey_pass == 1), ("pass 2", D.survey_pass == 2), ("both", D.survey_pass > 0)):
        d = D[k & D.wavelength_um.between(1.6, 2.12)]
        e = np.hypot(d.quasar_err, .05 * d.quasar_mjy)
        X = (d.wavelength_um.values, d.channel_width_um.values)
        best = min((curve_fit(model, X, d.quasar_mjy, (.9, 0, 1.5, z0), sigma=e, absolute_sigma=True, maxfev=20000) for z0 in (1.77, 1.80, 1.83)),
                   key=lambda r: (((d.quasar_mjy - model(X, *r[0])) / e) ** 2).sum())
        chi = (((d.quasar_mjy - model(X, *best[0])) / e) ** 2).sum()
        q = np.polyfit(d.wavelength_um, d.quasar_mjy, 1, w=1 / e)
        chi0 = (((d.quasar_mjy - np.polyval(q, d.wavelength_um)) / e) ** 2).sum()
        print(f"  {n}: z = {best[0][3]:.3f} +- {best[1][3, 3] ** .5:.3f} (fit only), height {best[0][2]:.2f} mJy, chi-squared drops by {chi0 - chi:.0f}, {len(d)} images")
    z = best[0][3]
    dl = FlatLambdaCDM(70, .3).luminosity_distance(z).to("cm").value
    x, f = G.wavelength_um.values, G.flux_mjy.values
    L = lambda w, s: np.log10(4 * np.pi * dl ** 2 * s * 1e-26 * 2.998e14 / w)
    f31 = np.interp(.310 * (1 + z), x, f)
    f51 = D[D.wavelength_um.between(.505 * (1 + z), .515 * (1 + z))].quasar_mjy.median()
    a, b = L(.31 * (1 + z), f31), L(.51 * (1 + z), f51)
    print(f"\nLuminosity, no dust correction, no lensing correction (H0 = 70, Om = 0.3): log lambda*L = {a:.2f} at 3100 A, {b:.2f} at 5100 A")
    print(f"  total, with standard factors 5.15 and 9.26: log L = {a + np.log10(5.15):.2f} and {b + np.log10(9.26):.2f}; factor uncertainty about 0.2 dex")
    lo, hi = (x > .70) & (x < .74), (x > .79) & (x < .81)
    print(f"Gaia spectrum: mean {f[lo].mean():.3f} mJy at 0.70-0.74 um, {f[hi].mean():.3f} mJy at 0.79-0.81 um")


# ---------------------------------------------------------------- 4. extra light around the point source?
def surroundings():
    path = "legacysurvey_dr10.1/legacysurvey"
    from astropy_healpix import HEALPix
    import astropy.units as u
    h = int(HEALPix(2 ** 14, order="nested").lonlat_to_healpix(RA * u.deg, DEC * u.deg))
    parts = pd.read_csv(io.StringIO(get(f"{HATS}{path}/partition_info.csv").text))
    o, p = next((o, p) for o, p in parts[["Norder", "Npix"]].values if h >> (2 * (14 - o)) == p)
    f = pq.ParquetFile(Remote(f"{HATS}{path}/dataset/Norder={o}/Dir={p // 10000 * 10000}/Npix={p}.parquet"))
    cols = ["RA", "DEC", "TYPE", "SHAPE_R"] + ["FLUX_" + b for b in "GRIZ"]
    T = pd.concat([f.read_row_group(g, columns=cols).to_pandas() for g in range(f.num_row_groups)], ignore_index=True)
    x, y, psf = T.RA.values * np.cos(np.radians(DEC)), T.DEC.values, T.TYPE.astype(str).str.contains("PSF").values
    ext = ~T.TYPE.astype(str).str.contains("PSF|DUP").values
    x0, y0 = RA * np.cos(np.radians(DEC)), DEC
    me = np.hypot(x - x0, y - y0) * 3600
    print("\nLegacy Survey DR10 catalogue within 2 arcsec:")
    for i in np.where(me < 2)[0]:
        print(f"  {me[i]:.2f} arcsec  type {str(T.TYPE[i])[:5]}  radius {T.SHAPE_R[i]:.2f}  flux g r i z = " + " ".join(f"{T['FLUX_' + b][i]:.2f}" for b in "GRIZ"))
    st = np.where(psf & (T.FLUX_Z > 150) & (T.FLUX_Z < 400) & (me > 1))[0]
    n = sum(((np.hypot(x - x[i], y - y[i]) * 3600 < 1.5) & ext & (T.FLUX_Z.values > 1)).any() for i in st)
    print(f"  the same kind of companion (extended, within 1.5 arcsec) at {n} of {len(st)} stars of similar brightness")
    Y, X = np.indices((61, 61))
    r = np.hypot(X - 30, Y - 30) * .262
    def cut(ra, de, b):
        try:
            a = get("https://www.legacysurvey.org/viewer/cutout.fits", params=dict(ra=ra, dec=de, layer="ls-dr10", pixscale=.262, size=61, bands=b)).content
            a = np.squeeze(fits.getdata(io.BytesIO(a))).astype(float)
            a = a - np.median(a[(r > 6) & (r < 7.8)])
            w = np.clip(a, 0, None) * (r < 1.5)
            a = shift(a, (30 - (w * Y).sum() / w.sum(), 30 - (w * X).sum() / w.sum()), order=3)
            return a / a[r < 2.5].sum()
        except Exception:
            return None
    print("  light at 1.2-3 arcsec relative to the median of 60 isolated stars, percent of the source:")
    for b in "griz":
        F = T["FLUX_" + b.upper()].values
        f0 = F[np.argmin(me)]
        s = [i for i in np.where(psf & (F > .6 * f0) & (F < 1.8 * f0) & (np.hypot(x - x0, y - y0) < .35) & (me > 1))[0]
             if (np.hypot(x - x[i], y - y[i])[F > .03 * F[i]] * 3600 < 7).sum() == 1]
        s = sorted(s, key=lambda i: me[i])[:60]
        with ThreadPoolExecutor(8) as ex:
            A = np.array([a for a in ex.map(lambda i: cut(T.RA[i], T.DEC[i], b), s) if a is not None])
        P, k = np.median(A, 0), (r >= 1.2) & (r < 3)
        v, m = np.array([(a - P)[k].sum() * 100 for a in A]), (cut(RA, DEC, b) - P)[k].sum() * 100
        print(f"    {b}: quasar {m:+.1f}, stars {np.median(v):+.1f} +- {1.4826 * np.median(abs(v - np.median(v))):.1f}; {(v >= m).sum()} of {len(v)} stars have at least as much")


if __name__ == "__main__":
    G = gaia_spectrum()
    D = spherex()
    line(D, G)
    surroundings()
