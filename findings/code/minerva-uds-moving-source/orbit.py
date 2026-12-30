"""Offline, barycentric, light-time-corrected orbit fit for MINERVA.

Positions are in au and velocities are in au/day, in ICRS axes.
Obstime is the time of reception. Observer vectors include topocentric parallax.
The input table contains Sun and planetary-system centers from JPL DE440s.
"""

from dataclasses import dataclass
from pathlib import Path
import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.linalg import cholesky
from astropy.time import Time

base = Path(__file__).resolve().parent
T, step, first, last = 60881.7, 0.45, -16, 16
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


def fit(d,z0,floor=0.,night=0.,robust=False):
    u,e,n=axes(d.ra.values,d.dec.values)
    cov=np.diag(d.sigma.values**2+floor**2)
    for ix in d.groupby('date').indices.values():
        cov[np.ix_(ix,ix)]+=night**2
    inv=np.linalg.inv(np.linalg.cholesky(cov))
    obs=d[['ox','oy','oz']].values
    def raw(z):
        q=pred(z,d.tdb.values,obs)-u
        return np.c_[(e*q).sum(1),(n*q).sum(1)]*sec
    def fun(z):return (inv@raw(z)).ravel()
    def jac(z):
        diff=np.r_[[1e-5]*3,[1e-7]*3]
        return np.array([(fun(z+j)-fun(z-j))/(2*f) for j,f in zip(np.diag(diff),diff)]).T
    out=least_squares(fun,z0,jac=jac,x_scale='jac',loss='soft_l1' if robust else 'linear',ftol=1.e-10,xtol=1.e-12)
    dr=raw(out.x)
    return out.x,dr,fun(out.x)@fun(out.x),np.linalg.inv(out.jac.T@out.jac)
