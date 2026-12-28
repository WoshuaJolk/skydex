"""check_gaia.py: do Gaia's single measurements show the eclipses that TESS found?

usage:   python check_gaia.py pairs.csv shapes.csv third_stars.csv light_curves.csv.gz gaia_points.csv OUTPUT.csv

For each pair the program
  1. predicts from the shape of the eclipses in TESS and from the clock in pairs.csv how much light is missing at the
     time of each Gaia point (for the pairs with an outer orbit or a drift in third_stars.csv the clock follows it),
  2. fits two numbers to Gaia's points: the light outside the eclipses, and the depth in Gaia divided by the depth in TESS,
  3. repeats this with 5,000 wrong clocks. A wrong clock starts at a random time, and its period is wrong by up to 1 per
     cent (up to 5 orbits over Gaia's years if this is more), so that Gaia's visits fall on random places of the orbit.
     The chance is the share of wrong clocks that fit at least as many errors above zero as the right one,
  4. leaves out Gaia's visits one after the other (a visit: all points less than a day apart).
The result is called
  clear  if the depth is more than 3.5 times its error and the chance is 1 per cent or less,
  once   the same, but without one of the visits less than 2 times the error is left: it hangs on this single visit,
  weak   if the depth is more than 2 times its error and the chance is 5 per cent or less,
  no     otherwise.
Needs Python 3 with numpy and pandas.
"""
import sys

import numpy as np
import pandas as pd

TRIALS = 5000
YEAR = 365.25
MIN_PER_DAY = 1440.0


def eclipse(x, length, edge):
    """Shape of an eclipse, 0 outside and 1 in the middle (Gaia's points last less than a minute)."""
    return np.clip((length / 2 - np.abs(x)) / (edge * length / 2), 0, 1)


def average_curve(row, d):
    """Average light curve in 200 steps of the orbit, for the pairs whose light changes all the time (EB and EW)."""
    level = d.groupby("sector").light.transform("median")
    step = np.round((((d.btjd - row.main_eclipse_bjd_tdb + 2457000) / row.period_d) % 1) * 200).astype(int) % 200
    curve = (d.light / level).groupby(step).median().reindex(range(200)).interpolate(limit_direction="both").values
    curve = np.convolve(np.r_[curve[-1], curve, curve[0]], [0.25, 0.5, 0.25], "valid")
    return curve / np.percentile(curve, 98)


def missing_light(phase, row, shape, curve, second=None):
    """Light that TESS sees missing at these places of the orbit (0 = main eclipse), as a part of the full light.

    second: the same places on the clock of the second eclipse, if it has its own clock.
    """
    if curve is not None:
        return 1 - np.interp(phase % 1, np.arange(201) / 200, np.r_[curve, curve[0]])
    total = np.zeros(np.shape(phase))
    for name, place, p in (("main", 0.0, phase), ("second", row.phase_second, phase if second is None else second)):
        depth = row["depth_%s_pct" % name] / 100
        if name in shape.index and np.isfinite(place) and depth > 0:
            x = ((p - place + 0.5) % 1 - 0.5) * row.period_d
            total = total + depth * eclipse(x, shape.length_h[name] / 24, shape.edge[name])
    return total


def lateness(t, k):
    """Delay of the main and of the second eclipse in days, by the formula in README.txt."""
    both = 0.0
    if np.isfinite(k.light_travel_min):
        e, w = k.eccentricity, np.radians(k.omega_deg)
        mean = 2 * np.pi * (t - (k.closest_approach_bjd_tdb - 2457000)) / k.outer_period_d
        E = mean + e * np.sin(mean)
        for _ in range(60):
            E = E - (E - e * np.sin(E) - mean) / (1 - e * np.cos(E))
        true = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
        true = mean + (true - mean + np.pi) % (2 * np.pi) - np.pi
        light = k.light_travel_min * ((np.cos(E) - e) * np.sin(w) + np.sqrt(1 - e ** 2) * np.sin(E) * np.cos(w))
        j, g = [np.radians(v) if np.isfinite(v) else 0.0 for v in (k.planes_angle_deg, k.planes_omega_deg)]
        flat = true - mean + e * np.sin(true)
        tilted = np.sin(2 * true + 2 * g) + e * np.sin(true + 2 * g) + e / 3 * np.sin(3 * true + 2 * g)
        pull = (1 - 1.5 * np.sin(j) ** 2) * flat + 0.75 * np.sin(j) ** 2 * tilted
        both = light + k.pull_min * (1 - e ** 2) ** -1.5 * pull
    years = (t - k.middle_btjd) / YEAR
    return [(both + k["start_%s_min" % n] + k["rate_%s_min_per_year" % n] * years) / MIN_PER_DAY for n in ("main", "second")]


def fit(light, error, missing):
    """Fits light = level * (1 - ratio * missing) for many clocks at once (one clock per row of missing).

    Scatter beyond Gaia's errors is added to them. Returns the ratio, its error, the level and the scatter.
    """
    f, e2 = light[None, :], error[None, :] ** 2
    extra = np.full((len(missing), 1), 0.003)
    for _ in range(5):
        w = 1 / (e2 + extra ** 2)
        sw = w.sum(1, keepdims=True)
        a, m = (w * f).sum(1, keepdims=True) / sw, (w * missing).sum(1, keepdims=True) / sw
        size = (w * (missing - m) ** 2).sum(1, keepdims=True) + 1e-12
        slope = (w * (missing - m) * (f - a)).sum(1, keepdims=True) / size
        level = a - slope * m
        rest = f - level - slope * missing
        scatter = 1.4826 * np.median(np.abs(rest), axis=1, keepdims=True)
        extra = np.sqrt(np.maximum(scatter ** 2 - np.median(e2), 0.002 ** 2))
    too_large = np.maximum(1, (np.clip(rest ** 2 * w, 0, 25)).sum(1, keepdims=True) / max(light.size - 2, 1))
    return (-slope / level)[:, 0], (np.sqrt(too_large / size) / level)[:, 0], level[:, 0], extra[:, 0]


def test(row, shape, curve, orbit, points, trials=TRIALS):
    t, light, error = points.btjd.values, points.light.values, points.error.values
    period, start = row.period_d, row.main_eclipse_bjd_tdb - 2457000
    late, late_second = lateness(t, orbit) if orbit is not None else (0 * t, 0 * t)
    phase = ((t - late - start) / period) % 1
    apart = (late - late_second) / period               # the second eclipse may have its own clock
    missing = missing_light(phase, row, shape, curve, phase + apart)
    ratio, ratio_error, level, extra = (v[0] for v in fit(light, error, missing[None, :]))
    seen_at = ratio / ratio_error if missing.max() > 0 else 0.0
    # wrong clocks
    rng = np.random.default_rng(row.no)
    most = max(0.01, 5 * period / np.ptp(t))
    better = 0
    for _ in range(trials // 1000):
        wrong = rng.uniform(-most, most, (1000, 1))
        p = (t[None, :] / (period * (1 + wrong)) + rng.random((1000, 1))) % 1
        m = missing_light(p, row, shape, curve, p + apart)
        k, ek, _, _ = fit(light, error, m)
        better += np.sum((k / ek >= seen_at) & (m.max(1) > 0))
    chance = (better + 1) / (trials + 1)
    # points in the deeper half of the main and of the second eclipse, and visits
    x = np.abs((phase + apart - row.phase_second + 0.5) % 1 - 0.5) if np.isfinite(row.phase_second) else np.full(len(t), 9.0)
    near_main = np.abs((phase + 0.5) % 1 - 0.5) <= x
    full = [missing_light(np.array([v]), row, shape, curve)[0] if np.isfinite(v) else np.nan for v in (0.0, row.phase_second)]
    deep_main = near_main & (missing > 0.5 * full[0])
    deep_second = ~near_main & (missing > 0.5 * full[1]) if np.isfinite(full[1]) else np.zeros(len(t), bool)
    order = np.argsort(t)
    visit = np.zeros(len(t), int)
    visit[order] = np.r_[0, np.cumsum(np.diff(t[order]) > 1)]
    least = seen_at
    for v in np.unique(visit[missing > 0.1 * full[0]]):
        k = visit != v
        if missing[k].max() > 0:
            a, ea, _, _ = fit(light[k], error[k], missing[None, k])
            least = min(least, a[0] / ea[0])
        else:
            least = 0.0
    if seen_at > 3.5 and chance <= 0.01:
        answer = "clear" if least >= 2 else "once"
    else:
        answer = "weak" if seen_at > 2 and chance <= 0.05 else "no"
    return dict(no=row.no, points=len(t), points_main=int(deep_main.sum()), points_second=int(deep_second.sum()),
                visits_in_eclipse=len(np.unique(visit[deep_main | deep_second])), ratio=ratio, ratio_error=ratio_error,
                depth_pct=ratio * row.depth_main_pct, depth_error=ratio_error * row.depth_main_pct, chance_pct=100 * chance,
                depth_over_error=seen_at, without_best_visit=least, level=level, extra_scatter=extra, answer=answer)


def main():
    pairs = pd.read_csv(sys.argv[1], dtype={"gaia_dr4": str, "gaia_dr3": str})
    shapes = pd.read_csv(sys.argv[2]).set_index(["no", "eclipse"])
    orbits = pd.read_csv(sys.argv[3], dtype={"gaia_dr4": str}).set_index("no")
    wide = set(pairs.no[pairs.type != "EA"])
    curves = {no: d for no, d in pd.read_csv(sys.argv[4]).groupby("no") if no in wide}
    points = pd.read_csv(sys.argv[5])
    points = points[points.used == 1]
    out = []
    for row in pairs.itertuples(index=False):
        row = pd.Series(row._asdict())
        if row.no not in set(points.no):
            continue
        curve = average_curve(row, curves[row.no]) if row.type != "EA" else None
        orbit = orbits.loc[row.no] if row.no in orbits.index and np.isfinite(orbits.start_main_min[row.no]) else None
        shape = shapes.loc[row.no] if row.type == "EA" else pd.DataFrame()
        out.append(test(row, shape, curve, orbit, points[points.no == row.no]))
        print("no. %d: %s, depth in Gaia %.1f +- %.1f per cent, chance %.2f per cent" % (row.no, out[-1]["answer"], out[-1]["depth_pct"], out[-1]["depth_error"], out[-1]["chance_pct"]), flush=True)
    pd.DataFrame(out).round(4).to_csv(sys.argv[6], index=False)


if __name__ == "__main__":
    main()
