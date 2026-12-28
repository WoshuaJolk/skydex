"""HST geometric coverage using midpoint observer positions."""

import numpy as np, pandas as pd
from comparison import tracks, solve
from geometry import BASE, norm, Arc


def screen():
    h = pd.read_csv(BASE / "hst-coverage.csv")
    t = h.tdb.to_numpy()
    earth = h[["ex", "ey", "ez"]].to_numpy()

    def signed_distance(c, xy):
        u = xy - c
        v = np.roll(u, -1, axis=0) - u
        r = np.clip(-(u * v).sum(1) / np.maximum(1e-25, (v * v).sum(1)), 0, 1)
        m = norm(u + v * r[:, None], axis=1).min()
        p = np.roll(u, -1, axis=0)
        hit = (p[:, 1] > 0) != (u[:, 1] > 0)
        x = u[hit, 0] - u[hit, 1] * v[hit, 0] / v[hit, 1]
        return -m if (np.count_nonzero(x > 0) % 2) else m

    r = []
    for target in ["JPB25", "JPB26"]:
        a = tracks(target)
        b = Arc(a)
        for vr in [-0.0025, 0, 0.0025]:
            R = solve(a, vr=vr)[0]
            z = b.pair(R, vr)[1]
            arc = Arc(pd.DataFrame(dict(ra=a.ra.iloc[0], de=a.de.iloc[0], tdb=t)))
            arc.obs = earth
            xy = arc.predict(z, R, vr)[0]
            base = np.array([a.ra.iloc[0], a.de.iloc[0]])
            unit = np.array([3600 * np.cos(np.deg2rad(base[1])), 3600])
            for j, z in enumerate(h.itertuples()):
                if not z.s_region.lower().startswith("polygon "):
                    continue
                shape = (
                    np.fromstring(z.s_region[8:], sep=" ").reshape(-1, 2) - base
                ) * unit
                gap = signed_distance(xy[j], shape)
                r.append(
                    dict(
                        target=target,
                        vr=vr,
                        obs=z.obs_id,
                        t=t[j],
                        gap=gap,
                        ra=base[0] + xy[j, 0] / unit[0],
                        de=base[1] + xy[j, 1] / 3600,
                        region=z.s_region,
                        exp=z.t_exptime,
                    )
                )
    q = pd.DataFrame(r)
    return q.sort_values("gap").groupby(["target", "vr"]).head(5).reset_index(drop=True)


if __name__ == "__main__":
    screen().to_csv(BASE / "hst-nearest.csv", index=False)
