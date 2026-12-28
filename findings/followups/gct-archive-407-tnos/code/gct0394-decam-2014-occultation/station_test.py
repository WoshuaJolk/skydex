"""Recalculate the station screen with Earth rotation, using the stored forecast rows."""

from pathlib import Path
import numpy as np
import pandas as pd
from astropy.time import Time
from astropy.utils import iers
import erfa
import warnings
from erfa import ErfaWarning

iers.conf.auto_download = False
iers.conf.auto_max_age = None
warnings.filterwarnings("ignore", category=ErfaWarning)
au = 149597870.7
sec = 206264.806247


def norm(v):
    return np.linalg.norm(v, axis=-1)


def unit(v):
    return v / norm(v)[..., None]


def axes(ra, dec):
    a, d = np.deg2rad([ra, dec])
    c, s = np.cos, np.sin
    return [
        np.array(l)
        for l in [
            [c(a) * c(d), s(a) * c(d), s(d)],
            [-s(a), c(a), 0],
            [-c(a) * s(d), -s(a) * s(d), c(d)],
        ]
    ]


s = pd.read_csv("stations.csv", dtype={"site": str})
assert len(s) == 2711
a = np.deg2rad(s.lon)
xyz = np.c_[s.cos * np.cos(a), s.cos * np.sin(a), s.sin] * 6378.137
up = unit(xyz / [1.0, 1.0, 0.99330562])
df = pd.read_csv("site-forecast.csv", dtype={"id": str})
p = df[df.model == "late"]
assert len(p) == p.id.nunique() == 64


def at(r, star):
    b, e, n = axes(star.ra, star.dec)
    t = Time(r.mjd, format="mjd", scale="utc")
    rot = erfa.c2t06a(t.tt.jd1, t.tt.jd2, t.ut1.jd1, t.ut1.jd2, 0.0, 0.0)
    sun = np.array([r.sun_x, r.sun_y, r.sun_z])
    V = np.stack([e, n], axis=1)
    ii = np.arange(len(s))
    # Fit a line to geocentric motion, known from the miss and signed cross direction.
    across = unit(np.array([r.east, r.north])) * np.sign(r.cross)
    velo = np.array([across[1], -across[0]]) * r.v_km_s
    z = np.array([r.east, r.north]) * r.r * au / sec
    L = xyz[ii].copy()
    dt = np.zeros(len(ii))
    for k in range(4):
        a = -7.292115e-5 * dt
        xx = L[:, 0] * np.cos(a) + L[:, 1] * np.sin(a)
        yy = -L[:, 0] * np.sin(a) + L[:, 1] * np.cos(a)
        uv = np.c_[xx, yy, L[:, 2]]
        vv = np.stack([-yy, xx, xx * 0], 1) * 7.292115e-5
        u = z + dt[:, None] * velo - uv @ (rot @ V)
        dv = velo - vv @ (rot @ V)
        dt -= (u * dv).sum(1) / (dv * dv).sum(1)
    site = unit(uv / [1, 1, 0.99330562])
    alt = np.rad2deg(np.arcsin(site @ (rot @ b)))
    sa = np.rad2deg(np.arcsin(site @ (rot @ sun)))
    miss = (dv[:, 0] * u[:, 1] - dv[:, 1] * u[:, 0]) / norm(dv)
    return pd.DataFrame(
        dict(
            id=r.id,
            g=r.g,
            model=r.model,
            index=ii,
            site=s.site.to_numpy()[ii],
            alt=alt,
            sun=sa,
            miss_km=miss,
            closest_mjd=r.mjd + dt / 86400,
            sigma=r.cross_sd_km,
            time_sigma=r.time_sd_s,
        )
    )


groups = []
for j, r in p.iterrows():
    g = df[(df.id == r.id) & (abs(df.mjd - r.mjd) < 0.5)]
    star = r
    event = pd.concat([at(k, star) for k in g.itertuples()])
    f = event[event.model == "late"].copy()
    if not len(f):
        continue
    w = event.pivot(index="site", columns="model", values="miss_km")
    f = f.merge(w, on="site", how="left")
    f["variants_worst"] = (
        f[["late", "inflated", "with_separate_2025", "May8", "May9"]].abs().max(axis=1)
    )
    f["time"] = Time(f.closest_mjd.to_numpy(), format="mjd").iso
    groups.append(f)
u = pd.concat(groups, ignore_index=True)
u = u[(u.sun < -12) & (u.alt > 20)].copy()
u = u.sort_values("variants_worst")
v = u.groupby("id", sort=False).head(1).sort_values("g")
print(
    "events",
    len(p),
    "any viable station",
    u.id.nunique(),
    "nominal <100km",
    u[u.miss_km.abs() < 100].id.nunique(),
    "robust center <100km",
    u[u.variants_worst < 100].id.nunique(),
)

assert u[u.miss_km.abs() < 100].id.nunique() == 36
assert u[u.variants_worst < 100].empty
assert u[["late", "inflated", "with_separate_2025", "May8", "May9"]].notna().all().all()
j = v[v.id == "4064105283421045760"].iloc[0]
print(
    "June station",
    j.site,
    "nominal km",
    round(abs(j.late), 1),
    "worst km",
    round(j.variants_worst, 1),
)
assert (
    j.site == "E05" and round(abs(j.late)) == 45 and abs(j.variants_worst - 292.5) < 1
)
