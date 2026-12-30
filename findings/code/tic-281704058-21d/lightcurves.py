"""Reads the light curves and removes slow changes. Used by search.py, fit.py and analyze.py.
light_curve_sNNN.csv = main light curve (NASA's or MIT's published light where it exists, our own from the raw images for the newest sectors; see sectors.csv). image_light_sNNN.csv = second light curve, made by make_light_curve.py from the raw images of every sector.
Columns: bjd_tdb (middle of the exposure or average), minutes (its length), flux (divided by the median of the sector; slow changes are still in it), error (point-to-point scatter), used
(0 = left out by rules that were fixed before this star was looked at: the first 5 hours after a pause and the last 2 before one, spikes, stray light, moments when many stars of the same camera change together)."""
import glob, json, numpy as np, pandas as pd
from scipy.interpolate import BSpline
STAR = json.load(open("star.json"))
def mad(x): return 1.4826 * np.median(np.abs(x - np.median(x)))
def hours(t, P, T): return ((t - T + P / 2) % P - P / 2) * 24
def pieces(t, f):
    """the smooth curve starts anew after pauses longer than half a day, and after pauses longer than 2 hours across which the light jumps by more than 3 times its point-to-point scatter"""
    d = np.diff(t); s = mad(np.diff(f)) / 2**.5; cut = [0]
    for i in np.flatnonzero(d > 1 / 12):
        x = (t[i] + t[i + 1]) / 2; a, b = (t > x - .8) & (t < x), (t < x + .8) & (t > x); line = lambda g: np.polyfit(t[g] - x, f[g], 1)[1]
        if d[i] > .5 or a.sum() > 15 and b.sum() > 15 and abs(line(b) - line(a)) > 3 * s: cut.append(i + 1)
    return cut + [len(t)]
def flatten(t, f, free, knot=1.0):
    """light divided by a smooth curve, minus 1. Every piece gets its own cubic spline with one knot per `knot` days, fitted without the points where `free` is False and without outliers"""
    y = np.full(len(t), np.nan); cut = pieces(t, f)
    for a, b in zip(cut[:-1], cut[1:]):
        x, v, u = t[a:b], f[a:b], free[a:b]
        if u.sum() < 40 or x[-1] - x[0] < 1: continue
        n = max(1, int(round((x[-1] - x[0]) / knot))); k = np.r_[[x[0]] * 3, np.linspace(x[0], x[-1] + 1e-6, n + 1), [x[-1] + 1e-6] * 3]; B = BSpline.design_matrix(x, k, 3).toarray(); g = u.copy()
        for _ in range(8): c = np.linalg.lstsq(B[g], v[g], rcond=None)[0]; r = v - B @ c; s = mad(r[g]); g = u & (r > -3 * s) & (r < 3.5 * s)
        y[a:b] = v / (B @ c) - 1
    return y
def read(kind="light_curve", dips=None, sectors=None):
    """"image_light_clean" = the image light without the moments that are left out of the main light curve (used = 0 there). -> table with t, y (light minus 1 without the slow changes), e (error of one point), minutes, sector. dips = (period, mid-dip, length in hours): points in the dips do not take part in the smooth curve"""
    out = []
    clean = kind.endswith("_clean"); kind = kind.replace("_clean", "")
    for name in sorted(glob.glob(kind + "_s*.csv")):
        d = pd.read_csv(name); s = int(name[-7:-4]); d = d[d.used == 1]
        if clean:
            m = pd.read_csv("light_curve_s%03d.csv" % s); m = m.sort_values("bjd_tdb"); k = np.clip(np.searchsorted(m.bjd_tdb.values, d.bjd_tdb.values), 1, len(m) - 1); k -= d.bjd_tdb.values - m.bjd_tdb.values[k - 1] < m.bjd_tdb.values[k] - d.bjd_tdb.values
            d = d[~((np.abs(m.bjd_tdb.values[k] - d.bjd_tdb.values) < m.minutes.values[k] / 2880 + .0005) & (m.used.values[k] == 0))]
        if sectors is not None and not sectors(s) or len(d) < 100: continue
        t, f = d.bjd_tdb.values, d.flux.values; free = np.ones(len(t), bool) if dips is None else np.abs(hours(t, dips[0], dips[1])) > dips[2] / 2 + .4
        y = flatten(t, f, free); g = np.isfinite(y); e = mad(y[g & free]); g &= y < 4 * e
        out.append(pd.DataFrame(dict(t=t[g], y=y[g], e=e, minutes=d.minutes.values[g], sector=s)))
    return pd.concat(out, ignore_index=True)
