"""Reproduce independent eclipse fits and short-term predictions."""

import argparse
from pathlib import Path
import numpy as np
from aperture import summarize
from eclipses import PARENT, data, date, depth, impact, model, predict, rows, write
from solve import Fit, solve

PARAM_NAMES = (
    "P1,e1,w1,i1,tau1,P2,e2,w2,i2,tau2,node2,q1,q2,M_inner,rA,rB,uA,uB,fA,fB,v".split(
        ","
    )
)
HERE = Path(__file__).resolve().parent
DEFAULT = HERE.parents[3] / "code" / PARENT


def experiments(sector):
    yield from (
        Fit("base"),
        Fit("test", cutoff=95),
        Fit("pre", pre=True),
        Fit("table-q", q="table"),
        Fit("pre-q", q="table", pre=True),
        Fit("sb2", q="sb2"),
        Fit("linear", limb=0.0),
        Fit("strong", limb=0.4),
        Fit("short", exposure=10.0),
        Fit("long", exposure=30.0),
        Fit("outer", delay="outer"),
        Fit("cal1", calibration=0.01),
        Fit("cal8", calibration=0.08),
        Fit("weak", scale=2),
        Fit("time", timing=0.25),
        Fit("profile", profiles=0.5),
    )
    # Consecutive sets of six observed sectors. Never discard only one
    # eclipse if there are same-sector points with shared calibration.
    for block in np.array_split(np.unique(sector), 7):
        yield Fit(f"omit{block[0]}-{block[-1]}", exclude=tuple(block))


def predictions(y, fit):
    # Rough ephemeris in the parent finding identifies the cycle only.
    n = np.arange(1, 47)
    t = 61039.6812 + 10.2621 * n
    p = predict(y, t, exact=True, delay=fit.delay)
    assert np.all((p[:, 3] < 0) & (abs(p[:, 0] - t) < 0.4))
    b = impact(p, y)
    d = depth(p, y)
    return [
        dict(
            fit=fit.name,
            cycle=int(i),
            mjd_bary=r[0],
            barycentric_calendar=date(r[0]),
            separation_sum_radii=z,
            model_mmag=m,
        )
        for i, r, z, m in zip(n, p, b, d)
    ]


def diagnostics(obs, y, fit):
    t, sec, sectors, mag, j, h, loss = obs
    sel = (sectors <= fit.cutoff) & ~np.isin(sectors, fit.exclude)
    p = predict(y, t, exact=True, delay=fit.delay)
    assert np.array_equal(p[:, 3] > 0, sec)
    residual = (p[:, 0] - t) * 1440
    return dict(
        n_timing=int(sel.sum()),
        n_bins=int(sel[j].sum()),
        train_timing_rms_min=np.mean(residual[sel] ** 2) ** 0.5,
        test_timing_max_min=max(abs(residual[~sel]), default=""),
    )


def validation(obs, y, folder, output):
    t, sec, sectors, mag, j, h, loss = obs
    p = predict(y, t, exact=True)
    test = sectors > 95
    d = depth(p, y)
    events = []
    for i in np.flatnonzero(test):
        idx = j == i
        offsets = h[idx] + 24 * (t[i] - p[i, 0])
        pred = model(p, sec, j[idx], offsets, y)
        events.append(
            dict(
                sector=sectors[i],
                mjd_mid=t[i],
                dt_model_minus_obs_min=(p[i, 0] - t[i]) * 1440,
                observed_mmag=1000 * mag[i],
                predicted_mmag=d[i],
                residual_flux_rms_ppt=np.mean((pred - loss[idx]) ** 2) ** 0.5 * 1000,
            )
        )
    write(output, "holdout.csv", events)
    err = np.array([e["predicted_mmag"] - e["observed_mmag"] for e in events])
    print("Last nine, depth MAE/max (mmag)", np.mean(abs(err)), max(abs(err)))
    print(
        "Largest held-out timing residual (min)", max(abs(p[test, 0] - t[test])) * 1440
    )
    tab = [
        r
        for r in rows(folder, "atlas_images.csv")
        if r["eclipse"].startswith("61060_main") and r["in_eclipse"] == "1"
    ]
    assert len(tab) == 8
    pred = predict(y, [61060.205], exact=True)
    offset = (np.array([float(r["mjd_bary"]) for r in tab]) - pred[0, 0]) * 24
    calculated = model(
        pred, np.array([False]), np.zeros(len(tab), dtype=int), offset, y, 0.5, 1
    )
    print(
        "Jan 20 ATLAS, observed c / predicted TESS average (mmag)",
        np.mean([float(r["fainter_mag"]) for r in tab]) * 1e3,
        np.mean(-2500 * np.log10(1 - calculated)),
    )
    tab = [
        r
        for r in rows(folder, "tess_second_eclipse_2025.csv")
        if r["photometry"] == "SPOC"
    ]
    times = [float(r["mjd_bary"]) for r in tab]
    pred = predict(y, times, exact=True)
    assert np.all(pred[:, 3] > 0)
    results = []
    for row, pi, bi, di in zip(tab, pred, impact(pred, y), depth(pred, y)):
        results.append(
            dict(
                sector=row["sector"],
                mjd_sample=row["mjd_bary"],
                mjd_model=pi[0],
                b=bi,
                predicted_peak_mmag=di,
                sampled_mmag=1000 * float(row["fainter_mag"]),
                empty95_mmag=1000 * float(row["empty_places_95pct_mag"]),
            )
        )
    write(output, "secondary.csv", results)


def run(folder, output, *, cache=None, check=lambda: None):
    output.mkdir(exist_ok=True, parents=True)
    summarize(HERE, output)
    obs = data(folder)
    table = []
    forecast = []
    known = (
        {} if cache is None else {r["name"]: r for r in rows(cache.parent, cache.name)}
    )
    for fit in experiments(obs[2]):
        check()
        if fit.name in known:
            r = known[fit.name]
            y = np.array([float(r[name]) for name in PARAM_NAMES])
            score = float(r["weighted_ss"])
        else:
            y, score = solve(obs, fit, check)
        diagnostic = diagnostics(obs, y, fit)
        table.append(
            dict(
                name=fit.name,
                weighted_ss=score,
                **diagnostic,
                **dict(zip(PARAM_NAMES, y)),
            )
        )
        events = predictions(y, fit)
        forecast.extend(events)
        peak = events[20]["separation_sum_radii"]
        rebound = events[22]["separation_sum_radii"]
        print(
            f"{fit.name:>12}  k={y[15] / y[14]:.5f}  b3={peak:.5f}  b23={rebound:.5f}  depth23={events[22]['model_mmag']:.3f} mmag",
            flush=True,
        )
        write(output, "solutions.csv", table)
        write(output, "forecast.csv", forecast)
        if fit.name == "test":
            validation(obs, y, folder, output)
        if fit.name == "base":
            t = obs[0]
            p = predict(y, t, exact=True)
            fast = predict(y, t)
            high = predict(y, t, exact=True, epsilon=1e-11)
            for label, comparison in [("optimizer", fast), ("epsilon=1e-11", high)]:
                print(
                    label,
                    "max difference (seconds, combined-radii units)",
                    np.max(abs(comparison[:, 0] - p[:, 0])) * 86400,
                    np.max(abs(impact(comparison, y) - impact(p, y))),
                )
    for day in (21, 23, 36):
        events = [e for e in forecast if e["cycle"] == day]
        print(events[0]["barycentric_calendar"])
        for name in ["separation_sum_radii", "model_mmag", "mjd_bary"]:
            vals = [e[name] for e in events]
            print(name, len(vals), "min/base/max", min(vals), vals[0], max(vals))
    aug3 = np.array([e["separation_sum_radii"] for e in forecast if e["cycle"] == 21])
    aug23 = np.array([e["separation_sum_radii"] for e in forecast if e["cycle"] == 23])
    print("Aug 3 to Aug 23 inward motion", min(aug3 - aug23), max(aug3 - aug23))
    print(
        "Miss then return in",
        np.sum((aug3 >= 1) & (aug23 < 1)),
        "of",
        len(aug3),
        "fits",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parent", type=Path, default=DEFAULT)
    parser.add_argument(
        "--output", type=Path, default=Path("tic167692429-reproduction")
    )
    parser.add_argument(
        "--saved",
        action="store_true",
        help="Evaluate the supplied solutions without refitting the orbits",
    )
    args = parser.parse_args()
    run(args.parent, args.output, cache=HERE / "solutions.csv" if args.saved else None)
