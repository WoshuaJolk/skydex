"""Second light curve, from the raw TESS images alone, with the same simple recipe for every sector and without looking at the dips.
usage: python3 make_light_curve.py <folder made by get_images.py>        writes image_light_sNNN.csv
Background = median of the faintest third of the pixels at each moment. Plain sum of the light within 1.6, 2.2 or 3.0 pixels of the star (the size with the smallest scatter of 3-hour averages). Quick shifts of the star on the chip are fitted out for every stretch between pauses. Averages of 10 minutes (30-minute images as they are)."""
import sys, json, numpy as np, pandas as pd
from scipy.ndimage import median_filter
from images import load, STAR, mad
for s in STAR["sectors"]:
    a, t, x0, y0 = load(sys.argv[1], s); step = np.median(np.diff(t)); Y, X = np.mgrid[:a.shape[0], :a.shape[1]]; m = np.median(a, 2); r = np.hypot(X - x0, Y - y0); sky = (m <= np.quantile(m, .33)) & (r > 3.5); back = np.median(a[sky], 0); a = a - back
    core = r < 2.6; S = a[core].sum(0); cx, cy = [(a[core] * v[core][:, None]).sum(0) / S for v in (X, Y)]; long_ = step > .015; i = np.arange(len(t)) if long_ else np.floor(t * 144).astype(int); u, k = np.unique(i, return_inverse=True); n = np.bincount(k); mean = lambda v: np.bincount(k, v) / n; best = None; T = mean(t)
    for R in (1.6, 2.2, 3.0):
        y = a[r < R].sum(0); y = mean(y / np.median(y)); g = np.abs(y - np.median(y)) < .06; h = np.floor(T[g] * 8).astype(int); d = [y[g][h == j].mean() for j in np.unique(h) if (h == j).sum() >= (4 if long_ else 10)]; e = mad(np.diff(d, 2))
        if best is None or e < best[0]: best = (e, R, y)
    y = best[2]; B = mean(back); g = (n > .5 * np.median(n)) & (np.abs(y - np.median(y)) < .06) & (B < np.median(B) + 12 * mad(B) + .35 * np.median(S) / 60); T, y, x_, y_ = T[g], y[g], mean(cx)[g], mean(cy)[g]; cut = np.r_[0, np.flatnonzero(np.diff(T) > .5) + 1, len(T)]; w = 49 if long_ else 145
    for p, q in zip(cut[:-1], cut[1:]):
        if q - p < w: continue
        c = slice(p, q); fast = lambda v: v - median_filter(v, w, mode="nearest"); A = np.c_[fast(x_[c]), fast(y_[c]), fast(x_[c])**2, fast(y_[c])**2]; v = fast(y[c]); ok = np.abs(v) < 4 * mad(v); y[c] -= A @ np.linalg.lstsq(A[ok], v[ok], rcond=None)[0]
    y /= np.median(y); use = np.ones(len(T), int)
    for p, q in zip(cut[:-1], cut[1:]): use[p:q] = (T[p:q] > T[p] + 5 / 24) & (T[p:q] < T[q - 1] - 2 / 24)                  # the same rule as in the main light curve: 5 hours after and 2 hours before a pause
    low = pd.Series(y).rolling(5, center=True, min_periods=3).median().values; e = mad(np.diff(y)) / 2**.5; use[y < low - 5 * e] = 0
    pd.DataFrame(dict(bjd_tdb=(T + 2457000).round(5), minutes=30 if long_ else 10, flux=y.round(6), error=round(e, 6), used=use)).to_csv("image_light_s%03d.csv" % s, index=False); print("sector %d: %d points, circle of %.1f pixels, error of a point %.0f ppm" % (s, len(T), best[1], e * 1e6), flush=True)
