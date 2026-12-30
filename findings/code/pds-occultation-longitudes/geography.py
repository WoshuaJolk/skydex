from survey import table
from pathlib import Path
import json, numpy as np, pandas as pd
from matplotlib.path import Path as Ring

codes = set(
    "AL AZ AR CA CO CT DE DC FL GA ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split()
)


def match_state(lon, lat, code):
    data = json.load(open("states.json"))
    a = np.column_stack([lon, lat])
    inside = np.zeros(len(a), bool)
    for f in data["features"]:
        if f["properties"]["adm0_a3"] != "USA":
            continue
        ii = np.where(code == f["properties"]["postal"])[0]
        if not len(ii):
            continue
        g = f["geometry"]
        for poly in (
            g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        ):
            in1 = Ring(np.asarray(poly[0])[:, :2]).contains_points(a[ii])
            for hole in poly[1:]:
                in1 &= ~Ring(np.asarray(hole)[:, :2]).contains_points(a[ii])
            inside[ii] |= in1
    return inside


def test():
    p = table("times")
    p["row"] = p.index + 2
    d = pd.concat([pd.read_csv("audit%d.csv" % i) for i in [1, 2]])
    z = p.merge(d, on="row")
    assert (
        z.SEQ_NUM.astype(int).eq(z.event).all()
        and z.OBS_NUM.astype(int).eq(z.obs).all()
    )
    z = z[z.OBS_COUNTRY.isin(codes)].copy()
    print(len(z), z.OBS_COUNTRY.value_counts().to_dict())

    def val(n):
        k = "OBS_" + n + "_"
        return (
            z[k + "DEG"].astype(float).abs()
            + z[k + "MIN"].astype(float) / 60
            + z[k + "SEC"].astype(float) / 3600
        ) * np.where(z[k + "DEG"].str.startswith("-"), -1, 1)

    x = val("LONGITUDE")
    y = val("LATITUDE")
    z["as_listed"] = match_state(x, y, z.OBS_COUNTRY).astype(int)
    z["reversed"] = match_state(-x, y, z.OBS_COUNTRY).astype(int)
    z["after2005"] = z.event.isin(
        table("all_events").query("OBS_DATE >= '2005-01-01'").SEQ_NUM.astype(int)
    ).astype(int)
    z["west_only"] = (z.as_listed == 0) & (z.reversed == 1) & (x > 0)
    print(
        z.groupby("sign3")[["as_listed", "reversed", "west_only"]].agg(["size", "sum"])
    )
    print(
        z[z.west_only]
        .groupby(["sign3", "after2005"])
        .base.agg(["count", lambda a: (a > 0).sum(), lambda a: (a < -5).sum()])
    )
    print("all direct", z[z.west_only].event.nunique())
    z[["row", "OBS_COUNTRY", "as_listed", "reversed", "after2005", "west_only"]].to_csv(
        "geography.csv", index=False
    )


if __name__ == "__main__":
    test()
