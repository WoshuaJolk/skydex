"""Offline, barycentric, light-time-corrected orbit fit for R1400-S084.

Positions are in au and velocities are in au/day, in ICRS axes.
Obstime is the time of reception. Observer vectors include spacecraft parallax.
The input table contains Sun and planetary-system centers from JPL DE440s.
"""

from dataclasses import dataclass
from pathlib import Path
import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.linalg import cholesky
from astropy.time import Time

base = Path(__file__).resolve().parent
T, step, first, last = 61400.0, 10.0, -130, 2
au, sec = 149597870.7, 206264.806247
mu = pd.read_csv(base / "gm.csv").GM.values
eph = pd.read_csv(base / "planets.csv")
assert np.allclose(eph.tdb, T + np.arange(first * 2, last * 2 + 1) * step / 2.0)
bodies = eph.to_numpy()[:, 1:].reshape((-1, len(mu), 3))


def pred(z, t, ob):
    """Propagate with fixed steps and cubic Hermite interpolation.
    Times must lie inside the supplied ephemeris table, including light time.
    """
    x = np.empty((last - first + 1, 3))
    v = np.empty_like(x)
    x[-first], v[-first] = z[:3], z[3:]

    def acceleration(p, j):
        d = bodies[j] - p
        return np.sum(d * (mu / np.sum(d * d, axis=1) ** 1.5)[:, None], axis=0)

    for order in [-1, 1]:
        h = step * order
        for i in range(-first, 0 if order < 0 else last - first, order):
            a = acceleration(x[i], 2 * i)
            b = acceleration(x[i] + v[i] * h / 2 + a * h**2 / 8, 2 * i + order)
            c = acceleration(x[i] + v[i] * h + b * h**2 / 2, 2 * i + 2 * order)
            x[i + order] = x[i] + v[i] * h + (a + 2 * b) * h**2 / 6
            v[i + order] = v[i] + (a + 4 * b + c) * h / 6
    t = np.asarray(t) - T
    ts = t.copy()
    for _ in range(4):
        w = ts / step - first
        k = np.floor(w).astype(int)
        assert np.all((k >= 0) & (k < last - first))
        f = (w - k)[:, None]
        g = 1 - f
        p = (
            x[k] * (g * g * (1 + 2 * f))
            + x[k + 1] * (f * f * (1 + 2 * g))
            + v[k] * (step * g * g * f)
            - v[k + 1] * (step * f * f * g)
            - ob
        )
        ts = t - norm(p) / 173.14463267
    return unit(p)


def norm(v):
    return np.linalg.norm(v, axis=-1)


def unit(v):
    return v / norm(v)[..., None]


def axes(ra, dec):
    a, d = np.deg2rad([ra, dec])
    c, s = np.cos, np.sin
    return [
        np.stack(l, axis=-1)
        for l in [
            [c(a) * c(d), s(a) * c(d), s(d)],
            [-s(a), c(a), 0 * a],
            [-c(a) * s(d), -s(a) * s(d), c(d)],
        ]
    ]


def ang(v):
    u = unit(v)
    return np.rad2deg(np.arctan2(u[..., 1], u[..., 0])) % 360, np.rad2deg(
        np.arcsin(u[..., 2])
    )


def elements(z):
    p = z[:, :3]
    v = z[:, 3:]
    r = norm(p)
    inva = 2 / r - norm(v) ** 2 / mu.sum()
    h = np.cross(p, v)
    hh = norm(h) ** 2 / mu.sum()
    ecc = np.sqrt(np.maximum(0, 1 - hh * inva))
    peri = hh / (1 + ecc)
    eclipole = axes(270, 66.56071)[0]
    i = np.rad2deg(np.arccos((h @ eclipole) / norm(h)))
    return np.array([r, 1 / inva, peri, ecc, i]).T


def observations(tm, ob, ra, de, sd, lab=None):
    q = pd.DataFrame(
        dict(tdb=np.atleast_1d(tm), ra=np.atleast_1d(ra), de=np.atleast_1d(de), sig=sd)
    )
    q[["ox", "oy", "oz"]] = np.atleast_2d(ob)
    if lab is not None:
        q["label"] = lab
    return q


def directions(z, d):
    return pred(z, d.tdb.values, d[["ox", "oy", "oz"]].to_numpy())


def tosky(z, d):
    return ang(directions(z, d))


def tangent(v, e, n):
    return np.column_stack([(v * e).sum(1), (v * n).sum(1)]) * sec


def contour(z, basis, d):
    v = directions(z, d)
    ra, de = ang(v)
    _, e, n = axes(ra, de)
    delta = np.stack(
        [
            tangent(directions(z + r, d) - directions(z - r, d), e, n) * 0.5
            for r in basis.T
        ],
        axis=2,
    )
    cov = delta @ np.swapaxes(delta, 1, 2)
    sd = np.sqrt(np.linalg.eigvalsh(cov))
    r = d.copy()
    r["ra"] = ra
    r["de"] = de
    r["s1"] = sd[:, 1]
    r["s2"] = sd[:, 0]
    return r, delta


def make_obs():
    r = pd.read_csv(base / "roman.csv")
    r["source"] = "Roman"
    r["group"] = r.origin
    r["label"] = r.exposure
    return r


def fitall():
    record = pd.read_csv(base / "models.csv").iloc[-1]
    z = record[["x", "y", "z", "vx", "vy", "vz"]].to_numpy(float)
    B = np.loadtxt(base / (record.model + "-basis.csv"), delimiter=",")
    d = pd.read_csv(base / "chips.csv").rename(
        columns={"tile": "label", "ra0": "ra", "de0": "de"}
    )
    return z, B, pd.concat([make_obs(), d], ignore_index=True)
