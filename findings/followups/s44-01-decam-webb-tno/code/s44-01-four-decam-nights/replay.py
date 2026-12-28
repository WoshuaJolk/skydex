"""Offline test of the blinded sample, path ranks and conditional physical estimates."""

from pathlib import Path
import hashlib, json, warnings, sys
import numpy as np
import pandas as pd

base = Path(__file__).resolve().parent
data = base if len(sys.argv) == 1 else Path(sys.argv[1])


def read(name):
    return pd.read_csv(base / name)


def avg(a):
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Mean of empty slice")
        return np.nanmean(a, axis=0)


def compare(a):
    return np.sum(a[:, 1:] >= a[:, :1], axis=1)


def test(sc, days, label, ncontrols, expected):
    nightly = np.array([avg(np.clip(sc[days == t], -4, 4)) for t in sorted(set(days))])
    keep = (np.isfinite(sc).all(axis=1).mean(axis=0) >= 0.75) & np.isfinite(
        nightly
    ).all((0, 1))
    assert keep[0] and keep.sum() == ncontrols + 1
    y = nightly.sum(axis=0)[:, keep]
    n = compare(y)
    cut = np.array([np.percentile(y[j, 1:], q) for j, q in enumerate([99, 95])])
    print(
        label,
        len(sc),
        "images,",
        ncontrols,
        "controls. Scores",
        y[:, 0].round(4),
        "cutoffs",
        cut.round(4),
        "as high",
        n,
    )
    print("Nightly means in UTC order", nightly[:, :, 0].round(3), sep="\n")
    np.testing.assert_equal(n, expected)
    if label == "First":
        assert (
            y[0, 0] < cut[0] and y[1, 0] > cut[1] and (nightly[:, 0, 0] > 0).sum() == 3
        )


def table(name, keys):
    tables = [
        pd.read_csv(data / (name + "-" + s + ".csv")) for s in ("central", "filter")
    ]
    assert all(list(t.columns) == list(keys) and len(t) == 1361 for t in tables)
    return np.stack([t.to_numpy().T for t in tables], axis=1)


def replay():
    assert (
        hashlib.sha256((base / "blind.csv").read_bytes()).hexdigest()
        == (base / "plan.txt").read_text().splitlines()[1]
    )
    b = read("blind.csv")
    manifest = [
        json.loads(x) for x in (base / "manifest.jsonl").read_text().splitlines()
    ]
    assert len(manifest) == 58
    assert set(b.key + "-" + b.hdu.astype(str) + ".fits") == {
        r["file"] for r in manifest
    }
    t = b.query('test=="trial"').reset_index(drop=True)
    u = read("used.csv")
    assert len(t) == len(u) == 48 and np.array_equal(
        u.key, t.key + "-" + t.hdu.astype(str)
    )
    assert u.date.equals(t.date) and u.pair.equals(t.pair)
    first = table("first", u.key)
    np.testing.assert_allclose(
        first[:, :, 0], u[["score", "alt"]].values, rtol=6.0e-6, atol=0.0003
    )
    days = t.date.to_numpy()
    test(first, days, "First", 697, [15, 5])
    mask = u.ref2.notna().values
    test(table("second", u.key[mask]), days[mask], "Alternate", 700, [14, 2])
    test(first[mask], days[mask], "First on matched frames", 697, [19, 5])
    h = days == "2026-06-20"
    assert h.sum() == 16 and (first[h, 0, 0] > 0).all()
    print("June 20 duration in hours", 24 * np.ptp(t.mjd[h].values))
    g = pd.read_csv(data / "diagnostics.csv")
    assert len(g) == 1361 and np.all(g[["east", "north"]].values[0] == 0)
    for dt in sorted(set(days)):
        v = g.loc[
            g[dt + "_n"] >= 0.75 * sum(days == dt),
            [dt + "_" + k for k in ("path", "fixed", "reverse")],
        ].values.T
        n = compare(v[:1] - v[1:])
        print(
            dt,
            len(v[0]) - 1,
            "path, fixed, reversed",
            v[:, 0].round(4),
            "differences as high",
            n,
        )
        if dt == "2026-06-20":
            assert v.shape[1] == 411 and list(n) == [2, 0]
    for k in [0, 4, 2, 5]:
        key = "pair" + str(k) + "_"
        v = g.loc[g[key + "n"] >= 6, [key + "joint", key + "ground"]].values.T
        n = compare(v[:1] - v[1:])[0]
        print(
            key,
            len(v[0]) - 1,
            "joint and ground",
            v[:, 0].round(4),
            "differences as high",
            n,
        )
        if k == 4:
            assert v.shape[1] == 416 and n == 118
    h = read("s44-distance.csv")
    assert h.date.nunique() == 30
    h0 = h.mag - 5 * np.log10(h.r * h.delta)
    H = (h0 - 0.08 * h.alpha).groupby(h.date).median().median()
    size = 2 * 149597870.7 * 10 ** (0.2 * (-26.93 - H))
    print(
        "Absolute r magnitude",
        H,
        "Diameters for albedos 0.04 and 0.25",
        size / np.sqrt([0.04, 0.25]),
        "Albedo for 500 km",
        (size / 500) ** 2,
    )
    assert round(H, 2) == 6.42
    for step, n in [("0.5", 21), ("0.25", 13)]:
        a = read("dyn" + step + "-10000000.csv")
        assert len(a) == n and a.amin.min() > 40.17 and a.amax.max() < 40.28
        print(
            "Step, trajectories, sampled a and q extrema (au)",
            step,
            len(a),
            a.amin.min(),
            a.amax.max(),
            a.qmin.min(),
            a.qmax.max(),
        )


if __name__ == "__main__":
    replay()
