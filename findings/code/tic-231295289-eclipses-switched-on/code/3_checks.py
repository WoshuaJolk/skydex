"""Three checks: could eclipses have been missed in 2018 and 2020, do the Gaia velocities show
the orbit, and when are the next eclipses due?

Usage: python 3_checks.py [WORK_FOLDER]
Writes data/missed_eclipse_test.csv, data/gaia_dr4_velocities.csv, data/gaia_periods.csv, data/forecast.csv
"""
import os
import numpy as np
import pandas as pd
from astropy.time import Time
from common import BTJD0, DATA, GAIA0, WORK


def missed():
    """Slide a pair of 3-hour eclipses, 5.98 days apart, through every timing for periods 17.00-17.15 d."""
    lc, rows = pd.read_csv(os.path.join(DATA, "lightcurve_30min.csv")), []
    for s in (3, 4, 30):
        d = lc[(lc.sector == s) & lc.relative_flux.notna()]
        if s == 4:                         # dip after a spacecraft shutdown, seen in other stars too
            d = d[~d.btjd.between(1421.1, 1422.4)]
        t, c = d.btjd.values, d.relative_flux.values
        n = gap = both = 0
        deepest = 0.
        for P in np.arange(17.0, 17.151, .025):
            for p0 in np.arange(0, P, .02):
                seen = []
                for off in (0, 5.98):
                    x = (t - t[0] - p0 - off + P / 2) % P - P / 2
                    m = np.abs(x) < 1.5 / 24
                    seen.append(1 - c[m].mean() if m.sum() >= 4 else None)
                n += 1
                gap += seen[0] is None
                both += seen[0] is None and seen[1] is None
                if seen[0] is not None:
                    deepest = max(deepest, seen[0])
        rows.append(dict(sector=s, primary_observed_pct=round(100 * (1 - gap / n), 1),
                         both_eclipses_hidden_pct=round(100 * both / n, 2), deepest_3h_dip_pct=round(100 * deepest, 2)))
    out = pd.DataFrame(rows)
    out.to_csv(os.path.join(DATA, "missed_eclipse_test.csv"), index=False)
    print("\nCould the eclipses have been missed?\n", out.to_string(index=False), sep="")


def chi2(t, v, e, f):
    """Chi-squared of the best sine wave at each trial frequency."""
    a = 2 * np.pi * f[:, None] * t[None]
    A = np.stack([np.ones_like(a), np.sin(a), np.cos(a)], 2) / e[None, :, None]
    y = v / e
    b = np.linalg.solve(np.einsum("fni,fnj->fij", A, A), np.einsum("fni,n->fi", A, y)[..., None])[..., 0]
    return ((y - np.einsum("fni,fi->fn", A, b)) ** 2).sum(1)


def flat(v, e):
    return (((v - np.average(v, weights=1 / e ** 2)) / e) ** 2).sum()


def velocities():
    d = pd.read_csv(os.path.join(WORK, "gaia_dr4_epoch_rv.csv"))
    d = d[d.radial_velocity.notna() & d.obs_time_rv.notna() & (d.rv_validity_flag.astype(str).str.lower() == "true")]
    t, v = d.obs_time_rv.values, d.radial_velocity.values
    e = np.hypot(d.radial_velocity_error.values, 2.)       # 2 km/s added in quadrature
    pd.DataFrame(dict(transit_id=d.transit_id.astype(str).values, bjd=np.round(t + GAIA0, 5), rv_km_s=v,
                      rv_error_km_s=d.radial_velocity_error.values)).to_csv(os.path.join(DATA, "gaia_dr4_velocities.csv"), index=False)
    f = np.arange(1 / 300, 1 / 1.5, .1 / np.ptp(t))
    c, c0 = chi2(t, v, e, f), flat(v, e)
    best = []
    for i in np.argsort(c):
        if all(abs(1 / f[i] - p) / p > .01 for p, _ in best):
            best.append((round(float(1 / f[i]), 3), round(float(c[i]), 1)))
        if len(best) == 5:
            break
    pd.DataFrame(best, columns=["period_d", "chi2"]).to_csv(os.path.join(DATA, "gaia_periods.csv"), index=False)
    q = 2 * np.pi / best[0][0]
    A = np.c_[np.ones(len(t)), np.sin(q * t), np.cos(q * t)]
    b = np.linalg.lstsq(A / e[:, None], v / e, rcond=None)[0]
    rng, drop, good = np.random.default_rng(3), (c0 - c.min()) / c0, 0
    for _ in range(150):
        p = rng.permutation(len(t))
        s0 = flat(v[p], e[p])
        good += (s0 - chi2(t, v[p], e[p], f[::3]).min()) / s0 >= drop
    print(f"\nGaia DR4: {len(t)} valid velocities, {Time(t.min() + GAIA0, format='jd').iso[:10]} to "
          f"{Time(t.max() + GAIA0, format='jd').iso[:10]}\n  chi2 for a constant velocity {c0:.1f}; five best periods (days, chi2) {best}"
          f"\n  amplitude {np.hypot(b[1], b[2]):.1f} km/s; shuffled data sets that fit as well: {good} of 150")


def forecast():
    """Extend the mean spacing between the last 2025 eclipse and the 2026 one of each kind."""
    d, rows = pd.read_csv(os.path.join(DATA, "eclipses.csv")), []
    for kind, g in d.groupby("eclipse"):
        a, b = g.mid_btjd.values[-2:]
        P = (b - a) / 14                   # 14 orbits between Sectors 97 and 105
        for n in (11, 12, 13):
            rows.append(dict(eclipse=kind, mean_spacing_d=round(P, 4), btjd=round(b + n * P, 2),
                             utc=Time(b + n * P + BTJD0, format="jd").iso[:16], margin_h=9))
    out = pd.DataFrame(rows).sort_values("btjd")
    out.to_csv(os.path.join(DATA, "forecast.csv"), index=False)
    print("\nNext eclipses\n", out.to_string(index=False), sep="")


if __name__ == "__main__":
    missed()
    velocities()
    forecast()
