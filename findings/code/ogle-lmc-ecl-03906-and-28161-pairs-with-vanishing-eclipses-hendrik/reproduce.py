"""Eclipse depth of one pair in several time ranges, with the eclipses of the other pair masked (OGLE I band)."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
# star: [(period, phases of both minima, half width of the mask)]
STARS = {
    "ogle-lmc-ecl-03906": ([(10.6361781, (0.554, 0.974), 0.022), (9.9281578, (0.91, 0.39), 0.022)],
                           [(2001, 2003), (2003, 2007), (2007, 2010), (2010, 2012), (2012, 2014), (2014, 2016), (2016, 2025)]),
    "ogle-lmc-ecl-28161": ([(1.0336295, (0.276, 0.778), 0.13), (3.033453, (0.848, 0.296), 0.02)],
                           [(2010, 2011.5), (2011.5, 2013.5), (2014.6, 2019), (2019.5, 2025)]),
}
T0 = 2456000.0  # reference time of the phases


def near(time, period, phases, width):
    """True where the time falls within width (in phase) of one of the minima."""
    phase = (time - T0) / period % 1
    return np.any([np.abs((phase - p + 0.5) % 1 - 0.5) < width for p in phases], axis=0)


for star, (pairs, ranges) in STARS.items():
    time, delta = np.loadtxt(os.path.join(HERE, star + ".csv"), delimiter=",", skiprows=1).T
    year = 2000 + (time - 2451544.5) / 365.25
    for k, (period, phases, mask) in enumerate(pairs):
        other = pairs[1 - k]
        clean = ~near(time, *other)
        core = 0.012
        print(f"{star}, pair with {period} days")
        for a, b in ranges:
            use = clean & (year >= a) & (year < b)
            inside = delta[use & near(time, period, phases, core)]
            outside = delta[use & ~near(time, period, phases, max(mask, 0.03))]
            if inside.size:
                print(f"  {a} to {b}: median depth {np.median(inside) - np.median(outside):6.3f} mag"
                      f" from {inside.size} values, scatter outside {1.4826 * np.median(np.abs(outside - np.median(outside))):.3f}")
