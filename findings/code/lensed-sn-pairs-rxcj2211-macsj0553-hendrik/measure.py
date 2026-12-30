"""Re-measure the four points in public JWST NIRCam mosaics (HTTPS range requests, no full download).
Aperture r = 0.10" minus the median of a 0.25-0.45" ring; divided by the point-source aperture fraction of an ideal
18-hexagon JWST pupil averaged over the filter. Needs numpy and astropy. Usage: python3 measure.py [out.csv]
On the arcs the ring contains galaxy light, so mosaic values differ from the PSF fits in measurements.csv."""
import sys, csv, urllib.request, numpy as np
from astropy.io import fits
from astropy.wcs import WCS

S3 = "https://stpubdata.s3.amazonaws.com/jwst/public/"
SRC = {
 "AT 2024aihk": (332.942684, -3.843346, "J2211"), "AT 2024aihj": (332.945716, -3.842641, "J2211"),
 "MACS J0553 image A": (88.369421, -33.705040, "J0553"), "MACS J0553 image B": (88.369265, -33.704526, "J0553")}
EP = {"J2211": [("jw05594-o052_t054", "2024-11-18", ["f150w2", "f322w2"]),
                ("jw06882-o043_t047", "2025-10-16", ["f150w", "f200w", "f277w", "f356w", "f444w"]),
                ("jw10005-o101_t001", "2026-11-05", ["f150w", "f300m", "f444w"])],
      "J0553": [("jw05594-o055_t057", "2024-10-31", ["f150w2", "f322w2"]),
                ("jw06882-o023_t023", "2025-12-29", ["f150w", "f200w", "f277w", "f356w", "f444w"])]}
LAM = dict(f150w2=(1.01, 2.38), f322w2=(2.42, 4.01), f150w=(1.33, 1.67), f200w=(1.76, 2.23), f277w=(2.42, 3.13),
           f300m=(2.83, 3.16), f356w=(3.14, 3.98), f444w=(3.88, 4.98))
R, R1, R2 = 0.10, 0.25, 0.45

def get(key, a, b):
    q = urllib.request.Request(S3 + key, headers={"Range": f"bytes={a}-{b-1}"})
    return urllib.request.urlopen(q, timeout=60).read()

def header(key, o):
    d = get(key, o, o + 60000); j = 0
    while True:
        while j + 2880 > len(d): d += get(key, o + len(d), o + len(d) + 60000)
        b = d[j:j + 2880]; j += 2880
        if any(b[c:c + 80].startswith(b"END     ") for c in range(0, 2880, 80)): break
    return fits.Header.fromstring(d[:j].decode("latin1")), o + j

def fraction(f):
    """aperture minus ring, for a unit point source"""
    n = 256; D = 6.6; g = (np.arange(n) - n / 2 + .5) * D / n; y, x = np.meshgrid(g, g, indexing="ij"); P = np.zeros((n, n)); s = 1.32
    for q in range(-2, 3):
        for r in range(-2, 3):
            if max(abs(q), abs(r), abs(q + r)) > 2 or q == r == 0: continue
            dx, dy = abs(x - 1.5 * s / 3 ** .5 * q), abs(y - s * (r + q / 2)); P[(dy < s / 2) & (3 ** .5 * dx + dy < s)] = 1
    a = np.arange(-1.0, 1.001, .01); S = 0
    for l in np.linspace(*LAM[f], 7) * 1e-6:
        E = np.exp(-2j * np.pi * np.outer(a / 206265, g) / l)
        S = S + abs(E @ P @ E.T) ** 2 * (D / n) ** 4 * (.01 / 206265) ** 2 / l ** 2 / (P.sum() * (D / n) ** 2) / 7
    r = np.hypot(*np.meshgrid(a, a)); c = r < R
    return S[c].sum() - np.median(S[(r > R1) & (r < R2)]) * c.sum()

def measure(root, f, ra, dec):
    oid = f"{root}_nircam_clear-{f}"; key = f"{root[:7]}/L3/t/{root[8:12]}/{oid}_i2d.fits"
    _, o = header(key, 0); h, o = header(key, o); w = WCS(h); nx = h["NAXIS1"]; ps = h["PIXAR_A2"] ** .5
    x, y = (float(v) for v in w.all_world2pix(ra, dec, 0)); n = int(3 / ps); xi, yi = round(x), round(y)
    if not (n < xi < nx - n and n < yi < h["NAXIS2"] - n): return None
    d = np.frombuffer(get(key, o + (yi - n) * nx * 4, o + (yi + n + 1) * nx * 4), ">f4").reshape(-1, nx)[:, xi - n:xi + n + 1]
    d = np.nan_to_num(d.astype(float)) * h["PIXAR_SR"] * 1e15           # MJy/sr -> nJy per pixel
    k = 5; v = np.arange(d.shape[0] * k)                                  # 5x subsampling of pixel edges
    Y, X = np.meshgrid((v + .5) / k - .5, (v + .5) / k - .5, indexing="ij"); big = np.repeat(np.repeat(d, k, 0), k, 1) / k ** 2
    def ap(cx, cy):
        r = np.hypot(X - cx, Y - cy) * ps; c = r < R
        return big[c].sum() - np.median(big[(r > R1) & (r < R2)]) * c.sum()
    fl = ap(n + x - xi, n + y - yi); rg = np.random.default_rng(1)
    bg = [ap(*rg.uniform(.6 / ps, 2 * n - .6 / ps, 2)) for _ in range(80)]
    fr = fraction(f); return fl / fr, 1.4826 * np.median(np.abs(bg - np.median(bg))) / fr

if __name__ == "__main__":
    out = csv.writer(open(sys.argv[1], "w") if len(sys.argv) > 1 else sys.stdout); out.writerow("source,date,program,filter,flux_nJy,err_nJy".split(","))
    for name, (ra, dec, fld) in SRC.items():
        for root, day, fs in EP[fld]:
            for f in fs:
                try: r = measure(root, f, ra, dec)
                except Exception as e: print(name, root, f, repr(e)[:80], file=sys.stderr); continue
                if r: out.writerow([name, day, int(root[2:7]), f.upper(), f"{r[0]:.1f}", f"{r[1]:.1f}"])
