"""How far tides round binary orbits: the law, its rivals and the step finder. Lengths in solar radii."""

import numpy as np

K, R0 = 4.292, 5.168  # frozen; 4.292 * 5.168 solar radii = 0.103 au
AU = 215.032


def reach(radius):
    """Separation at which orbits change from round to eccentric, for the radius of the brighter star."""
    return K * (np.asarray(radius) + R0)


def separation(period_days, total_mass):
    return 4.2083 * (total_mass * np.asarray(period_days) ** 2) ** (1 / 3)


FORMS = {  # name: (function of radius, mass, temperature and constants, starting values)
    "k (R + R0)": (lambda r, m, t, p: p[0] * (r + p[1]), [4, 5]),
    "k R (tides alone, fixed a/R)": (lambda r, m, t, p: p[0] * r, [10]),
    "A R^b": (lambda r, m, t, p: p[0] * r ** p[1], [20, 0.6]),
    "fixed separation": (lambda r, m, t, p: p[0] + 0 * r, [56]),
    "fixed period": (lambda r, m, t, p: separation(p[0], 1.5 * m), [36]),
    "k (R^c + R0)": (lambda r, m, t, p: p[0] * (r ** p[2] + p[1]), [4, 5, 1]),
    "quadratic in log R": (lambda r, m, t, p: np.exp(p[0] + p[1] * np.log(r) + p[2] * np.log(r) ** 2), [3, 0.1, 0.1]),
}
FROZEN = {"k (R + R0)": [K, R0], "k R (tides alone, fixed a/R)": [10.064], "A R^b": [20.374, 0.591], "fixed separation": [56.5], "fixed period": [35.895]}


def bashi_period(teff):
    """Longest period of circular orbits of dwarfs, read as a line between the values of Bashi et al. (2023)."""
    return np.clip(6.5 - 4 * (teff - 5700) / 1100, 0.5, 12)


def find_step(a, e, grid):
    """Least absolute deviation fit of e = inside + (outside - inside) * logistic(ln(a / step) / width)."""
    la, best = np.log(a), (np.inf,)
    for w in (0.08, 0.11, 0.15, 0.2, 0.27):
        for step in grid:
            s = 1 / (1 + np.exp(-(la - np.log(step)) / w))
            lo = np.median(e[s < 0.05]) if (s < 0.05).sum() > 15 else 0.04
            hi = np.median(e[s > 0.95]) if (s > 0.95).sum() > 15 else 0.33
            c = np.mean(np.abs(e - lo - (hi - lo) * s))
            if c < best[0]:
                best = (c, step, w, lo, hi)
    return best


def step_with_error(a, e, grid, draws=20, rng=np.random.default_rng(0)):
    b = find_step(a, e, grid)
    b = find_step(a, e, b[1] * np.exp(np.linspace(-0.15, 0.15, 31)))
    near, r = b[1] * np.exp(np.linspace(-0.35, 0.35, 29)), []
    for _ in range(draws):
        i = rng.integers(0, len(a), len(a))
        r.append(find_step(a[i], e[i], near)[1])
    return b[1], np.std(np.log(r)), b[3], b[4]
