#!/usr/bin/env python3
"""Measure both stars in the public CFHT MegaCam frames listed in frames.csv (writes cfht_relative.csv and before/after images).
Needs numpy, pandas, scipy, astropy, requests, Pillow. Downloads about 64 arcsec cutouts from CADC, resamples them to 0.187 arcsec,
aligns every frame on the reference by cross-correlation, stacks per band and epoch and measures a 0.75 arcsec aperture.
Fluxes are scaled with field stars; 'neighbours' are stars within a factor two in brightness of the target."""
import io, os, sys, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter as G, map_coordinates, maximum_filter, shift
from PIL import Image
warnings.filterwarnings("ignore"); HERE = os.path.dirname(os.path.abspath(__file__)); H, PX = 170, 0.187
POS = {"NGC5585": (215.00873, 56.7529), "NGC2976": (146.81153, 67.94436)}
yy, xx = np.mgrid[-H:H + 1, -H:H + 1]
def cut(a):
    p, ra, de = a
    for _ in range(3):
        try:
            r = requests.get("https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync", params=dict(ID=f"cadc:CFHT/{p}.fits.fz", CIRCLE=f"{ra} {de} 0.0125"), timeout=100)
            with fits.open(io.BytesIO(r.content)) as h:
                for x in h:
                    if x.data is None or x.data.ndim != 2: continue
                    w = WCS(x.header); X, Y = w.world_to_pixel_values(ra, de)
                    if 5 < X < x.data.shape[1] - 5 and 5 < Y < x.data.shape[0] - 5:
                        u, v = w.world_to_pixel_values(ra - xx * PX / 3600 / np.cos(np.radians(de)), de + yy * PX / 3600)
                        b = map_coordinates(x.data.astype(float), [v, u], order=1, cval=np.nan); b[b <= 0] = np.nan; return p, b - np.nanmedian(b)
            return p, None
        except Exception: pass
    return p, None
def noise(x): x = x[x != 0]; return 4.44 * np.nanmedian(abs(x - np.nanmedian(x)))
def offset(a, b, m=60):
    s = slice(H - m, H + m + 1); w = np.outer(*[np.hanning(2 * m + 1)] * 2); F = lambda x: np.fft.fft2(w * np.arcsinh(x[s, s] / noise(x)))
    k = np.fft.fftshift(np.fft.ifft2(F(a) * np.conj(F(b))).real)[m - 12:m + 13, m - 12:m + 13]; j, i = np.unravel_index(k.argmax(), k.shape)
    if not (0 < j < 24 and 0 < i < 24): return None
    q = lambda l, z, r: (l - r) / (2 * (l - 2 * z + r)); return j - 12 + q(k[j - 1, i], k[j, i], k[j + 1, i]), i - 12 + q(k[j, i - 1], k[j, i], k[j, i + 1])
def ap(a, x, y):
    R = np.hypot(xx + H - x, yy + H - y); m = R < 4; return (a[m] - np.median(a[(R > 7) & (R < 12)])).sum()
T = pd.read_csv(os.path.join(HERE, "frames.csv")); out = []
for gal, (ra, de) in POS.items():
    t = T[T.galaxy == gal]
    with ThreadPoolExecutor(6) as e: B = {p: b for p, b in e.map(cut, [(p, ra, de) for p in t.frame]) if b is not None}
    t0 = list(t.frame); t = t[t.frame.isin(B)]; rf = t[(t["filter"].str[0] == "r") & (t.year < 2015)].sort_values("exposure_s").frame.iloc[-1]
    ref = G(np.nan_to_num(B[rf]), 1); A = {}
    for p, b in B.items():
        if np.isnan(b[H - 14:H + 15, H - 14:H + 15]).mean() > .02: continue
        ok = np.isfinite(b); b = np.nan_to_num(b); o = offset(ref * ok, G(b, 1) * ok)
        if o and np.hypot(*o) < 12: A[p] = shift(b, o, order=1)
    t = t[t.frame.isin(A)].copy(); t["band"] = t["filter"].str[0]; t["epoch"] = t.year.round(1)
    S = {k: np.median([A[p] for p in q.frame], 0) for k, q in t.groupby(["band", "epoch"]) if q.exposure_s.sum() > 240}
    R = np.median([A[p] for p in t[(t.band == "r") & (t.year < 2015)].frame], 0); g = G(R, 1)
    j, i = np.unravel_index(np.where(np.hypot(xx, yy) < 12, G(R, 1) - G(R, 5), -1e9).argmax() if gal == "NGC5585" else np.where(np.hypot(xx, yy) < 5, g, -1e9).argmax(), g.shape)
    d = G(R, 1.2) - G(R, 5); pk = (d == maximum_filter(d, 11)) & (d > 6 * noise(d) / 3) & (np.hypot(xx + H - i, yy + H - j) > 8) & (abs(xx) < 95) & (abs(yy) < 95); st = np.argwhere(pk)
    f = {k: np.array([ap(a, x, y) for y, x in st]) for k, a in S.items()}; f0 = {}
    for k in S:
        b = k[0]; k0 = min(q for q in S if q[0] == b); z = f[k0]; br = z > np.percentile(z, 55); c = np.median(f[k][br] / z[br]); tg = ap(S[k0], i, j); nb = (z > .5 * tg) & (z < 2 * tg); r = f[k][nb] / z[nb] / c
        out.append([gal, b, k[1], int((t.band.eq(b) & t.epoch.eq(k[1])).sum()), round(ap(S[k], i, j) / c / tg, 3), round(np.median(r), 3), round(1.48 * np.median(abs(r - np.median(r))), 3), int(nb.sum())])
    print(gal, 'frames not used:', sorted(set(t0) - set(t.frame)))
    if len(sys.argv) > 1:
        for (b, y), a in S.items():
            if b == "r":
                s = a[j - 40:j + 41, i - 40:i + 41][::-1]; s = (s - np.median(s)) / (np.percentile(np.delete(s, slice(30, 51), 0), 98) - np.median(s)); Image.fromarray((np.clip(.12 + .8 * s, 0, 1) ** .8 * 255).astype("uint8")).resize((600, 600), 3).save(os.path.join(sys.argv[1], f"{gal.lower()}_r_{y}.png"))
d = pd.DataFrame(out, columns="galaxy band year frames target_relative_to_first neighbours_median neighbours_scatter n_neighbours".split()); d.to_csv(os.path.join(HERE, "cfht_relative.csv"), index=False); print(d.to_string(index=False))
