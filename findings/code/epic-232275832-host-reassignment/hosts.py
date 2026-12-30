"""Which star loses the light? Downloads the two K2 pixel files (about 7 MB each) and compares the bright star
TIC 24040020 with the published host EPIC 232275832, 10 arcsec away. Needs numpy, astropy, requests."""
import gzip
import io
import numpy as np
import requests
from astropy.io import fits
from astropy.wcs import WCS
P, T = 2.30821, 2864.4751                       # days, BJD_TDB - 2454833
STARS = {"TIC 24040020": (257.35481, -26.48951), "EPIC 232275832": (257.353858, -26.492138)}
URL = "https://stpubdata.s3.amazonaws.com/k2/public/target_pixel_files/{0}/232200000/75000/ktwo232275832-{0}_lpd-targ.fits.gz"
BAD = (1 << 20) | (1 << 21) | (1 << 14) | (1 << 15) | (1 << 2) | (1 << 5)
OFFSETS = (0, -.9, -.7, -.5, -.35, -.2, .2, .35, .5, .7, .9)   # 0 is the transit, the rest are controls
rms = lambda a: 1.4826 * np.median(np.abs(a - np.median(a, 0)), 0)
for part in ("c111", "c112"):
    raw = requests.get(URL.format(part), timeout=90); raw.raise_for_status(); raw = raw.content
    with fits.open(io.BytesIO(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)) as h:
        d = h[1].data; t = d["TIME"].astype(float); F = d["FLUX"].astype(float); w = WCS(h[2].header)
        ok = np.isfinite(t) & ((d["QUALITY"] & BAD) == 0) & np.isfinite(F).any(axis=(1, 2))
    t, F = t[ok], np.nan_to_num(F[ok]); image = np.median(F, 0); y, x = np.mgrid[:F.shape[1], :F.shape[2]]
    pos = {k: np.array(w.all_world2pix(*v, 0)) for k, v in STARS.items()}
    near = np.hypot(x - pos["TIC 24040020"][0], y - pos["TIC 24040020"][1]) <= 2.6
    X, Y = ((F * a * near).sum((1, 2)) / F[:, near].sum(1) for a in (x, y))
    away = np.abs((t - T + P / 2) % P - P / 2) > .05; events, controls = [], []
    for m in range(-30, 30):
        for off in OFFSETS:
            t0 = T + m * P + off
            inside = np.where(np.abs(t - t0) < .018)[0]; out = np.where(away & (np.abs(t - t0) < 1.5))[0]
            if len(inside) == 0 or len(out) < 30: continue
            lost = []
            for j in inside:                    # compare with the 12 images of most similar pointing
                k = out[np.argsort(np.hypot(X[out] - X[j], Y[out] - Y[j]))[:12]]
                A = np.c_[np.ones(12), X[k] - X[j], Y[k] - Y[j], t[k] - t0]
                lost.append(np.linalg.lstsq(A, F[k].reshape(12, -1), rcond=None)[0][0] - F[j].ravel())
            (controls if off else events).append(np.mean(lost, 0).reshape(image.shape))
    events, controls = np.array(events), np.array(controls)
    print(f"{part}: {len(events)} transits, {len(controls)} control times; star separation {np.hypot(*(pos['TIC 24040020'] - pos['EPIC 232275832'])):.2f} pixels")
    for k, p in pos.items():
        a = np.hypot(x - p[0], y - p[1]) <= 1.2
        z = events[:, a].sum(1).mean(); e = rms(controls[:, a].sum(1)) / np.sqrt(len(events))
        print(f"  within 1.2 pixels of {k}: light {image[a].sum():.0f}, lost in transit {z:.1f} +- {e:.1f} electrons/s")
