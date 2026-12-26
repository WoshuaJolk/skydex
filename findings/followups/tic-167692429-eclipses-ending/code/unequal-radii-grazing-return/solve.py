"""Fit the apparent eclipse times and flux profiles. Each experiment refits."""

from dataclasses import dataclass
import numpy as np
from scipy.optimize import least_squares
from eclipses import model, predict

# Rounded central values from Borkovits et al. 2020 Table 4.
POST = [
    10.26276,
    0.1734,
    288.35,
    85.731,
    58320.6874,
    331.50,
    0.55749,
    0.89,
    85.68,
    58611.987,
    -27.26,
    1.005,
    0.337,
    2.579,
]
PRE = [
    10.26286,
    0.1723,
    288.47,
    85.796,
    58320.6908,
    331.45,
    0.55730,
    0.79,
    85.50,
    58611.902,
    -27.43,
    0.993,
    0.341,
    2.792,
]
WIDTH_POST = [
    0.001,
    0.00085,
    0.11,
    0.038,
    0.0031,
    0.31,
    0.00072,
    0.18,
    0.23,
    0.078,
    0.14,
    0.02,
    0.002,
    0.12,
]
WIDTH_PRE = [
    0.001,
    0.001,
    0.14,
    0.055,
    0.004,
    0.31,
    0.00082,
    0.19,
    0.29,
    0.104,
    0.16,
    0.003,
    0.003,
    0.04,
]


@dataclass(frozen=True)
class Fit:
    name: str
    pre: bool = False
    cutoff: int = 98
    exclude: tuple = ()
    limb: float = 0.25
    ratio_prior: float = 0.20
    calibration: float = 0.04
    exposure: float = 20.0
    delay: str = "stars"
    timing: float = 0.5
    q: str = "free"
    scale: float = 1.0
    profiles: float = 1.0


def setup(config):
    if config.pre:
        center, width = PRE, WIDTH_PRE
    else:
        center, width = POST, WIDTH_POST
    # Last six fit variables: sum and ratio of radii, two linear LD terms,
    # two fractional fluxes. The quadratic LD term is varied between fits.
    center = np.array(center + [0.1323, 1.0, 0.32, 0.32, 0.46, 0.44])
    width = np.array(width + [0.002, config.ratio_prior, 0.12, 0.12, 0.15, 0.15])
    if config.q == "free":
        width[11] = 0.10
    elif config.q == "sb2":
        center[11] = 65.0459673579234 / 71.83993648484112
        width[11] = 0.03
    else:
        assert config.q == "table"
    width[1:14] *= config.scale
    return center, width


def decode(x, center, width, config):
    y = center + width * x
    total, k = y[14:16]
    y[14] = total / (1 + k)
    y[15] = total - y[14]
    return np.r_[y, config.limb]


def sector_scale(fit, loss, sector, err, calibration):
    # Ridge solution for one multiplicative scale per sector on flux losses.
    num = np.bincount(sector, fit * (loss - fit) / err**2)
    den = np.bincount(sector, fit**2 / err**2)
    return num / (den + 1 / calibration**2)


def solve(obs, config, check_stop=lambda: None):
    t, sec, n, mag, j, h, loss = obs
    keep = (n <= config.cutoff) & ~np.isin(n, config.exclude)
    use = keep[j]
    j, h, loss = j[use], h[use], loss[use]
    sector = n[j]
    err = (0.0006 + 0.004 * mag[j]) * 4 * config.profiles
    center, width = setup(config)
    memo = {}

    def res(x, timing_only=False):
        check_stop()
        y = decode(x, center, width, config)
        key = y[:14].tobytes()
        if key not in memo:
            if len(memo) > 32:
                memo.clear()
            memo[key] = predict(y, t[keep], delay=config.delay)
        p = memo[key]
        er = (p[:, 0] - t[keep]) * 1440 / config.timing
        if timing_only:
            return np.r_[x[1:], er]
        full = np.zeros((len(t), 4))
        full[keep] = p
        fit = model(full, sec, j, h, y, config.exposure)
        corr = sector_scale(fit, loss, sector, err, config.calibration)
        return np.r_[
            x[1:],
            er,
            (fit * (1 + corr[sector]) - loss) / err,
            corr / config.calibration,
        ]

    def jac(x, mask, timing_only):
        d = 0.0002
        r0 = res(x, timing_only)
        return np.column_stack(
            [(res(x + h, timing_only) - r0) / d for h in np.eye(x.size)[mask] * d]
        )

    # The rounded osculating P does not phase-connect these data under this
    # convention. Start .004 d longer to land in the right cycle, then leave
    # that period entirely unpenalized in both stages.
    x = np.zeros(20)
    x[0] = 4.0
    first = np.arange(14)

    def extend(xx):
        return np.r_[xx, np.zeros(6)]

    fit = least_squares(
        lambda xx: res(extend(xx), True),
        x[first],
        jac=lambda xx: jac(extend(xx), first, True),
        ftol=1e-6,
        max_nfev=20,
    )
    assert fit.success
    x[first] = fit.x
    x[15] = (0.80 - center[15]) / width[15] if config.ratio_prior > 0.05 else 0.0
    if x[15] != 0.0:
        x[18:] = ([0.59, 0.34] - center[18:]) / width[18:]
    lo = np.full_like(x, -np.inf)
    hi = np.full_like(x, np.inf)
    for i, left, right in [
        (11, 0.65, 1.3),
        (14, 0.10, 0.16),
        (15, 0.50, 1.50),
        (16, 0.0, 1.0 - config.limb),
        (17, 0.0, 1.0 - config.limb),
        (18, 0.05, 0.90),
        (19, 0.05, 0.90),
    ]:
        lo[i] = (left - center[i]) / width[i]
        hi[i] = (right - center[i]) / width[i]
    full = least_squares(
        res,
        x,
        jac=lambda xx: jac(xx, np.arange(20), False),
        bounds=(lo, hi),
        ftol=1e-6,
        max_nfev=24,
    )
    if not full.success:
        raise RuntimeError((config.name, full.message))
    y = decode(full.x, center, width, config)
    return y, 2 * full.cost
