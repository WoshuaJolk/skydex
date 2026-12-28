"""Geocentric astrometric projections for independent future recovery.
Forecasts are approximate, conditional on the linkage and systematic model.
Recompute observer-specific predictions and field coverage for telescope use.
"""

from lastnight import *
import sys


def series(kernel):
    eph = SPK.open(str(kernel))
    dates = pd.date_range("2026-12-27", "2028-12-31", freq="7D")
    t = Time(dates.to_numpy(), format="datetime64", scale="utc").tdb.mjd
    ob = (eph[0, 3].compute(t + 2400000.5) + eph[3, 399].compute(t + 2400000.5)).T / au
    sun = eph[0, 10].compute(t + 2400000.5).T / au
    z, B, _ = fitall()
    ensemble = [z]
    labels = ["base", "cautious", "large_visit", "raw"]
    for err, raw in [
        (Errors(), False),
        (Errors(0.016, 0.014, 0.015, 0.018, 0.012, 0.012), False),
        (Errors(0.012, 0.010, 0.015, 0.015, 0.025, 0.025), False),
        (Errors(webb_group=0.025, webb_common=0.020), True),
    ]:
        data = make_obs(err, raw=raw)
        zm, b, _ = joint(data, z, err)
        ensemble.extend(np.vstack([zm, zm + b.T, zm - b.T]))
    ensemble = np.array(ensemble)
    x, v = ensemble[:, :3].copy(), ensemble[:, 3:].copy()
    times = np.arange(T, t.max() + 12.0, 4.0)
    planet = table(eph, times)
    tracks = np.zeros((len(t), len(ensemble), 3))
    for j in range(0, len(times) - 2, 2):
        m = (t >= times[j]) & (t < times[j + 2])
        if m.any():
            a = known.accel(x, planet[j])
            tracks[m] = sight(x, v, a, (t[m] - times[j])[:, None], ob[m, None, :])
        x, v = advance(x, v, planet[j : j + 3], 8.0)
    assert np.all(norm(tracks) > 0.999)
    reference = tracks[:, 0]
    ra, de = ang(reference)
    _, e, n = axes(ra, de)
    rotation = np.stack([e, n], axis=2)
    el = np.degrees(np.arccos(np.sum(unit(sun - ob) * reference, axis=1)))
    d = pd.DataFrame(
        dict(
            utc_0000=dates.strftime("%Y-%m-%d"),
            ra_icrs_deg=ra,
            de_icrs_deg=de,
            elongation_deg=el,
        )
    )
    span = []
    for i, label in enumerate(labels):
        q = tracks[:, 13 * i + 1 : 13 * i + 14]
        jac = 0.5 * (q[:, 1:7] - q[:, 7:]) * sec @ rotation
        cov = np.swapaxes(jac, 1, 2) @ jac
        w, U = np.linalg.eigh(cov)
        sd = np.sqrt(np.maximum(w, 0.0))
        angle = np.degrees(np.arctan2(U[:, 0, 1], U[:, 1, 1])) % 180
        offset = norm(q[:, 0] - reference) * sec
        if i:
            d[label + "_shift"] = offset
        else:
            d[label + "_minor"] = sd[:, 0]
            d[label + "_PA_E_of_N"] = angle
        d[label + "_major"] = sd[:, 1]
        span.append(offset + 3 * sd[:, 1])
    d["illustrative_radius_arcsec"] = np.max(span, axis=0)
    d.to_csv("projections.csv", index=False, float_format="%.10g")
    print(
        d[d.elongation_deg > 120]
        .iloc[::5][
            [
                "utc_0000",
                "ra_icrs_deg",
                "de_icrs_deg",
                "elongation_deg",
                "base_major",
                "illustrative_radius_arcsec",
            ]
        ]
        .round(5)
        .to_string(index=False)
    )


if __name__ == "__main__":
    series(Path(sys.argv[1]))
