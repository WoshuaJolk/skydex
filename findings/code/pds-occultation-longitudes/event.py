from survey import *
from pathlib import Path
import requests, json
from urllib.parse import urlencode


def getseries(key, t, site):
    p = Path("histobs") / key
    p.parent.mkdir(exist_ok=True)
    params = dict(
        format="json",
        COMMAND="'99942;'",
        OBJ_DATA="'NO'",
        MAKE_EPHEM="'YES'",
        EPHEM_TYPE="'OBSERVER'",
        CENTER="'coord@399'",
        COORD_TYPE="'GEODETIC'",
        SITE_COORD="'%.8f,%.8f,%.4f'" % site,
        TLIST='"'
        + ",".join(
            "%.11f" % (2440587.5 + (t.timestamp() + x) / 86400) for x in (-0.5, 0, 0.5)
        )
        + '"',
        QUANTITIES="'1,4,9,20,36,37'",
        TIME_DIGITS="'FRACSEC'",
        CSV_FORMAT="'YES'",
        ANG_FORMAT="'DEG'",
        EXTRA_PREC="'YES'",
    )
    u = "https://ssd.jpl.nasa.gov/api/horizons.api?" + urlencode(params)
    if not p.exists():
        r = requests.get(u, timeout=30)
        r.raise_for_status()
        if "$$SOE" not in r.json()["result"]:
            raise ValueError(r.json()["result"][:160])
        p.write_bytes(r.content)
        with open("historyqueries", "a") as f:
            print(key, u, file=f)
    s = json.loads(p.read_bytes())["result"].split("$$SOE")[1].split("$$EOE")[0].strip()
    return np.array(
        [[float(x.split(",")[q]) for q in (3, 4, 6, 9)] for x in s.splitlines()]
    )


def calc():
    x = build()
    x = x[
        (x.AST_DESIG == "99942") & (x.D_EVENTCODE == "D") & (x.R_EVENTCODE == "R")
    ].copy()
    out = []
    for a in x.itertuples():
        dt = (float(a.R_SEC) - float(a.D_SEC)) % 60
        t = a.t + pd.Timedelta(seconds=dt / 2)
        for sign in ([1, -1] if a.base < -5 else [1]):
            key = f"{a.SEQ_NUM}-{a.OBS_NUM}-{sign}"
            try:
                z = getseries(
                    key,
                    t,
                    ((a.lon * sign) % 360, a.lat, float(a.OBS_ALTITUDE or 0) / 1000.0),
                )
            except Exception as e:
                print(key, e, flush=True)
                continue
            d0 = float(a.STAR_DEC)
            r0 = 15 * float(a.STAR_RA)
            plane = (
                np.radians(z[:, :2] - [r0, d0])
                * [np.cos(np.radians(d0)), 1]
                * z[:, 3:4]
                * 149597870.7
            )
            vel = plane[2] - plane[0]
            speed = np.linalg.norm(vel)
            m = plane[1]
            cross = abs(m[0] * vel[1] - m[1] * vel[0]) / speed
            out.append(
                (
                    a.SEQ_NUM,
                    a.OBS_NUM,
                    sign,
                    z[1, 2],
                    dt,
                    speed,
                    speed * dt,
                    np.linalg.norm(m),
                    cross,
                    m @ vel / speed,
                )
            )
            print(key, np.round(out[-1][3:], 4), flush=True)
    pd.DataFrame(
        out,
        columns="event obs sign alt duration speed chord_km mid_km cross_km along_km".split(),
    ).to_csv("checks.csv", index=False, float_format="%.7f")


if __name__ == "__main__":
    calc()
