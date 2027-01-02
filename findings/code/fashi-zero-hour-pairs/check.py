"""Offline checks of pair rarity and interval overlap on independent spectra."""

import numpy as np
import pandas as pd
from pathlib import Path

here = Path(__file__).resolve().parent


def load(name):
    return pd.read_csv(here / (name + ".csv"))


p = load("pairs")
m = load("members")
s = load("channels")
o = load("optical")
assert (p["first"] < p.second).all() and not p.duplicated(["first", "second"]).any()
assert p.arcsec.max() < 60 and len(p) == 1586 and p.seam.sum() == 3
print(p.head(3).to_string(index=False))
print("median gap", p.gap.median(), "plot rows", (p.gap <= 100).sum())
assert len(load("chart")) == (p.gap <= 100).sum()
box = load("box")
print("larger rectangle", len(box), "gap <= 1", sum(box.gap <= 1))
print(load("sensitivity").to_string(index=False))
for agc, g in m.groupby("agc"):
    a, b = g[g.selected == 1].sort_values("fashi_id").itertuples(index=False)
    pair = p[(p["first"] == a.fashi_id) & (p.second == b.fashi_id)].iloc[0]
    # Stable great-circle distance in radians via haversine
    lat1, lat2 = np.radians([a.dec, b.dec])
    dra = np.radians(a.ra - b.ra)
    h = (
        np.sin((lat1 - lat2) / 2) ** 2
        + np.cos(lat1) * np.cos(lat2) * np.sin(dra / 2) ** 2
    )
    sep = np.degrees(2 * np.arcsin(np.sqrt(h))) * 3600
    np.testing.assert_allclose([sep, abs(a.v_opt - b.v_opt)], [pair.arcsec, pair.gap])
    assert pair.seam and pair.gap < 1
    print(
        "AGC",
        agc,
        "arcsec and gap",
        sep,
        pair.gap,
        "fitted flux ratio",
        b.S_bf / a.S_bf,
    )
    print("optical objects, brightest two")
    print(o[o.agc == agc].nsmallest(2, "dered_mag_r").to_string(index=False))
    q = s[s.agc == agc].sort_values("freq", ascending=False)
    x = 299792.458 * (1 - q.freq.to_numpy() / 1420.4058)
    df = np.median(np.diff(x))
    np.testing.assert_allclose(np.diff(x), df, atol=1e-6)
    f = q.flux.to_numpy()
    good = (q.weight.to_numpy() >= 0.5) & (f > -900)
    masks = [(x >= r.v_rad_min) & (x <= r.v_rad_max) for r in (a, b)]
    union = masks[0] | masks[1]
    common = masks[0] & masks[1]
    assert good[union].all() and np.all(x[1:] > x[:-1])
    print("shared / union channels", sum(common), sum(union))
    for bg in [
        0,
        np.median(
            f[
                good
                & (
                    (x < min(a.v_rad_min, b.v_rad_min) - 100)
                    | (x > max(a.v_rad_max, b.v_rad_max) + 100)
                )
            ]
        ),
    ]:

        def integral(k):
            return (f[k] - bg).sum() * df / 1000

        print(
            "subtracted mJy",
            bg,
            "common, union Jy km/s",
            integral(common),
            integral(union),
            "fraction",
            integral(common) / integral(union),
        )
        assert integral(common) / integral(union) > 0.85
    for r in g[g.selected == 0].itertuples():
        print(
            "additional component",
            r.name,
            "separation from first in velocity",
            abs(r.v_opt - a.v_opt),
        )
