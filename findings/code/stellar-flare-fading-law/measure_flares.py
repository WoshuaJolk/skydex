"""From public light curves to flares.csv.

Usage: python3 measure_flares.py tess  FILES.csv OUT.csv      (columns TIC,file: TESS 20-second *_a_fast-lc.fits)
       python3 measure_flares.py tess-weak FILES.csv OUT.csv  (the same with peaks of 20 instead of 30 times the noise)
       python3 measure_flares.py kepler FILES.csv OUT.csv     (columns KIC,key: Kepler 1-minute *_slc.fits)
Light curves come from the public MAST bucket on Amazon S3. File names: tesscurl_sector_N_fast-lc.sh at MAST."""

import io
import re
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from flare_law import EDGES
from scipy.ndimage import median_filter

S3 = "https://stpubdata.s3.us-east-1.amazonaws.com/"
MODE = {  # quality column and bits, shortest piece, flagged points, least width, baseline minutes, longest gap (min), peak / noise
    "tess": ("QUALITY", 47295, 3000, 8, 3, 60, 1.5, 30),
    "tess-weak": ("QUALITY", 47295, 3000, 8, 3, 60, 1.5, 20),
    "kepler": ("SAP_QUALITY", 34991, 1000, 5, 5, 90, 3.6, 30),
}


def address(name):
    if name.startswith("kepler"):
        return S3 + name
    m = re.search(r"tess(\d+)-s(\d+)-(\d{16})", name)
    t = m[3]
    return f"{S3}tess/public/tid/s{m[2]}/{t[:4]}/{t[4:8]}/{t[8:12]}/{t[12:]}/{name}"


def quiet_level(t, y):
    """Running median of 20-minute medians, with flares masked."""
    ok = np.ones(len(y), bool)
    for _ in range(4):
        k = ((t - t[0]) // (20 / 1440)).astype(int)
        d = pd.DataFrame({"k": k[ok], "t": t[ok], "y": y[ok]}).groupby("k").median()
        b = np.interp(t, d.t.values, median_filter(d.y.values, 9, mode="nearest"))
        r = y - b
        s = 1.4826 * np.median(np.abs(r[ok] - np.median(r[ok])))
        ok[:] = True
        for a, c in runs(r > 2.5 * s):
            if c - a >= 4:
                ok[max(0, a - 5) : min(len(y), c + 2 * (c - a) + 10)] = False
    return b, s


def runs(mask):
    e = np.flatnonzero(np.diff(np.r_[0, mask.astype(int), 0]))
    return zip(e[::2], e[1::2])


def find(star, name, mode):
    column, bits, shortest, points = MODE[mode][:4]
    for _ in range(3):
        try:
            h = fits.open(io.BytesIO(requests.get(address(name), timeout=40).content), memmap=False)[1].data
            break
        except Exception:
            time.sleep(1)
    else:
        return []
    t, y = h["TIME"], h["PDCSAP_FLUX"]
    g = np.isfinite(t) & np.isfinite(y) & ((h[column] & bits) == 0)
    t, y = t[g].astype(float), y[g].astype(float)
    y /= np.median(y)
    out = []
    for ix in np.split(np.arange(len(t)), np.flatnonzero(np.diff(t) > 0.02) + 1):
        if len(ix) < shortest:
            continue
        tt, yy = t[ix], y[ix]
        try:
            b, s = quiet_level(tt, yy)
        except ValueError:
            continue
        r, tm = (yy - b) / b, (tt - tt[0]) * 1440
        merged = []
        for a, c in runs(r > 3 * s):
            if merged and a - merged[-1][1] <= 3:
                merged[-1][1] = c
            else:
                merged.append([a, c])
        for a, c in merged:
            if c - a < points:
                continue
            p = a + np.argmax(r[a:c])
            if r[p] < 15 * s:
                continue
            i = j = p
            while i > 0 and r[i] > r[p] / 2:
                i -= 1
            while j < len(r) - 1 and r[j] > r[p] / 2:
                j += 1
            w = tm[j] - tm[i]
            if 2 <= w <= 90:
                lo, up = np.searchsorted(tm, [tm[p] - max(20 * w, 120), tm[p] + max(40 * w, 240)])
                f = shape(tm[lo:up] - tm[p], yy[lo:up], w, r[p], s, mode)
                if f:
                    out.append([mode, star, round(tt[p], 5), *f])
    return out


def shape(x, y, w, height, s, mode):
    """Parabola through quiet windows before and after, then height, width and single-peak cuts."""
    least, span, gap, snr = MODE[mode][4:]
    if not least <= w <= 25 or height < snr * s or x[0] > -6 * w or x[-1] < 30 * w:
        return None
    if np.max(np.diff(x[(x > -6 * w) & (x < 30 * w)])) > max(gap, 0.15 * w):
        return None
    span = max(span, 3 * w)
    before, after = (x > -3 * w - span) & (x <= -3 * w), (x >= 22 * w) & (x < 22 * w + span)
    if before.sum() < 60 or after.sum() < 60:
        return None
    base, z = before | after, x / (22 * w)
    p = np.polyfit(z[base], y[base], 2)
    for _ in range(3):
        r = y - np.polyval(p, z)
        s = 1.4826 * np.median(abs(r[base]))
        k = base & (abs(r) < 3 * s)
        p = np.polyfit(z[k], y[k], 2)
    if k.sum() < 0.8 * base.sum():
        return None
    level = np.polyval(p, z)
    inside = (x > -3 * w) & (x < 22 * w)
    b0, bend = np.median(level[inside]), np.ptp(level[inside])
    r = (y - level) / b0
    near = abs(x) < 2 * w
    A = r[near].max()
    X, F = x / w, r / A
    ip = i = j = np.argmax(np.where(near, F, -9))
    while i > 0 and F[i] > 0.5:
        i -= 1
    while j < len(F) - 1 and F[j] > 0.5:
        j += 1
    left = X[i] + (0.5 - F[i]) / (F[i + 1] - F[i]) * (X[i + 1] - X[i])
    right = X[j - 1] + (F[j - 1] - 0.5) / (F[j - 1] - F[j]) * (X[j] - X[j - 1])
    X, width = (X - X[ip]) / (right - left), w * (right - left)
    n = max(1, int(round(0.15 * width / np.median(np.diff(x)))))
    climb = lambda v: np.max((q := np.convolve(v, np.ones(n) / n, "valid")) - np.minimum.accumulate(q))
    noise = s / b0 / A
    if max(climb(F[(X >= 0) & (X < 20)]), climb(F[(X <= 0) & (X > -3)][::-1])) > 0.05 + 4 * noise / n**0.5 or bend / A > 0.3:
        return None  # second peak, or a wavy star
    keep = (X > -4) & (X < 25)
    k = np.digitize(X[keep], EDGES) - 1
    med = [F[keep][k == b].mean() if (k == b).any() else np.nan for b in range(len(EDGES) - 1)]
    return [round(width, 3), round(A, 5), round(noise, 5), *np.round(med, 4)]


if __name__ == "__main__":
    mode, files, out = sys.argv[1:4]
    L = pd.read_csv(files)
    with ProcessPoolExecutor(8) as ex:
        R = sum(ex.map(find, L.iloc[:, 0], L["key" if mode == "kepler" else "file"], [mode] * len(L)), [])
    pd.DataFrame(R, columns=["set", "star", "peak_time", "fwhm_min", "peak_height", "noise"] + [f"b{i:02d}" for i in range(len(EDGES) - 1)]).to_csv(out, index=False)
    print(len(L), "light curves,", len(R), "flares")
