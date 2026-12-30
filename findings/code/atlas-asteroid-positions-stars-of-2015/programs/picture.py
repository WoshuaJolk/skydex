"""Where do the stars stand in an ATLAS picture, read with the picture's own scale? Gaia's positions moved to 2015.5 and to the day of the picture, compared with the measured centers.
picture.py PICTURE STARS.tsv [step]"""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
SIP = True
def stars(f):
    r = [l.rstrip("\n").split("\t") for l in open(f) if l.strip() and l[0] != "#"]; i = next(k for k, x in enumerate(r) if set("".join(x)) <= set("- ")); q = r[i - 2]; b = [x for x in r[i + 1:] if len(x) == len(q)]
    col = lambda c: np.array([float(x[q.index(c)]) if x[q.index(c)].strip() else np.nan for x in b]); return {c: col(c) for c in ("RA_ICRS", "DE_ICRS", "pmRA", "pmDE", "Gmag", "RUWE")}
def center(A, x, y, s, n=12):
    """center by a round weight that follows the star; x, y from 0"""
    x0, y0 = x, y
    for _ in range(n):
        i, j = int(round(x)), int(round(y)); h = 6
        if not (h <= i < A.shape[1] - h and h <= j < A.shape[0] - h): return None
        S = A[j - h:j + h + 1, i - h:i + h + 1].astype(float); yy, xx = np.mgrid[j - h:j + h + 1, i - h:i + h + 1]; r = np.hypot(xx - x, yy - y); b = np.median(S[r > 5]); w = np.exp(-r ** 2 / 2 / s ** 2) * (S - b); t = w.sum()
        if t <= 0: return None
        dx, dy = 2 * (w * (xx - x)).sum() / t, 2 * (w * (yy - y)).sum() / t; x, y = x + dx, y + dy
        if np.hypot(x - x0, y - y0) > 2: return None
        if np.hypot(dx, dy) < 1e-4: break
    return x, y, S.max(), t
def measure(A, H, G, most=1e9):
    H = H.copy(); import re
    if "A_ORDER" in H and SIP:                       # the header holds the bending of the picture twice: TPV (third order) and SIP (fifth order); one of them has to go
        for k in [k for k in H if re.fullmatch(r"PV\d_\d+", k)]: del H[k]
        H["CTYPE1"], H["CTYPE2"] = "RA---TAN-SIP", "DEC--TAN-SIP"
    else:
        for k in [k for k in H if re.fullmatch(r"(A|B|AP|BP)_(ORDER|DMAX|\d_\d)", k)]: del H[k]
    if str(H["CTYPE1"]).endswith("TAN") and "PV1_4" in H: H["CTYPE1"], H["CTYPE2"] = "RA---TPV", "DEC--TPV"          # Mt. Lemmon: SCAMP's older way of writing the same
    W = WCS(H); jd = float(H["MJDMID"] if "MJDMID" in H else H["MJD-OBS"] + float(H.get("EXPTIME", 30)) / 172800) + 2400000.5; yr = 2000 + (jd - 2451545) / 365.25; d = np.radians(G["DE_ICRS"]); ok = np.isfinite(G["pmRA"]) & (np.hypot(G["pmRA"], G["pmDE"]) < 100) & (G["RUWE"] < 1.4)
    ra = G["RA_ICRS"] + G["pmRA"] * (yr - 2016) / 3.6e6 / np.cos(d); de = G["DE_ICRS"] + G["pmDE"] * (yr - 2016) / 3.6e6; X, Y = W.all_world2pix(ra, de, 0, quiet=True); bad = ~(np.isfinite(X) & np.isfinite(Y)); X = np.where(bad, -1e6, X); Y = np.where(bad, -1e6, Y); ok &= ~bad; s = float(H.get("FWHM", 2.4)) / 2.355; out = []
    # neighbors: no other star of the list within 15 arcseconds
    from scipy.spatial import cKDTree
    T = cKDTree(np.stack([X, Y], 1)); near = np.array([len(q) for q in T.query_ball_point(np.stack([X, Y], 1), 8)]) > 1
    for i in np.nonzero(ok & ~near)[0]:
        c = center(A, X[i], Y[i], s)
        if c is None or c[2] > most: continue
        a, b = W.all_pix2world(c[0], c[1], 0); out.append((i, (a - ra[i]) * np.cos(d[i]) * 3.6e6, (b - de[i]) * 3.6e6, G["pmRA"][i], G["pmDE"][i], G["Gmag"][i], c[0], c[1]))
    return yr, np.array(out)
def mean(v, e=3):
    """clipped middle and its error"""
    k = np.ones(len(v), bool)
    for _ in range(8): m, s = v[k].mean(), v[k].std(); k = np.abs(v - m) < e * s
    return m, s / k.sum() ** .5
if __name__ == "__main__":
    G = stars(sys.argv[2])
    with fits.open(sys.argv[1]) as h: q = h[1] if h[0].data is None else h[0]; A, H = q.data, q.header; yr, o = measure(A, H, G, 30000)
    T = yr - 2015.5; e, n = mean(o[:, 1]), mean(o[:, 2]); pe, pn = mean(o[:, 3]), mean(o[:, 4]); print(sys.argv[1].split("/")[-1], H.get("OBSID"), "%.2f" % yr, len(o), "stars | measured minus place of that day: east %+.1f +- %.1f, north %+.1f +- %.1f mas | expected if the stars stood still since 2015.5: %+.1f %+.1f" % (*e, *n, -pe[0] * T, -pn[0] * T))
    np.save("last.npy", o)
