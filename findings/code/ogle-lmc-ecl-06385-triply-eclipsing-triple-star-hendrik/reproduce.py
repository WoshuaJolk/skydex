"""Dips of OGLE-LMC-ECL-06385 since 2015, folded on the outer orbit of 143.3 days (OGLE-IV I band)."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
time, mag, _ = np.loadtxt(os.path.join(HERE, "lightcurve.csv"), delimiter=",", skiprows=1).T
dim = mag - np.median(mag)
late = time > 2457300  # the short eclipses of the inner pair have stopped
time, dim = time[late], dim[late]
START = 2459924.2

low = dim > 0.08
print(f"{low.sum()} of {time.size} values are more than 0.08 mag fainter than normal")
for period in (143.3, 143.3 / 2):
    phase = ((time[low] - START) / period + 0.5) % 1 - 0.5
    days = phase * period
    near = np.abs(days) < 3
    if period > 100:
        half = np.abs((days - 74 + period / 2) % period - period / 2) < 3
        near |= half
    print(f"outer period {period:.1f} d: {near.sum()} of them within 3 days of a crossing")

print("low nights:")
for night in np.unique(np.floor(time[low] + 0.2)):
    pick = low & (np.floor(time + 0.2) == night)
    day = ((time[pick].mean() - START) / 143.3 + 0.25) % 1 * 143.3 - 0.25 * 143.3
    print(f"  {night:.0f}: {pick.sum():3d} values, deepest {dim[pick].max():.2f} mag, day {day:6.1f} of the outer orbit,"
          f" inner phase {time[pick].mean() / 6.470249 % 1:.2f}")

# how often do random periods collect the low nights as well?
nights = np.array([time[low & (np.floor(time + 0.2) == n)].mean() for n in np.unique(np.floor(time[low] + 0.2))])
rng = np.random.default_rng(1)


def spread(times, period):
    """Share of nights inside the two best 6-day windows."""
    day = times % period
    grid = np.arange(0, period, 1.0)
    count = np.array([(np.abs((day - g + period / 2) % period - period / 2) < 3) for g in grid])
    first = count.sum(1).argmax()
    left = ~count[first]
    return (count[first].sum() + (count & left).sum(1).max()) / times.size


print(f"share of low nights in two 6-day windows: {spread(nights, 143.3):.2f}")
trial = [max(spread(rng.choice(np.unique(np.floor(time)), nights.size), p) for p in np.arange(140, 147, 0.5)) for _ in range(300)]
print(f"best share from 300 random draws of observed nights: {max(trial):.2f}")
