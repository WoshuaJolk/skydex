"""The flare fading law, the published rivals, and the baseline step that every formula is passed through."""

import numpy as np
from scipy.special import erfc

EDGES = np.r_[0.05, np.linspace(0.15, 0.95, 9), 1.1, 1.3, 1.5, 1.75, 2, 2.3, 2.6, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 9, 10, 12, 14, 16, 18, 20]
MID = np.sqrt(EDGES[1:] * EDGES[:-1])
DECAY = 0.81  # share of the full width at half maximum that lies after the peak
C0 = 1.91  # the one constant of the law: the power for a flare 6 minutes wide


def power(fwhm_min, c=C0, p=0.5):
    return c * (fwhm_min / 6.0) ** p


def curve(n):
    """Height against time after the peak, in units of the full width at half maximum."""
    tau = DECAY / (2 ** (1 / n) - 1)
    return lambda x: (1 + x / tau) ** -n


def law(minutes_after_peak, fwhm_min):
    """Share of the peak brightness that is left."""
    return curve(power(fwhm_min))(np.asarray(minutes_after_peak) / fwhm_min)


def mendoza(x):
    a, b, c, d1, d2, f1 = 0.9687734504375167, -0.251299705922117, 0.22675974948468916, 0.15551880775110513, 1.2150539528490194, 0.12695865022878844
    part = lambda f, d: f * np.exp(-d * x + (b / c + d * c / 2) ** 2) * erfc((b - x) / c + c * d / 2)
    return 0.5 * np.sqrt(np.pi) * a * c * (part(f1, d1) + part(1 - f1, d2))


RIVALS = {  # published constants, unchanged; the last two were fitted to our training flares
    "Davenport+ 2014": lambda x: 0.689 * np.exp(-1.6 * x) + 0.303 * np.exp(-0.2783 * x),
    "Tovar Mendoza+ 2022": mendoza,
    "Seli+ 2025 (3000-3500 K)": lambda x: 0.511 * np.exp(-1.675 * x) + 0.489 * np.exp(-0.441 * x),
    "Aizawa+ 2022": lambda x: np.where(x < 0.23, 1, 0.85 * np.exp(-1.28 * x) + 0.15 * np.exp(-0.080 * x)),
    "one exponential": lambda x: np.exp(-np.log(2) / DECAY * x),
    "one power, 7/4 (1 constant)": curve(1.75),
    "two exponentials, refitted (4)": lambda x: 0.752 * np.exp(-1.086 * x) + 0.214 * np.exp(-0.197 * x),
}


class Pipeline:
    """Passes a noise-free flare through the measurement: a parabola is fitted to the light 3 widths before
    and 22 widths after the peak and subtracted. A slow tail reaches the second window, so part of it is lost."""

    def __init__(self, widths):
        self.steps = []
        for w in widths:
            span = max(60, 3 * w) / w
            x = np.arange(-3 - span, 22 + span, 1 / (3 * w))
            base, z = (x <= -3) | (x >= 22), x / 22
            V = np.vander(z, 3)
            fit = np.zeros((3, len(x)))
            fit[:, base] = np.linalg.pinv(V[base])
            clean = np.eye(len(x)) - V @ fit
            grid = np.linspace(0, 20, 4001)
            k = np.digitize(grid, EDGES) - 1
            i = np.clip(np.searchsorted(x, grid, side="right") - 1, 0, len(x) - 2)
            u = (grid - x[i]) / (x[i + 1] - x[i])
            B = np.zeros((len(MID), len(x)))
            for b in range(len(MID)):
                j = k == b
                np.add.at(B[b], i[j], (1 - u[j]) / j.sum())
                np.add.at(B[b], i[j] + 1, u[j] / j.sum())
            M = B @ clean
            before = x < 0
            self.steps.append((M[:, ~before], x[~before], M[:, before] @ np.exp(-0.5 * (x[before] / 0.18) ** 2)))

    def __call__(self, shape):
        return np.mean([M @ shape(x) + rise for M, x, rise in self.steps], 0)
