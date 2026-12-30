"""Offline replay of archive counts, other-site tests, Figure 1 and the Apophis vector audit."""

from pathlib import Path
from peers import peers
import pandas as pd
import numpy as np

root = Path(__file__).resolve().parent


def data():
    a = pd.concat(
        [pd.read_csv(root / f"chords{i}.csv") for i in range(1, 6)], ignore_index=True
    )
    for k in ["flip", "standard", "eligible", "sflip", "exact", "west", "both"]:
        a[k] = a[k].astype(bool)
    for n in ["as_is", "invert"]:
        a[n] = np.hypot(a[n + "_dx"], a[n + "_dy"])
    return a


def score(b):
    x = b.peer_as_is
    y = b.peer_invert
    limit = 2 * b.axis + 2
    e = b.groupby("event")[["peer_as_is", "peer_invert"]].median()
    result = (
        len(b),
        int((x < limit).sum()),
        int((y < limit).sum()),
        int((y < x).sum()),
        round(float(x.median()), 2),
        round(float(y.median()), 2),
        len(e),
        int((e.peer_invert < e.peer_as_is).sum()),
    )
    print(result)
    return result


def check():
    a = data()
    assert a.row.is_unique and (len(a), a.event.nunique()) == (18052, 9503)
    assert (a.flip == ((a.bin < 0) != a.west)).all()
    assert (a.flip == a.bin.between(-100, -1)).all()
    assert (a.flip.sum(), a[a.flip].event.nunique()) == (4430, 2657)
    assert a.both.all() and a.sflip.sum() == 10
    assert ((a.sign3 == -1).sum(), (a.flip & (a.sign3 == 0)).sum()) == (2364, 2066)
    assert (a.loc[a.sign3 != 0, "flip"] == (a.loc[a.sign3 != 0, "sign3"] == -1)).all()
    t = pd.read_csv(root / "tolerances.csv")
    assert (t.unexpected == 0).all()
    assert t.reversed.tolist() == [3860, 4403, 4440, 3813, 4394, 4430]
    print(
        "Matched 18,052 D/R records. Found 4,430 longitude conflicts in 2,657 events."
    )
    b = a[a.eligible]
    p = b[b.flip]
    c = b[~b.flip]
    assert len(p) == 4149 and len(c) == 12793
    assert np.allclose(
        [p.as_is.median(), p.invert.median(), c.as_is.median(), c.invert.median()],
        [5266.77, 8.73, 8.89, 3018.85],
        atol=0.005,
        rtol=0,
    )
    z = peers(a)
    u = z[z.flip]
    print(
        "Rows, within limit as printed, within limit reversed, closer reversed, median km before and after, events, events closer reversed"
    )
    print(
        "Conflicting rows, then two or more controls, excluding Pallas, outside the parent match, and negative controls"
    )
    assert score(u) == (1009, 265, 1007, 962, 3996.94, 29.91, 432, 411)
    assert score(u[u.nx >= 2]) == (679, 178, 678, 647, 4750.83, 34.43, 231, 219)
    assert score(u[u.event != 38]) == (906, 265, 904, 859, 3477.26, 27.28, 431, 410)
    assert score(u[u.sign3 == 0]) == (390, 145, 389, 360, 878.34, 22.22, 235, 220)
    assert score(z[~z.flip]) == (8090, 8063, 420, 24, 19.03, 3135.20, 2370, 2)
    exact = peers(a[a.exact])
    print("Exact-contact subset of the default match")
    assert score(exact[exact.flip]) == (913, 243, 911, 872, 3962.13, 30.49, 381, 364)
    assert set(u.row[u.peer_invert >= 2 * u.axis + 2]) == {126, 24009}
    small = a[a.bin.between(-100, 99)]
    assert len(small) == 9594 and (~small.flip).sum() == 5164
    d = pd.read_csv(root / "pallas.csv")
    shift = (
        lambda k: (
            d["pds_D_" + k] + d["pds_R_" + k] - d["iota_D_" + k] - d["iota_R_" + k]
        )
        / 2
    )
    displacement = np.hypot(shift("x"), shift("y"))[d.flip == 1]
    assert round(displacement.median(), 2) == 9572.53

    assert (
        set(d.row) == set(b.row[b.event == 38])
        and len(d) == 125
        and d.flip.sum() == 103
    )
    for label, val in [("pds", 22), ("iota", 124)]:
        mid = lambda k: (d[label + "_D_" + k] + d[label + "_R_" + k]) / 2
        assert (np.hypot(mid("x"), mid("y")) <= 350).sum() == val
    v = pd.read_csv(root / "vectors.csv")
    assert len(v) == 7 and v.date.is_unique
    xyz = lambda src: v[[src + "_" + k for k in "xyz"]].to_numpy()
    for src in ["equ", "esa", "mpc"]:
        assert np.array_equal(xyz(src), xyz("pds"))
    assert np.max(np.abs(np.linalg.norm(xyz("equ"), axis=1) - v.plane_km)) < 0.001
    ap = p[p.event.isin(v.event)]
    assert len(ap) == 5 and ap.event.nunique() == 3
    assert ap.as_is.min() > 4500 and ap.invert.max() < 0.188
    print("Pallas endpoints and 7 Apophis vectors verified.")


if __name__ == "__main__":
    check()
