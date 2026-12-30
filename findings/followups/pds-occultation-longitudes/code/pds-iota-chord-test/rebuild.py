"""Rebuild reduced tables. Run in a scratch directory with the inputs in inputs.json."""

import pandas as pd
import numpy as np
from cross import pds, iota, link, sample
from plane import solve
from vectors import vectors
from pallas import pallas


def summary(z, release, sec, arc):
    q = sample(z, sec, arc)
    m = q[(q.Dc == "D") & (q.Rc == "R")].copy()
    d = dict(
        release=release,
        seconds=sec,
        arcsec=arc,
        all_codes=len(q),
        all_reversals=int(q.flip.sum()),
        dr=len(m),
        reversed=int(m.flip.sum()),
        affected_events=m[m.flip].event.nunique(),
        unexpected=int((m.flip != ((m.ilon > -360000) & (m.ilon < 0))).sum()),
        west_edge=round(m[m.flip].ilon.min() / 3600, 6),
        control_edge=round(m[m.ilon <= -360000].ilon.max() / 3600, 6),
    )
    return d, m


def main():
    x = pds()
    assert (x.OBS_LONGITUDE_EW == "E").all()
    # Literal sign characters in the PDS degree strings, before numeric conversion.
    raw = x.OBS_LONGITUDE_DEG
    small = raw.astype(int).abs() < 100
    assert (raw.str.startswith(("+", "-")) == ~small).all()
    assert (
        small.sum(),
        raw.str.startswith("+").sum(),
        raw.str.startswith("-").sum(),
    ) == (21094, 11040, 7021)
    stats = []
    sets = {}
    for archive in ["older", "iota"]:
        y = iota(archive + ".zip")
        z = link(x, y)
        for sec, arc in [(0, 0), (1, 1), (0.05, 0.15)]:
            s, m = summary(z, archive, sec, arc)
            stats.append(s)
        sets[archive] = m
    pd.DataFrame(stats).to_csv("tolerances.csv", index=False)
    p = sets["iota"]
    # Latitude has a separate usable hemisphere flag even for small unsigned numbers.
    x["lat"] = np.where(x.OBS_LATITUDE_NS == "S", -1, 1) * x.lat.abs()
    a = solve(x, p)
    assert ((a.lat * a.ilat) >= 0).all()
    a["standard"] = a.obj.str.isdecimal() & (a.ilon.abs() <= 648000)
    a["eligible"] = (
        a.wt
        & (a.dur < 600)
        & (a.dur > 0)
        & (a.axis > 0)
        & a.as_is.notna()
        & a.invert.notna()
        & a.obsalt.notna()
    )
    a["site"] = a.groupby(["event", "lon", "lat"]).ngroup()
    a["bin"] = np.floor(a.ilon / 3600).astype(int)
    a["west"] = a.lon < 0
    a["exact"] = (a.sec < 1e-8) & (a.arcsec < 1e-8)
    a["both"] = a.row.isin(sets["older"].row)
    assert (a.flip == a.row.isin(sets["older"].query("flip").row))[a.both].all()
    hist = pd.concat([pd.read_csv(f"audit{i}.csv") for i in [1, 2]])
    a = a.merge(hist[["row", "sign3"]], on="row", how="left", validate="1:1")
    assert a.sign3.notna().all()
    cols = [
        "row",
        "event",
        "obs",
        "site",
        "bin",
        "west",
        "flip",
        "sflip",
        "standard",
        "eligible",
        "exact",
        "both",
        "sign3",
        "axis",
        "as_is_dx",
        "as_is_dy",
        "invert_dx",
        "invert_dy",
    ]
    working = a.copy()
    a = a.sort_values("row")[cols].copy()
    for name in a.columns[a.dtypes == bool]:
        a[name] = a[name].astype(int)
    for name in cols[-4:]:
        a[name] = a[name].round(5)
    for i, start in enumerate(range(0, len(a), 4000), 1):
        a.iloc[start : start + 4000].to_csv(f"chords{i}.csv", index=False)
    pallas(working).to_csv("pallas.csv", index=False)
    vectors(x).round(6).to_csv("vectors.csv", index=False)
    print("Wrote projected coordinates, archive comparisons and vectors.")


if __name__ == "__main__":
    main()
