import numpy as np, pandas as pd, json, erfa
from matplotlib.path import Path as Poly
from pathlib import Path


def members(points):
    out = np.full(len(points), "Sea", dtype="U50")
    geo = json.load(open("country.json"))
    for f in geo["features"]:
        k = f["properties"]["NAME_EN"]
        g = f["geometry"]
        p = g["coordinates"]
        for poly in (p if g["type"] == "MultiPolygon" else [p]):
            ring = np.array(poly[0])
            x, y = ring[:, :2].min(0)
            xx, yy = ring[:, :2].max(0)
            v = np.where(
                (points[:, 0] >= x)
                & (points[:, 0] <= xx)
                & (points[:, 1] >= y)
                & (points[:, 1] <= yy)
            )[0]
            if not len(v):
                continue
            inside = Poly(ring[:, :2]).contains_points(points[v])
            for hole in poly[1:]:
                inside &= ~Poly(np.array(hole)[:, :2]).contains_points(points[v])
            out[v[inside]] = k
    return out


def ground(pos, ti):
    # ICRS to WGS84. Approximate UT1=UTC, TT-UTC=69.184 s, no polar motion.
    d = 2462240.0 - 0.5
    x = erfa.c2t06a(
        np.full(len(ti), d),
        (ti + 69.184) / 86400,
        np.full(len(ti), d),
        ti / 86400,
        0.0,
        0.0,
    )
    vec = np.einsum("ijk,ik->ij", x, pos) * 1000
    lon, lat, height = erfa.gc2gd(1, vec)
    return np.c_[np.degrees(lon), np.degrees(lat)]


def run():
    q = pd.read_csv("sampled.csv")
    p = ground(q[["x", "y", "z"]].values, q.t.values)
    q["lon"], q["lat"] = p.T
    a, b = np.unique(np.round(p, 2), axis=0, return_inverse=True)
    print("test", len(a), flush=True)
    q["region"] = members(a)[b]
    q.to_csv("landpoints.csv", index=False)
    reg = q[q.region != "Sea"]
    d = pd.read_csv("geometric-screen.csv")
    print(
        "over land",
        len(reg.id.unique()),
        "strict",
        len(reg[reg.strong == 1].id.unique()),
        "sampled",
        len(q.id.unique()),
    )
    for x in d[d.pass_screen].sort_values("V").head(15).itertuples():
        v = reg[reg.id == x.id]
        print(
            x.proper,
            x.hip,
            "strict",
            len(v[v.strong == 1]),
            len(v),
            ",".join(v.region.unique()),
        )


if __name__ == "__main__":
    run()
