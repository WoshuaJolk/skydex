"""High-precision event times and disk overlap using the receiver-time solution."""

from datetime import datetime
import numpy as np
import pandas as pd
import spiceypy as sp
from scipy.optimize import brentq, minimize_scalar
from double import DATA, OUT, EPOCH, AU, DAY, PLANETS, RS, Receiver, stars, year, date

ID = "33727794061085696"
M, E, L = "Mercury", "Earth", "Moon"


def astrom(table="sample.csv"):
    df = pd.read_csv(DATA / table, dtype={"source_id": str})
    one = df[df.source_id == ID].copy()
    if table == "sample_compact.csv":
        one["rv"] = 0.0
    assert len(one) == 1
    return one


def sight(d):
    r, v = stars(d)
    return Receiver(year(2039) + 310 * DAY, r[0], v[0])


def contact(o, pair, mid, inside=False):
    def g(x):
        return o.gap(*pair, x, inside)

    if g(mid) > 0:
        return None
    return np.array(
        [brentq(g, mid - DAY, mid, xtol=0.0001), brentq(g, mid, mid + DAY, xtol=0.0001)]
    )


def area(r, R, d):
    if d >= r + R:
        return 0.0
    if d <= abs(R - r):
        return np.pi * min(r, R) ** 2
    x = (d * d + r * r - R * R) / (2 * d)
    return (
        r * r * np.arccos(x / r)
        + R * R * np.arccos((d - x) / R)
        - d * np.sqrt(r * r - x * x)
    )


def describe(o, tag):
    rows = []
    cols = {}
    for pair in [("Sun", k) for k in [M, E, L]] + [(M, E)]:
        a, b = pair
        mid = o.closest(a, b, -DAY, DAY)
        bounds = contact(o, pair, mid)
        inside = contact(o, pair, mid, True)
        if bounds is None:
            raise ValueError("miss")
        print(
            a,
            b,
            "overlap km",
            round(-o.gap(a, b, mid), 3),
            "fully-inside km",
            round(-o.gap(a, b, mid, True), 3),
        )
        print(
            "duration",
            np.diff(bounds)[0] / 60,
            np.diff(inside)[0] / 60 if inside is not None else "-",
        )
        cols[pair] = bounds
        times = {"T1": bounds[0], "T4": bounds[1], "mid": mid}
        if inside is not None:
            times.update(T2=inside[0], T3=inside[1])
        for why, x in sorted(times.items(), key=lambda t: t[1]):
            row = {
                "pair": a + "-" + b,
                "event": why,
                "solar_tdb": date(o.ray("Sun", x)[4]),
                "receiver_tdb": date(o.zero + x),
                "body_tdb": date(o.ray(b, x)[4]),
                "seconds": x,
                "mercury_miss": o.gap("Sun", M, x),
                "earth_miss": o.gap("Sun", E, x),
                "moon_miss": o.gap("Sun", L, x),
                "mutual_gap": o.gap(M, E, x),
            }
            rows.append(row)
            if inside is None or why not in ("T2", "T3"):
                print(why, row["solar_tdb"], row["receiver_tdb"], row["body_tdb"])

    def intersect(keys):
        sub = np.array([cols[k] for k in keys])
        return (sub[:, 1].min() - sub[:, 0].max()) / 60

    print("Triple minutes", intersect([("Sun", k) for k in [M, E, L]]))
    print("Double minutes", intersect([("Sun", k) for k in [M, E]]))
    print("Gap after lunar egress", (cols[(M, E)][0] - cols[("Sun", L)][1]) / 60)
    n1, _, d1, r1, t1 = o.ray(M, mid)
    n2, _, d2, r2, t2 = o.ray(E, mid)
    *_, rs, _ = o.ray("Sun", mid)
    delta = o.sep(M, E, mid)
    assert d1 > d2
    print(
        "Earth in front by AU",
        (d1 - d2) / AU,
        "passes after Mercury [s]",
        t2 - t1,
        "center separation km",
        delta * d2,
    )
    print(
        "Moon gap km",
        o.gap("Sun", L, mid),
        "Gaps to limbs",
        -o.gap("Sun", M, mid, True),
        -o.gap("Sun", E, mid, True),
    )
    print("Fraction of Mercury behind Earth", area(r1, r2, delta) / (np.pi * r1**2))
    print("If uniform Sun, bump ppm", 1e6 * area(r1, r2, delta) / (np.pi * rs**2))
    contacts = pd.DataFrame(rows).sort_values("seconds")
    contacts["seconds"] -= mid
    contacts.to_csv(OUT / f"focus_{tag}.csv", index=False)


def geocentric_2039():
    # Geocentric Mercury solar transit of 2039-11-07 as external sign/time check.
    ts = (datetime(2039, 11, 7) - EPOCH).total_seconds()

    def gap(t, center=False):
        ns, lt = sp.spkpos("SUN", ts + t, "J2000", "CN", "399")
        nm, lt = sp.spkpos("MERCURY", ts + t, "J2000", "CN", "399")
        beta = sp.vsep(ns, nm)
        if center:
            return beta * 206264.806247
        return (
            beta
            - np.arcsin(RS / sp.vnorm(ns))
            - np.arcsin(PLANETS[M][1] / sp.vnorm(nm))
        )

    fit = minimize_scalar(lambda t: gap(t, True), bounds=(0, DAY), method="bounded")
    ingress = brentq(gap, 0, fit.x)
    egress = brentq(gap, fit.x, DAY)
    assert fit.success and abs(fit.fun - 822.3) < 0.1
    print(
        "Geocentre Mercury TDB instants",
        *[date(ts + t) for t in [ingress, fit.x, egress]],
        "arcsec",
        fit.fun,
    )


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    sp.furnsh(str(DATA / "de440s.bsp"))
    geocentric_2039()
    for table, tag in [("sample.csv", "dr4"), ("sample_compact.csv", "dr3")]:
        print("---", tag)
        describe(sight(astrom(table)), tag)
    sp.kclear()
