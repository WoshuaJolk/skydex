"""Check the source comparison from differential photometry and sky offsets.

Run with Python 3 and NumPy. This does not fit the TESS timing or images anew.
"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def table(name):
    with (HERE / (name + ".csv")).open() as handle:
        return list(csv.DictReader(handle))


def col(rows, name):
    return np.array([float(r[name]) if r[name] else np.nan for r in rows])


def template(t, entry):
    period = float(entry["fit_period_d"])
    epoch = float(entry["fit_btjd_tdb"])
    duration = float(entry["duration_h"])
    ingress = float(entry["ingress_fraction"]) * duration
    cycle = np.rint((t - epoch)/period).astype(int)
    hours = 24 * ((t - epoch) - cycle * period)
    x = np.clip((duration/2 - np.abs(hours))/ingress, 0, 1)
    return x, hours, cycle


def fit(x, y, night, nuisance=None):
    """Least squares with one column per nuisance term and a night jackknife."""
    if nuisance is None:
        nuisance = np.ones((len(x), 1))
    design = np.column_stack((nuisance, x))

    def estimate(use):
        a = design[use]
        if np.linalg.matrix_rank(a) < design.shape[1]:
            raise ValueError("Inadequate coverage for this fit")
        return np.linalg.lstsq(a, y[use], rcond=None)[0][-1]

    keep = np.isfinite(y)
    z = estimate(keep)
    jk = [estimate(keep & (night != n)) for n in np.unique(night[keep])]
    return z, np.std(jk) * np.sqrt(len(jk) - 1)


def west(entry):
    rows = table("gaia2824")
    t = col(rows, "btjd_tdb")
    x, h, _ = template(t, entry)
    night = np.floor(t - .5)
    print("Gaia 2824", len(t), "matched visits,", sum(x > 0), "inside")
    for field, expected in [("west_minus_target", 109.42), ("west_minus_south", 107.05),
                            ("target_minus_south", -2.24)]:
        y = col(rows, field + "_mmag")
        amp, se = fit(x, y, night)
        print(field, f"{amp:.2f} +/- {se:.2f} mmag")
        np.testing.assert_allclose(amp, expected, atol=.015)
    for key in ["strict_pair", "after_dr3"]:
        use = col(rows, key) == 1
        print(key, int(sum(use)), "inside", sum(x[use] > 0))
    z = table("ztf2824")
    g = np.array([r["filter"] == "zg" for r in z])
    a = col(z, "airmass")
    a -= np.median(a)
    base = np.column_stack((g, ~g, a*g, a*~g))
    x, _, _ = template(col(z, "btjd_tdb"), entry)
    y = col(z, "west_minus_target_mmag") - .5*col(z, "south_minus_target_mmag")
    amp, se = fit(x, y, col(z, "night_mjd"), base)
    print("ZTF west minus mean of target and south", f"{amp:.2f} +/- {se:.2f} mmag")
    np.testing.assert_allclose([amp, se], [111.17, 17.83], atol=.015)
    print("Flux loss (%)", round(100 * (1 - 10**(-.4 * amp / 1000)), 2))


def northeast(entry):
    rows = table("gaia3062")
    _, h, cycle = template(col(rows, "btjd_tdb"), entry)
    inside = np.abs(h) < float(entry["duration_h"])/2
    values = col(rows, "northeast_minus_target_mmag")
    shifts = [np.median(values[inside & (cycle == n)]) for n in np.unique(cycle[inside])]
    print("Gaia 3062", len(rows), "paired visits,", sum(inside), "inside,",
          int(col(rows, "strict_pair")[inside].sum()), "strict inside")
    print("Changes by cycle in mmag", np.round(shifts, 2))
    if len(shifts) != 5 or min(shifts) <= 0:
        raise ValueError("Recheck the five cycles")


if __name__ == "__main__":
    first, second = table("catalog")
    for field in [first, second]:
        r = [v for v in table("positions") if v["toi"] == field["toi"]]
        wins = col(r, "to_binary_arcsec") < col(r, "to_target_arcsec")
        print("TOI", field["toi"], "nearer binary", sum(wins), "/", len(r))
        if sum(wins) != int(field["closer_to_binary"]) or len(r) != int(field["sectors"]):
            raise ValueError("Check sector assignments")
    west(first)
    northeast(second)
