"""Forced PSF photometry of one sky position (plus its catalogued neighbours) on SPHEREx DR1 level-2 spectral images.

Each SPHEREx exposure images the sky through a linear variable filter, so every exposure gives the flux of the target at
one wavelength (set by where it lands on the detector).  For every exposure we fetch a small cutout from IRSA, subtract the
zodiacal model, and solve a weighted linear least-squares problem: constant background + one effective-PSF profile per
source at its catalogue position (target position propagated with its proper motion to the exposure date).  The ePSF and
the wavelength lookup table are those delivered in the same FITS file.

usage: spherex_photometry.py NAME RA DEC PMRA PMDEC [N_EXPOSURES]   (degrees, arcsec/yr, epoch 2010.5)
"""
import io, re, sys, time, numpy as np, pandas as pd, requests
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.wcs import WCS
from scipy.interpolate import RectBivariateSpline

S = requests.Session()

SRC_BIT = 1 << 21          # SOURCE flag: not a defect
PIX_SR = 2.3504431e-11     # sr per arcsec^2


def scs(table, ra, dec, sr_deg):
    """IRSA simple cone search -> DataFrame (empty if no rows), None on failure."""
    for k in range(5):
        try:
            r = S.get("https://irsa.ipac.caltech.edu/SCS", params=dict(table=table, RA=ra, DEC=dec, SR=sr_deg, format="csv"), timeout=(10, 60))
            if r.status_code == 200:
                try: return pd.read_csv(io.StringIO(r.text))
                except Exception: return pd.DataFrame()
        except Exception: pass
        time.sleep(3)
    return None


def tap(q, url="https://irsa.ipac.caltech.edu/TAP/sync", mx=200000, to=300):
    r = None
    for k in range(6):
        try:
            r = S.post(url, data=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", MAXREC=mx, QUERY=q), timeout=(30, to)); break
        except Exception as e:
            err = e; time.sleep(5 + 5 * k)
    if r is None: raise RuntimeError(f"TAP unreachable: {err!r}")
    if r.status_code != 200 or r.text.lstrip().startswith("<?xml"):
        raise RuntimeError(f"TAP {r.status_code}: {r.text[:500]}")
    return pd.read_csv(io.StringIO(r.text))


def dl_path(u):
    """SPHEREx datalink URL -> IBE path of the level-2 image."""
    for k in range(4):
        try:
            m = re.search(r"<TD>(spherex/[^<]+\.fits)</TD>", S.get(u, timeout=(10, 60)).text)
            if m: return m.group(1)
        except Exception: pass
        time.sleep(2)
    return None


def cutout(path, ra, dec, size=0.03):
    err = None
    for k in range(4):
        try:
            r = S.get("https://irsa.ipac.caltech.edu/ibe/cutout", params=dict(ra=ra, dec=dec, size=size, path=path), timeout=(10, 90))
            if r.status_code == 200 and r.content[:6] == b"SIMPLE": return r.content
            err = (r.status_code, r.text[:200])
        except Exception as e: err = e
        time.sleep(2)
    return None


def neighbours(ra, dec, pmra, pmdec, ep0=2015.4, rad=26.0):
    """Merged list of static catalogue sources within rad arcsec (Gaia DR3 G<20.6, 2MASS, CatWISE W1<16.8),
    excluding entries that are the target itself (within 3 arcsec of its position at that catalogue's epoch)."""
    cd = np.cos(np.radians(dec)); rows = []
    def tpos(ep): return ra + pmra * (ep - ep0) / 3600 / cd, dec + pmdec * (ep - ep0) / 3600
    def sep(a, d, a0, d0): return np.hypot((a - a0) * cd, d - d0) * 3600
    g = scs("gaia_dr3_source", ra, dec, rad / 3600)
    if g is not None and len(g):
        for _, r in g.iterrows():
            if r.phot_g_mean_mag < 20.6: rows.append((r.ra, r.dec, "G%.1f" % r.phot_g_mean_mag, 0))
    t = scs("fp_psc", ra, dec, rad / 3600)
    if t is not None and len(t):
        for _, r in t.iterrows():
            ep = 2000 + (r.jdate - 2451545) / 365.25; a0, d0 = tpos(ep)
            if sep(r.ra, r.dec, a0, d0) > 3.0: rows.append((r.ra, r.dec, "2M J%.1f" % r.j_m, 1))
    w = scs("catwise_2020", ra, dec, rad / 3600)
    if w is not None and len(w):
        for _, r in w.iterrows():
            if sep(r.ra, r.dec, ra, dec) > 3.0 and r.w1mpro < 16.8: rows.append((r.ra, r.dec, "CW W1 %.1f" % r.w1mpro, 2))
    rows.sort(key=lambda x: x[3]); keep = []
    for r in rows:                                   # Gaia positions take precedence; drop duplicates within 3 arcsec
        if all(sep(r[0], r[1], k[0], k[1]) > 3.0 for k in keep): keep.append(r)
    return pd.DataFrame(keep, columns=["ra", "dec", "label", "src"]).astype({"ra": float, "dec": float})


def one(path, ra, dec, pmra, pmdec, ep0, nb, half=3):
    b = cutout(path, ra, dec, 0.035)
    if b is None: return None
    try:
        h = fits.open(io.BytesIO(b)); hd = h["IMAGE"].header
        img = h["IMAGE"].data.astype(float) - h["ZODI"].data; var = h["VARIANCE"].data.astype(float); flg = h["FLAGS"].data
        w = WCS(hd); mjd = hd["MJD-OBS"]; ep = 2000 + (mjd - 51544.5) / 365.25; cd = np.cos(np.radians(dec))
        tra, tdec = ra + pmra * (ep - ep0) / 3600 / cd, dec + pmdec * (ep - ep0) / 3600
        xs, ys = w.all_world2pix(np.r_[tra, nb.ra.values], np.r_[tdec, nb.dec.values], 0)
        x0, y0 = xs[0], ys[0]; ny, nx = img.shape
        if not (half + 1 < x0 < nx - half - 2 and half + 1 < y0 < ny - half - 2): return dict(path=path, mjd=mjd, ok=False, why="edge")
        ox, oy = x0 - hd["CRPIX1A"] + 1, y0 - hd["CRPIX2A"] + 1          # 0-based position on the full detector
        wt = h["WCS-WAVE"].data; X, Y, V = wt["X"][0].astype(float), wt["Y"][0].astype(float), wt["VALUES"][0]
        def bil(k):
            fx = np.interp(ox + 1, X, np.arange(len(X))); fy = np.interp(oy + 1, Y, np.arange(len(Y)))
            i, j = min(int(fx), len(X) - 2), min(int(fy), len(Y) - 2); a, c = fx - i, fy - j
            return (V[j, i, k] * (1 - a) * (1 - c) + V[j, i + 1, k] * a * (1 - c) + V[j + 1, i, k] * (1 - a) * c + V[j + 1, i + 1, k] * a * c)
        lam, bw = bil(0), bil(1)
        E = h["EPSF"].data; z = np.argmin((E["XCENTER"] - ox) ** 2 + (E["YCENTER"] - oy) ** 2); e = E["EPSF"][z].astype(float)
        ov = h["EPSF"].header["OVSMPX"]; n = e.shape[0]; g = (np.arange(n) - n // 2) / ov
        spl = RectBivariateSpline(g, g, e / e.sum() * ov * ov, kx=3, ky=3); lim = g[-1]
        jj, ii = np.mgrid[int(round(y0)) - half:int(round(y0)) + half + 1, int(round(x0)) - half:int(round(x0)) + half + 1]
        use = np.where(np.hypot(xs - x0, ys - y0) < half + 3.0)[0]       # sources whose PSF reaches the fit window
        A = [np.ones(ii.size)]
        for s in use:
            dx, dy = (ii - xs[s]).ravel(), (jj - ys[s]).ravel(); p = spl.ev(dy, dx); p[(abs(dx) > lim) | (abs(dy) > lim)] = 0; A.append(p)
        A = np.array(A).T; d = img[jj, ii].ravel(); v = var[jj, ii].ravel(); f = flg[jj, ii].ravel()
        good = ((f & ~SRC_BIT) == 0) & np.isfinite(d) & np.isfinite(v) & (v > 0)
        if good.sum() < A.shape[1] + 8 or not good[(abs(ii.ravel() - x0) < 1.01) & (abs(jj.ravel() - y0) < 1.01)].all():
            return dict(path=path, mjd=mjd, lam=lam, bw=bw, ok=False, why="masked")
        W = 1 / v[good]; Aw = A[good] * np.sqrt(W)[:, None]; cov = np.linalg.pinv(Aw.T @ Aw); sol = cov @ (Aw.T @ (d[good] * np.sqrt(W)))
        chi = float(((d[good] - A[good] @ sol) ** 2 * W).sum() / max(good.sum() - A.shape[1], 1))
        k = hd.get("OMEGA_MEDIAN", 37.87) * PIX_SR * 1e12                  # MJy/sr summed over pixels -> microJy
        out = dict(path=path, mjd=mjd, det=int(hd["DETECTOR"]), lam=float(lam), bw=float(bw), ok=True, x=float(ox), y=float(oy), chi=chi, ngood=int(good.sum()),
                   bkg=float(sol[0]), f=float(sol[1] * k), e=float(np.sqrt(cov[1, 1]) * k), ncomp=int(len(use)))
        for q, s in enumerate(use[1:], start=2):
            out[f"f_n{s - 1}"] = float(sol[q] * k); out[f"e_n{s - 1}"] = float(np.sqrt(cov[q, q]) * k)
        return out
    except Exception as ex:
        return dict(path=path, ok=False, why=repr(ex)[:120])


def run(short, ra, dec, pmra, pmdec, urls, ep0=2015.4, threads=8, out=None):
    nb = neighbours(ra, dec, pmra, pmdec, ep0)
    def job(u):
        p = dl_path(u)
        return one(p, ra, dec, pmra, pmdec, ep0, nb) if p else dict(path=u, ok=False, why="datalink")
    with ThreadPoolExecutor(threads) as ex: R = [r for r in ex.map(job, urls) if r is not None]
    d = pd.DataFrame(R); d.insert(0, "cand", short)
    if out: d.to_csv(out, index=False); nb.to_csv(out.replace(".csv", "_neighbours.csv"), index=False)
    return d, nb


if __name__ == "__main__":
    name, ra, dec, pe, pn = sys.argv[1], *map(float, sys.argv[2:6]); n = int(sys.argv[6]) if len(sys.argv) > 6 else 240
    q = tap(f"SELECT obs_id,obs_collection,access_url FROM spherex.obscore WHERE CONTAINS(POINT('ICRS',{ra},{dec}),s_region)=1")
    q = q[q.obs_collection == "spherex_dr1"].drop_duplicates("access_url")
    d, nb = run(name, ra, dec, pe, pn, list(q.access_url)[:n], ep0=2010.5, out=name + ".csv")
    print(name, len(q), "exposures found,", len(d), "read,", int(d.ok.sum()), "measured")
