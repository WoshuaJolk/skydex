#!/usr/bin/env python3
"""Repeats the three-visit test of the 40 eclipsing binary candidates on Roman WFI06 and WFI08.

Needs numpy and pandas. Reads targets.csv, photometry.csv and quiet_stars.csv in this folder.
For each star, with the dip shape as a sum of sines (3, or 6 where two unequal dips are fitted):
  1. The shape from 29-30 November alone must match 17 November (only the average level is free).
  2. The shape from both must match 9-10 November, again with only the average level free.
  3. No other period may fit the three visits about as well.
Then ordinary stars of about the same brightness take the place of each star on 9-10 November. They
may use any period that the first two visits allow, so they get more freedom than the real stars.
"""
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
targets = pd.read_csv(HERE / "targets.csv")
phot = pd.read_csv(HERE / "photometry.csv")
quiet = pd.read_csv(HERE / "quiet_stars.csv")
MIN_R17, MIN_R09, MIN_GAIN09, MIN_GAP, MAX_CHI09 = 0.85, 0.75, 28.0, 30.0, 3.0


def waves(t, period, n):
    a = 2 * np.pi * t / period
    return np.column_stack([f(k * a) for k in range(1, n + 1) for f in (np.cos, np.sin)])


def solve(m, y):
    c = np.linalg.lstsq(m, y, rcond=None)[0]
    return c, float(((y - m @ c) ** 2).sum())


def shape_of_two(a, b, period, n):
    """One shape for 29-30 and 17 November, each with its own level."""
    m = np.r_[np.c_[np.ones(len(a.t)), np.zeros(len(a.t)), waves(a.t, period, n)] / a.e[:, None],
              np.c_[np.zeros(len(b.t)), np.ones(len(b.t)), waves(b.t, period, n)] / b.e[:, None]]
    c, chi2 = solve(m, np.r_[a.y / a.e, b.y / b.e])
    return c[2:], chi2


def score(v, period, shape):
    """Correlation, chi2 gain over a steady star, and chi2, for a fixed shape and a free level."""
    p, w = waves(v.t, period, len(shape) // 2) @ shape, 1 / v.e**2
    flat = (w * (v.y - (w * v.y).sum() / w.sum()) ** 2).sum()
    d = v.y - p
    chi2 = (w * (d - (w * d).sum() / w.sum()) ** 2).sum()
    return float(np.corrcoef(v.y, p)[0, 1]), float(flat - chi2), float(chi2)


class Visit:
    def __init__(self, g):
        self.t, self.y, self.e = (g[k].to_numpy(float) for k in ("day", "change_pct", "error_pct"))


def scan(a, b, v, period, n):
    grid = 1 / np.arange(1 / (period * 1.07), 1 / (period * 0.93), 1 / (16 * 21.0))
    two, third = [], []
    for p in np.append(grid, period):
        s, c = shape_of_two(a, b, p, n)
        two.append(c)
        third.append(score(v, p, s))
    return np.append(grid, period), np.array(two), np.array(third)


def main():
    good = tried = false = 0
    gaps, r9 = [], []
    print(f"{'star':26} {'period d':>9} {'r 17 Nov':>8} {'r 9-10':>7} {'gain':>7} {'chi2/n':>6} {'gap':>6}")
    for s in targets.itertuples():
        g = phot[phot.star == s.star]
        a, b, v = (Visit(g[g.visit == k]) for k in ("nov29", "nov17", "nov09"))
        p, n = s.fit_period_d, int(s.harmonics)
        first = solve(np.c_[np.ones(len(a.t)), waves(a.t, p, n)], a.y)[0][1:]
        r17 = score(b, p, first)[0]
        grid, two, third = scan(a, b, v, p, n)
        allowed = two - two.min() < 25
        spread = max(third[allowed, 2].min() / (len(v.t) - 1), 1.0)
        total = two + third[:, 2] / spread
        r, gain, _ = third[-1]
        gain /= spread
        other = abs(1 / grid - 1 / p) > 0.5 / 21
        gap = total[other].min() - total[-1]
        ok = r17 >= MIN_R17 and r >= MIN_R09 and gain >= MIN_GAIN09 and gap >= MIN_GAP and spread <= MAX_CHI09
        good += ok
        gaps.append(gap)
        r9.append(r)
        print(f"{s.designation:26} {s.period_d:9.6f} {r17:8.3f} {r:7.3f} {gain:7.1f} {spread:6.2f} {gap:6.1f} {'' if ok else 'FAILS'}")
        near = quiet.drop_duplicates("star")
        near = near.iloc[(near.f146_ab - s.f146_ab).abs().argsort()[:6]]
        error = float(np.median(v.e))
        for q in near.star:
            w = quiet[quiet.star == q].assign(error_pct=error)
            _, two_q, third_q = scan(a, b, Visit(w), p, n)
            hit = (two_q - two_q.min() < 25) & (third_q[:, 0] >= MIN_R09) & (third_q[:, 1] >= MIN_GAIN09)
            tried += 1
            false += bool(hit.any())
    print(f"\n{good} of {len(targets)} stars pass; median r on 9-10 November {np.median(r9):.3f}; smallest gap to another period {min(gaps):.1f}")
    print(f"{false} of {tried} tests on ordinary stars pass ({quiet.star.nunique()} stars)")
    raise SystemExit(0 if good == len(targets) else 1)


if __name__ == "__main__":
    main()
