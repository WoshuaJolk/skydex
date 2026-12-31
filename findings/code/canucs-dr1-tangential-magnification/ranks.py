"""Extrema of order statistics under arbitrary pairing of two arrays.

Input sizes are number of model draws by number of objects. For sorted x,y,
the smallest possible jth order statistic of x + permuted y (j is 1-based)
is the minimum possible maximum of j pairs. Take the j smallest elements
of each array and match opposite ranks. For the largest possible jth order
statistic use the n-j+1 largest elements and maximize their minimum sum.
The two endpoints of an interpolated percentile need not be attained by
the same permutation, so the interpolated interval is conservative.
"""

import numpy as np


def sum_bounds(x, y, j):
    """Bounds for a single order statistic of pairwise sums of pre-sorted vectors."""
    if len(x) != len(y) or not 1 <= j <= len(x):
        raise ValueError("Bad rank or unequal lengths")
    small = (x[:j] + y[:j][::-1]).max(axis=0)
    large = (x[j - 1 :] + y[j - 1 :][::-1]).min(axis=0)
    return small, large


def percentile_bounds(x, y, beta, q):
    """Enclose the linear qth percentile of 1/(1-beta*(x+y)) for every bijection."""
    x, y = np.sort(x, axis=0), np.sort(y, axis=0)
    if not np.all((beta > 0) & (beta * (x[-1] + y[-1]) < 1)):
        raise ValueError("Only the positive branch is monotone on the full interval")
    index = (len(x) - 1) * q / 100
    left = int(np.floor(index))
    right = int(np.ceil(index))
    f = index - left
    u = np.asarray(sum_bounds(x, y, left + 1))
    v = np.asarray(sum_bounds(x, y, right + 1))
    return (1 - f) / (1 - beta * u) + f / (1 - beta * v)


def self_test():
    """Check the sharp ranks and conservative quantile bounds by exhaustive enumeration."""
    from itertools import permutations

    rng = np.random.default_rng(3113377)
    trials = 0
    for n in range(2, 8):
        perm = np.asarray(list(permutations(range(n))))
        for _ in range(12):
            # Keep ties and include negative shears for the radial control.
            x = np.sort(rng.integers(0, 8, n) / 16)
            y = np.sort(rng.integers(-4, 5, n) / 16)
            actual = np.sort(x[None, :] + y[perm], axis=1)
            for j in range(1, n + 1):
                lo, hi = sum_bounds(x, y, j)
                np.testing.assert_equal((lo, hi), (actual[:, j - 1].min(), actual[:, j - 1].max()))
            for q in (16, 50, 84):
                lo, hi = percentile_bounds(x, y, 0.9, q)
                true = np.percentile(1 / (1 - 0.9 * actual), q, axis=1, method="linear")
                if true.min() < lo - 1e-12 or true.max() > hi + 1e-12:
                    raise AssertionError("Percentile bound failed")
            trials += len(perm)
    print("Verified pairing cases", trials)


if __name__ == "__main__":
    self_test()
