"""Eclipse depth of both pairs in several time ranges, with the other pair masked (OGLE I band)."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = 2456000.0  # reference time of the phases
# star: [(period in days, phase of the deeper minimum, half width used, mask for both minima of this pair)]
STARS = {
    "ogle-lmc-ecl-17989": [(0.86846604, 0.21, 0.018, 0.07), (2.90945511, 0.71, 0.014, 0.04)],
    "ogle-lmc-ecl-06595": [(1.13134875, 0.07, 0.018, 0.07), (2.64970858, 0.81, 0.014, 0.04)],
}
YEARS = [2001, 2004.5, 2009.5, 2012.2, 2014.9, 2017.7, 2020.4, 2025]
rng = np.random.default_rng(1)


def offset(time, period, phase):
    return ((time - T0) / period - phase + 0.5) % 1 - 0.5


for star, pairs in STARS.items():
    time, delta = np.loadtxt(os.path.join(HERE, star + ".csv"), delimiter=",", skiprows=1).T
    year = 2000 + (time - 2451544.5) / 365.25
    for k, (period, phase, half, _) in enumerate(pairs):
        op, of, _, om = pairs[1 - k]
        d = np.abs(offset(time, op, of))
        clean = np.minimum(d, np.abs(d - 0.5)) > om
        print(f"{star}, pair with {period} days")
        for a, b in zip(YEARS[:-1], YEARS[1:]):
            use = clean & (year >= a) & (year < b)
            base = np.median(delta[use])
            inside = delta[use & (np.abs(offset(time, period, phase)) < half)]
            if inside.size < 2:
                continue
            chance = [np.median(rng.choice(delta[use], inside.size)) - base for _ in range(2000)]
            print(f"  {a} to {b}: depth {np.median(inside) - base:6.3f} mag from {inside.size} values,"
                  f" 99 percent of random draws below {np.percentile(chance, 99):.3f}")
