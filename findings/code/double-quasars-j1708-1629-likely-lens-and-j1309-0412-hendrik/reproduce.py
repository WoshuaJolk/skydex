"""Fits one and two points of light to the raw Gaia scans of J1708+1629, J1309-0412 and one random quasar, compares the light curves and measures the absorption in the DESI spectra."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PIX = 58.93  # milliarcseconds per sample
off, light = np.loadtxt(os.path.join(HERE, "profile.csv"), delimiter=",", skiprows=1).T


def profile(u):
    return np.interp(u, off, light, left=0, right=0)


def load(name):
    d = np.loadtxt(os.path.join(HERE, name), delimiter=",", skiprows=1)
    y = d[:, 4:]
    d = d[y.max(1) - np.median(y, 1) > 60]
    return np.radians(d[:, 2]), d[:, 3:4] + PIX * np.arange(12), d[:, 4:]


def scatter(angle, x, y, east, north, ratio):
    """Capped chi2 per degree of freedom; position, brightness and background are free in every scan."""
    w = 1 / np.sqrt(np.clip(y, 0, None) + 20 + (0.02 * y.max(1, keepdims=True)) ** 2)
    p = (east * np.sin(angle) + north * np.cos(angle))[:, None]
    b = np.sort(y, 1)[:, :3].mean(1, keepdims=True)
    f = np.clip(y - b, 0, None)
    start = (f * x).sum(1, keepdims=True) / f.sum(1, keepdims=True) - p * ratio / (1 + ratio)

    def chi(m):
        a = profile(x - m) + ratio * profile(x - m - p)
        sw = (w * w).sum(1, keepdims=True)
        a = (a - (w * w * a).sum(1, keepdims=True) / sw) * w
        v = (y - (w * w * y).sum(1, keepdims=True) / sw) * w
        u = (a * v).sum(1, keepdims=True) / ((a * a).sum(1, keepdims=True) + 1e-12)
        return ((v - u * a) ** 2).sum(1)

    best, m = chi(start), start.copy()
    for h in np.arange(-160, 161, 5.0):
        q = chi(start + h)
        k = q < best
        best[k], m[k] = q[k], start[k] + h
    for step in (2.5, 1.2, 0.6):
        for sign in (-1, 1):
            q = chi(m + sign * step)
            k = q < best
            best[k], m[k] = q[k], m[k] + sign * step
    return np.minimum(best, 40).sum() / (9 * len(x))


LIST = (("j1708", "J1708+1629", 0.7), ("j1309", "J1309-0412", 0.49), ("random", "random quasar", 0.5))
for name, label, guess in LIST:
    a, x, y = load(f"scans_{name}.csv")
    keep = np.sort(y, 1)[:, 3:].sum(1) > np.sort(y, 1)[:, :3].mean(1) * 9 + 60
    a, x, y = a[keep], x[keep], y[keep]
    one = scatter(a, x, y, 0, 0, 0)
    grid = [(scatter(a, x, y, r * np.sin(h), r * np.cos(h), guess), r, h) for r in (60, 95, 130, 165) for h in np.arange(0, 2 * np.pi, np.pi / 12)]
    val, r, h = min(grid)
    q = np.array([r * np.sin(h), r * np.cos(h), guess])
    step = np.array([10, 10, 0.1])
    while step[0] > 0.8:
        better = False
        for j in range(3):
            for sign in (-1, 1):
                t = q.copy()
                t[j] += sign * step[j]
                if 0.02 < t[2] < 4:
                    v = scatter(a, x, y, *t)
                    if v < val:
                        val, q, better = v, t, True
        if not better:
            step = step / 2
    text = f"separation {np.hypot(q[0], q[1]):.0f} mas (east {q[0]:.0f}, north {q[1]:.0f}), brightness ratio {q[2]:.2f}" if val < 0.95 * one else "no second point needed"
    print(f"{label}: {len(x)} strips, chi2 per degree of freedom {one:.2f} with one point, {val:.2f} with two; {text}")
    if name == "random":
        continue
    d = np.loadtxt(os.path.join(HERE, f"light_curves_{name}.csv"), delimiter=",", skiprows=1)
    m, em, b, eb = d[:, 2], d[:, 3], d[:, 4], d[:, 5]
    c = np.average(b, weights=1 / eb ** 2)
    r, er = b - m, np.hypot(em, eb)
    cr = np.average(r, weights=1 / er ** 2)
    print(f"    fixed ratio of both points: chi2 {(((r - cr) / er) ** 2).sum():.0f}")
    print(f"    light curves: {len(d)} epochs, correlation {np.corrcoef(m, b)[0, 1]:.2f}, second point constant: chi2 {(((b - c) / eb) ** 2).sum():.0f} for {len(d) - 1} degrees of freedom")
w, f, v = np.loadtxt(os.path.join(HERE, "desi_j1708.csv"), delimiter=",", skiprows=1).T
for name, lo, hi, side in (("C IV", 5015, 5033, (4961, 5085)), ("N V", 4015, 4036, (4095, 4137)), ("Ly alpha", 3935, 3951, (4095, 4137))):
    k = (w > lo) & (w < hi)
    i = np.where(k)[0][np.convolve(f * v, np.ones(9), "same")[k].argmin()]
    s = slice(i - 4, i + 5)
    if name == "C IV":
        level = np.median(f[((w > 1530 * 3.245) & (w < 1540 * 3.245)) | ((w > 1556 * 3.245) & (w < 1562 * 3.245))])
    else:
        level = np.median(f[(w > side[0]) & (w < side[1])])
    print(f"J1708+1629 {name} trough at {w[i]:.0f} Angstrom: {100 * np.average(f[s], weights=v[s]) / level:.0f} percent of the light left")
for name, rest in (("Mg II 2796", 2796.35), ("Mg II 2803", 2803.53)):
    c = rest * 2.6987
    side = (abs(w - c) > 7) & (abs(w - c) < 45) & (abs(w - 7546.5) > 6) & (abs(w - 7565.9) > 6) & (v > 0)
    line = (abs(w - c) < 5) & (v > 0)
    level = np.polyval(np.polyfit(w[side] - c, f[side], 2, w=v[side] ** 0.5), w[line] - c)
    step = np.gradient(w)[line]
    print(f"J1708+1629 {name} at z 1.698: rest equivalent width {((1 - f[line] / level) * step).sum() / 2.6987:.2f} +- {np.sqrt((step ** 2 / v[line] / level ** 2).sum()) / 2.6987:.2f} Angstrom")
w, f, v = np.loadtxt(os.path.join(HERE, "desi_j1309.csv"), delimiter=",", skiprows=1).T
x = w / 1.848
for name, rest, lo, hi in (("Fe II 2600", 2600.17, 2603, 2613), ("Mg II 2796", 2796.35, 2782, 2793), ("Mg II 2803", 2803.53, 2807, 2816)):
    level = np.median(f[(x > lo) & (x < hi)])
    line = (abs(x - rest) < 2.5) & (v > 0)
    step = np.gradient(x)[line]
    print(f"J1309-0412 {name} at z 0.848: rest equivalent width {((1 - f[line] / level) * step).sum():.2f} +- {np.sqrt((step ** 2 / v[line] / level ** 2).sum()):.2f} Angstrom")
