"""Re-measure the star at 8.050146 +18.131462 in every public JWST NIRCam exposure of RXC J0032.1+1808
(programmes 5594 obs 50 and 6882 obs 3; HTTPS range requests, no full download). The level-3 mosaic of 6882 averages the
two visits, so the level-2 _cal files are needed. Aperture r = 0.10" minus the median of a 0.20-0.40" ring, no aperture
correction: ratios between dates are meaningful, absolute values are about 30-45 % below the PSF fits in measurements.csv.
The five comparison sources test the relative calibration. Needs numpy, astropy. Usage: python3 measure.py [out.csv]"""
import sys, re, csv, urllib.request, numpy as np
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.wcs import WCS

B = "https://stpubdata.s3.amazonaws.com/"
POS = {"star": (8.050146, 18.131462), "comparison 1": (8.049501, 18.131532), "comparison 2": (8.051038, 18.131218),
       "comparison 3": (8.052222, 18.131284), "comparison 4": (8.052648, 18.131225), "comparison 5": (8.048340, 18.134076)}
R, R1, R2 = 0.10, 0.20, 0.40

def get(url, a=None, b=None):
    q = urllib.request.Request(url, headers={} if a is None else {"Range": f"bytes={a}-{b-1}"})
    for i in range(4):
        try: return urllib.request.urlopen(q, timeout=60).read()
        except Exception:
            if i == 3: raise

def keys(prefix):
    out, tok = [], ""
    while True:
        x = get(f"{B}?list-type=2&prefix={prefix}{tok}").decode(); out += re.findall("<Key>([^<]+)", x)
        m = re.search("<NextContinuationToken>([^<]+)", x)
        if not m: return [k for k in out if k.endswith("_cal.fits") and "_nrc" in k]
        tok = "&continuation-token=" + urllib.request.quote(m[1], safe="")

def headers(k):
    d = get(B + k, 0, 120000); o = 0; H = []
    for _ in range(2):
        j = o
        while True:
            while j + 2880 > len(d): d += get(B + k, len(d), len(d) + 120000)
            b = d[j:j + 2880]; j += 2880
            if any(b[c:c + 80].startswith(b"END     ") for c in range(0, 2880, 80)): break
        H.append(fits.Header.fromstring(d[o:j].decode("latin1"))); o = j
    return H[0], H[1], o

def one(k):
    try: p, h, o = headers(k)
    except Exception as e: return [("fail", k, repr(e)[:60])]
    f = p["FILTER"] if p["PUPIL"] in ("CLEAR",) else p["PUPIL"]
    w = WCS(h); nx, ny = h["NAXIS1"], h["NAXIS2"]; ps = h["PIXAR_A2"] ** .5; n = int(.8 / ps); out = []
    for name, (ra, dec) in POS.items():
        x, y = (float(v) for v in w.all_world2pix(ra, dec, 0, quiet=True)); xi, yi = round(x), round(y)
        if not (n < xi < nx - n and n < yi < ny - n): continue
        d = np.frombuffer(get(B + k, o + (yi - n) * nx * 4, o + (yi + n + 1) * nx * 4), ">f4").reshape(-1, nx)[:, xi - n:xi + n + 1]
        d = d.astype(float) * h["PIXAR_SR"] * 1e15; q = 5; v = (np.arange(d.shape[0] * q) + .5) / q - .5
        Y, X = np.meshgrid(v, v, indexing="ij"); r = np.hypot(X - n - x + xi, Y - n - y + yi) * ps
        big = np.repeat(np.repeat(d, q, 0), q, 1) / q ** 2; c = r < R
        if np.isnan(big[c]).any(): continue
        out.append((name, f, p["EXPSTART"], big[c].sum() - np.nanmedian(big[(r > R1) & (r < R2)]) * c.sum()))
    return out

if __name__ == "__main__":
    K = keys("jwst/public/jw05594/jw05594050") + keys("jwst/public/jw06882/jw06882003")
    with ThreadPoolExecutor(12) as ex: L = sum(ex.map(one, K), [])
    print(sum(a[0] == "fail" for a in L), "of", len(K), "files could not be read", file=sys.stderr); L = [a for a in L if a[0] != "fail"]
    out = csv.writer(open(sys.argv[1], "w") if len(sys.argv) > 1 else sys.stdout)
    out.writerow("source,visit,filter,n_exposures,aperture_flux_nJy,err_nJy".split(","))
    visit = lambda t: "2024-12-05" if t < 60700 else "2025-11-28" if t < 61009 else "2025-11-30"
    for g in sorted({(a[0], visit(a[2]), a[1]) for a in L}):
        v = np.array([a[3] for a in L if (a[0], visit(a[2]), a[1]) == g]); m = np.median(v)
        e = 1.25 * 1.4826 * np.median(abs(v - m)) / len(v) ** .5 if len(v) > 2 else float("nan")
        out.writerow([*g, len(v), f"{m:.1f}", f"{e:.1f}"])
