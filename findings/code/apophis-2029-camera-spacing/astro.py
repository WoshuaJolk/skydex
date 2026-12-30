import numpy as np, pandas as pd, erfa
from pathlib import Path
from astropy.coordinates import get_body_barycentric
from astropy.time import Time
from astropy.utils import iers
from stars_hip import read_stars
from event import getseries
import time, json

iers.conf.auto_download = False


def astro(x, y):
    r, d = np.radians([x, y])
    return np.array([np.cos(r) * np.cos(d), np.sin(r) * np.cos(d), np.sin(d)])


def connect():
    q = pd.read_csv("landpoints.csv")
    v = q[(q.region != "Sea") & (q.strong == 1)]
    s = v.loc[v.groupby("id").alt.idxmax()].copy()
    d = pd.read_csv("shortlist.csv")
    h = read_stars().set_index("id")
    tab = s.merge(d[["id", "V", "ra", "dec", "hip_comp", "variable"]], on="id")
    assert len(tab) == 60
    tab["dist"] = tab.id.map(h.dist)
    tab.sort_values("V").to_csv("seeds.csv", index=False)


def data(row):
    ts = row.t
    jd = 2462239.5 + ts / 86400
    earth = get_body_barycentric(
        "earth", Time(jd, format="jd", scale="utc")
    ).xyz.to_value("au")
    u = astro(row.ra, row.dec) - earth / row.dist / 206264.806
    u /= np.linalg.norm(u)
    east = astro(row.ra + 90, 0)
    B = np.stack([east, np.cross(u, east)])
    key = "hip" + str(int(row.id))
    t = pd.Timestamp("2029-04-13") + pd.Timedelta(seconds=ts)
    if not (Path("histobs") / key).exists():
        time.sleep(0.65)
    z = getseries(key, t, (row.lon % 360, row.lat, 0))
    s = json.load(open("histobs/" + key))["result"]
    r = s.split("$$SOE")[1].splitlines()[2].split(",")
    p = np.array(
        [B @ (astro(ra, de) - u) * dist * 149597870.7 for ra, de, al, dist in z]
    )
    m = p[1]
    vel = p[2] - p[0]
    speed = np.linalg.norm(vel)
    perp = np.array([-vel[1], vel[0]]) / speed
    theta = np.radians(float(r[15]))
    maj = np.array([np.cos(theta), np.sin(theta)])
    sig = (
        np.hypot(
            float(r[13]) * (perp @ maj),
            float(r[14]) * (perp @ np.array([-maj[1], maj[0]])),
        )
        * z[1, 3]
        * 149597870.7
        * 1000
        / 206264.806
        / 3
    )
    mag = float(r[7])
    dim = 2.5 * np.log10(1 + 10 ** (0.4 * (mag - row.V)))
    return dict(
        hip=row.id,
        region=row.region,
        sample_utc=str(t),
        star_V=row.V,
        asteroid_V=mag,
        alt=z[1, 2],
        sun=row.sun,
        dist_km=z[1, 3] * 149597870.7,
        drop_mag=dim,
        central_ms=340 / speed,
        speed_kms=speed,
        sigma_m=sig,
        offset_m=abs(1000 * perp @ m),
        id_warning=row.hip_comp,
        variable=row.variable,
        model=s.split("source: JPL#")[1].split("}")[0] if "source: JPL#" in s else "?",
    )


if __name__ == "__main__":
    if not Path("seeds.csv").exists():
        connect()
    out = []
    for r in pd.read_csv("seeds.csv").itertuples():
        try:
            m = data(r)
            out.append(m)
            print(
                r.id, r.region, round(m["central_ms"]), round(m["sigma_m"]), flush=True
            )
        except Exception as e:
            print(r.id, "error", str(e)[:110], flush=True)
    pd.DataFrame(out).to_csv("refine.csv", index=False, float_format="%.7f")
