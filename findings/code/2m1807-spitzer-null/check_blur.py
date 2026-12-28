#!/usr/bin/env python3
"""Does the 2018 dip of 2M1807+5015 fall on a blur of the star's image?

Needs only numpy. Reads light_curve_2018.csv and light_curve_2019.csv next to this file:
  t         BJD_TDB - 2458000, middle of a 129.4 s cube
  block     observing block (see blocks.csv for the AOR keys)
  x, y      position of the star on the chip, pixels
  flux_A/B  flux change in ppm, light curves A and B, instrument effects and rotation removed;
            B was also fitted for image width, which removes only about half of a simulated blur
  width_x/y extra variance of the star's image, 1e-6 px^2, measured from the image alone
  use       1 if the cube was searched for planets, or lies within 40 min of the dip

The raw width also changes with the star's position on the pixel, which matters in 2019 blocks where the star
drifts. So in each block a cubic polynomial in x, y and a slow trend are removed before half hours are compared,
and they are ranked by significance: the change in width over its scatter in the same block. By size alone the dip's
half hour is not first. Some 2019 half hours change more, in blocks with a larger scatter, and on average show no dip.

  python3 check_blur.py           print the numbers
  python3 check_blur.py --plot    also save dip_and_blur.png (needs matplotlib)
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = 447.5095            # middle of the dip
HALF = 0.25 / 24         # half of a half-hour window, days


def load():
    rows = [np.genfromtxt(os.path.join(HERE, "light_curve_%d.csv" % run), delimiter=",", names=True) for run in (2018, 2019)]
    return {k: np.concatenate([r[k] for r in rows]) for k in rows[0].dtype.names}


def in_minus_out(d, key):
    """mean inside the half hour minus mean of the same block 25 min to 3 h away, and its white-noise error"""
    dt = np.abs(d["t"] - T0)
    ok = np.isfinite(d[key])
    a = d[key][ok & (dt < HALF)]
    b = d[key][ok & (dt > 25 / 1440.0) & (dt < 3 / 24.0)]
    return a.mean() - b.mean(), b.std(ddof=1) * np.sqrt(1.0 / len(a) + 1.0 / len(b))


def flatten(t, x, y, v, degree=3, knot_hours=3.0):
    """remove a polynomial in position and a slow trend; clip single bad cubes"""
    x, y = x - x.mean(), y - y.mean()
    pos = np.stack([x ** i * y ** j for i in range(degree + 1) for j in range(degree + 1 - i) if i + j], 1)
    h = (t - t[0]) * 24
    knots = np.linspace(0, h[-1], int(h[-1] / knot_hours) + 2)
    slow = np.maximum(0, 1 - np.abs(h[:, None] - knots) / (knots[1] - knots[0]))
    A = np.c_[pos / pos.std(0), slow]
    good = np.ones(len(t), bool)
    for _ in range(6):
        r = v - A @ np.linalg.lstsq(A[good], v[good], rcond=None)[0]
        mid = np.median(r[good])
        s = 1.4826 * np.median(np.abs(r[good] - mid))
        good = np.abs(r - mid) < 4 * s
    return np.clip(r, -6 * s, 6 * s)


def rank(d, v):
    """the half hours of both runs with enough data (674): time, mean flattened width in units of the scatter
    of such means in its block, and the same in 1e-6 px^2"""
    out = []
    for b in np.unique(d["block"]):
        m = (d["block"] == b) & (d["use"] == 1)
        if m.sum() < 150:
            continue
        t = d["t"][m]
        r = flatten(t, d["x"][m], d["y"][m], v[m])
        first = t[0] + HALF
        if t[0] < T0 < t[-1]:
            first = T0 - np.floor((T0 - t[0]) * 48) / 48
        w = [(c, r[np.abs(t - c) < HALF].mean()) for c in np.arange(first, t[-1], 1 / 48.0) if (np.abs(t - c) < HALF).sum() >= 10]
        w = np.array(w)
        mid = np.median(w[:, 1])
        out.append(np.c_[w[:, 0], (w[:, 1] - mid) / (1.4826 * np.median(np.abs(w[:, 1] - mid))), w[:, 1] - mid])
    return np.concatenate(out)


def main():
    d = load()
    print("Inside the half hour around BJD TDB %.4f, minus the hours around it (errors: white noise only)" % (2458000 + T0))
    for key, unit in (("flux_A", "ppm"), ("flux_B", "ppm"), ("width_x", "1e-6 px^2"), ("width_y", "1e-6 px^2")):
        print("  %-8s %+7.0f +- %4.0f %s" % ((key,) + in_minus_out(d, key) + (unit,)))
    for name, v in (("width_y", d["width_y"]), ("width_x + width_y", d["width_x"] + d["width_y"])):
        w = rank(d, v)
        k = np.argmin(np.abs(w[:, 0] - T0))
        o = np.argsort(-w[:, 1])
        nxt = [i for i in o if i != k][0]
        print("%s: by significance the dip's half hour ranks %d of %d, at %.1f sigma; the next best has %.1f sigma (t = %.2f)"
              % (name, 1 + int((w[:, 1] > w[k, 1]).sum()), len(w), w[k, 1], w[nxt, 1], w[nxt, 0]))
        big = w[w[:, 2] > w[k, 2]]
        print("  by size alone it ranks %d; the larger changes reach at most %.1f sigma" % (1 + len(big), big[:, 1].max() if len(big) else 0))
    if "--plot" in sys.argv:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        m = np.abs(d["t"] - T0) < 3 / 24.0
        fig, ax = plt.subplots(2, 1, sharex=True, figsize=(7, 5), layout="constrained")
        for a, v, lab in ((ax[0], d["flux_A"], "Flux change (ppm)"), (ax[1], d["width_x"] + d["width_y"], "Extra image width\n(1e-6 px$^2$)")):
            x, y = 1440 * (d["t"][m] - T0), v[m]
            n = len(x) // 5 * 5
            a.axvspan(-15, 15, color="0.9", lw=0)
            a.plot(x, y, ".", color="0.7", ms=3)
            a.plot(x[:n].reshape(-1, 5).mean(1), y[:n].reshape(-1, 5).mean(1), "ko-", ms=4, lw=1)
            a.set_ylabel(lab)
        ax[1].set_xlabel("Minutes from BJD TDB %.4f" % (2458000 + T0))
        fig.savefig(os.path.join(HERE, "dip_and_blur.png"), dpi=150)


if __name__ == "__main__":
    main()
