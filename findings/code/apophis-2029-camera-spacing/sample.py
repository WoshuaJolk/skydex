"""Run from this folder with geo and hip-main in place. Geometric test only. No observing sites."""

import numpy as np, pandas as pd, io, json
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
from astropy.utils import iers

iers.conf.auto_download = False
a = 149597870.7
R = 6371.0


def norm(x):
    return np.linalg.norm(x, axis=-1)


def unit(x):
    return x / norm(x)[..., None]


def vector(ra, de):
    r, d = np.deg2rad([ra, de])
    return np.stack([np.cos(r) * np.cos(d), np.sin(r) * np.cos(d), np.sin(d)], -1)


raw = json.load(open("geo"))["result"].split("$$SOE")[-1].split("$$EOE")[0].strip()
q = pd.read_csv(io.StringIO(raw), header=None, skipinitialspace=True)
q[0] = pd.to_datetime(q[0], format="%Y-%b-%d %H:%M")
assert len(q) == 2881 and ((q[0].diff().dropna().dt.total_seconds()) == 60).all()
t = np.arange(len(q)) * 60.0
ep = Time("2029-04-13T00:00:00", scale="utc")
r = vector(q[3], q[4]) * (a * q[9].values)[:, None]
track = CubicSpline(t, r)
mags = CubicSpline(t, q[7].values)
dates = Time(ep.jd + t[::60] / 86400, format="jd", scale="utc")
earth = get_body_barycentric("earth", dates).xyz.to_value("au").T
sun = get_body_barycentric("sun", dates).xyz.to_value("au").T
sunpos = CubicSpline(t[::60], unit(sun - earth))
from stars_hip import read_stars

stars = read_stars()
pm = (ep.jyear - 1991.25) / 3.6e6
dec = stars.dec + stars.pmdec.fillna(0) * pm
ra = stars.ra * 15 + stars.pmra.fillna(0) * pm / np.cos(np.radians(stars.dec))
s = unit(vector(ra, dec) - earth[24] / stars.dist.values[:, None] / 206264.8)
tr = cKDTree(s)
# The expanding search cone includes the displacement during the minute between tabulations.
neighbors = tr.query_ball_point(unit(r), 1.14 * R / norm(r) + 0.001)
pairs = {}
for j, ids in enumerate(neighbors):
    for k in ids:
        pairs.setdefault(k, []).append(j)
print("catalog rows", len(stars), "preselected", len(pairs), flush=True)


def evaluate(lum, m, seconds, shift=0):
    return 2.5 * np.log10(1 + 10 ** (-0.4 * (lum - m - shift)))


points = []


def one(i, ids):
    u = s[i]
    ti = np.arange(max(0, t[ids[0]] - 60), min(t[-1], t[ids[-1]] + 60) + 1, 2.0)
    v = track(ti)
    along = v @ u
    w = v - along[:, None] * u
    rho = norm(w) / R
    mask = (rho <= 1) & (along > 0)
    if not mask.any():
        return None
    ti = ti[mask]
    w = w[mask]
    v = v[mask]
    rho = rho[mask]
    ca = np.sqrt(1 - rho**2)
    loc = w / R + ca[:, None] * u
    solaralt = np.rad2deg(np.arcsin((unit(sunpos(ti)) * loc).sum(axis=1)))
    alt = np.rad2deg(np.arcsin(ca))
    speed = track(ti, 1) - np.cross([0, 0, 7.292115e-5], R * loc)
    speed = norm(speed - (speed @ u)[:, None] * u)
    dt = 340 / speed
    # Range correction only. Phase, projected area and rotational variability are omitted.
    mm = mags(ti) + 5 * np.log10(norm(v - R * loc) / norm(v))
    star = stars.iloc[i]
    drop = evaluate(star.mag, mm, ti)
    ok = (solaralt < -12) & (alt > 20)
    good = ok & (drop >= 0.10) & (dt >= 20)
    strict = (solaralt < -18) & (alt > 30) & (drop >= 0.2) & (dt >= 30)
    if good.any():
        inds = np.where(good)[0]
        ids = inds[::5]
        points.extend(
            [
                [
                    int(star.id),
                    ti[j],
                    *(loc[j] * R),
                    alt[j],
                    solaralt[j],
                    int(strict[j]),
                    drop[j],
                    dt[j],
                ]
                for j in ids
            ]
        )
    ix = np.argmax(alt / 100 + ok * 3 + good * 3 + strict * 3)
    return dict(
        id=star.id,
        hip=star.hip,
        hd=star.hd,
        proper=star.proper,
        V=star.mag,
        hip_comp=star.comp,
        variable=star["var"],
        ra=ra.iloc[i],
        dec=dec.iloc[i],
        min_rho=rho.min(),
        best_s=ti[ix],
        time_utc=(q[0].iloc[0] + pd.Timedelta(seconds=ti[ix])).strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        alt=alt[ix],
        sun_alt=solaralt[ix],
        app_mag=mm[ix],
        drop_mag=drop[ix],
        duration_ms=dt[ix],
        dark=ok.any(),
        pass_screen=good.any(),
        strict=strict.any(),
        if_brighter_1mag=(
            ok & (dt >= 20) & (evaluate(star.mag, mm, ti, -1) >= 0.1)
        ).any(),
        if_fainter_1mag=(
            ok & (dt >= 20) & (evaluate(star.mag, mm, ti, 1) >= 0.1)
        ).any(),
        short=(ok & (drop >= 0.10) & (dt >= 10)).any(),
    )


out = []
for k, ids in pairs.items():
    val = one(k, ids)
    if val is not None:
        out.append(val)
d = pd.DataFrame(out).sort_values("best_s")
d.to_csv("geometric-screen.csv", index=False, float_format="%.8f")
print(
    "geometric",
    len(d),
    "unique Hip",
    d.hip.nunique(),
    "dark sky and height",
    d.dark.sum(),
    "pass",
    d.pass_screen.sum(),
    "strict",
    d.strict.sum(),
    "bright",
    d.if_brighter_1mag.sum(),
    "faint",
    d.if_fainter_1mag.sum(),
    "short",
    d.short.sum(),
)
print(
    d[d.pass_screen]
    .sort_values("V")[
        [
            "hip",
            "proper",
            "V",
            "time_utc",
            "alt",
            "sun_alt",
            "app_mag",
            "drop_mag",
            "duration_ms",
            "strict",
        ]
    ]
    .head(12)
    .round(2)
    .to_string(index=False)
)

pd.DataFrame(points, columns="id t x y z alt sun strong drop dur".split()).to_csv(
    "sampled.csv", index=False
)
