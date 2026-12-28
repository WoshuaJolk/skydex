"""Catalog-only, broad veto on alternative identities. Uses no rate or color cut."""

import numpy as np, pandas as pd
from itertools import combinations
from geometry import BASE, norm, sec, mu, ephemeris
from comparison import pub, tracks, solve
from calibrate import Arc, frame


def linkage():
    tab = pub.sort_values("tdb").reset_index(drop=True)
    abc = np.asarray(list(combinations(range(len(tab)), 3)), dtype=np.int32)
    i, j, k = abc.T
    t = tab.tdb.to_numpy()
    ep = tab.epoch.to_numpy()
    ok = (np.diff(t[abc], axis=1).min(1) > 1 / 96) & (ep[k] > ep[i])
    i, j, k = abc[ok].T
    n = len(i)
    sky = tab[["u", "v"]].to_numpy(float)
    s = ephemeris()(t) @ frame(209.4, -10.87).T
    corrected = sky * s[:, :1] - s[:, 1:] * sec
    f = ((t[j] - t[i]) / (t[k] - t[i]))[:, None]
    y = sky[j] - (1 - f) * sky[i] - f * sky[k]
    u = corrected[j] - (1 - f) * corrected[i] - f * corrected[k]
    inv = (y * u).sum(1) / (u * u).sum(1)
    residual = norm(y - u * inv[:, None], axis=1)
    R = 1.0 / inv
    transverse = (
        ((sky[k] - sky[i]) * R[:, None] - (corrected[k] - corrected[i]))
        / sec
        / (t[k] - t[i])[:, None]
    )
    speed = norm(transverse, axis=1) / np.sqrt(2 * mu / np.maximum(1.0, R))
    sel = (R > 15.0) & (R < 2000.0) & (residual < 0.1) & (speed < 1.15)
    found = []
    for e in np.flatnonzero(sel):
        rows = tab.iloc[[i[e], j[e], k[e]]]
        found.append(
            dict(
                ids=" ".join(rows.id),
                objects=" ".join(rows.orbit),
                R_chord=R[e],
                residual=residual[e],
                escape_fraction=speed[e],
                same=len(set(rows.orbit)) == 1,
            )
        )
    matches = pd.DataFrame(found)
    print(
        n,
        "time-separated triples",
        len(matches),
        "survive",
        sum(~matches.same),
        "mixed",
    )
    print(
        matches[matches.objects.str.contains("JPB25|JPB26")]
        .round(4)
        .to_string(index=False)
    )
    print(matches[~matches.same].head(10).round(4).to_string(index=False))
    return matches


def origins():
    out = []
    for group in ["JPB25", "JPB26"]:
        a = tracks(group)
        (r, se, chi), _, _, _ = solve(a, ret=True)
        arc = Arc(a)
        rho = arc.pair(r)[1]
        p, v = arc.state(rho, r)
        # Cross-check the geometric distance from JWST at emission and reception.
        for j, dt in enumerate(arc.dt):
            t = dt
            for _ in range(5):
                d = norm(p + v * t - arc.obs[j])
                t = dt - d / 173.144632674
            out.append(
                dict(
                    name=group,
                    id=a.id[j],
                    dbary=r,
                    linear_dJWST=d,
                    bary_at_emission=norm(p + v * t),
                    observer_bary_R=norm(arc.obs[j]),
                )
            )
    return pd.DataFrame(out)


if __name__ == "__main__":
    linkage().to_csv(BASE / "linkage.csv", index=False)
    origins().to_csv(BASE / "origins.csv", index=False)
