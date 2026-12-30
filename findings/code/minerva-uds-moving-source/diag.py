"""Review the 2 degree proximity flags raised by the repository. Approximate geometry only."""

from pathlib import Path
import os
import numpy as np, pandas as pd
from scipy.interpolate import RectBivariateSpline

from astropy.time import Time
from astropy.coordinates import get_body_barycentric

root = Path(__file__).resolve().parent
os.chdir(root)
d = pd.read_csv("standard-grid.csv").sort_values(["rho", "rad"])
u = pd.read_csv("cone.csv")
r = np.unique(d.rho)
v = np.unique(d.rad)
splines = [
    RectBivariateSpline(r, v, d[l].values.reshape(len(r), len(v)))
    for l in ["x", "y", "z", "u", "v", "w", "chi"]
]
mu = 0.00029631


def calc(rv, t, ob, H):
    y = np.stack([s.ev(*rv) for s in splines], axis=-1)
    p = y[..., :3]
    w = y[..., 3:6]
    chi = y[..., 6]
    speed = lambda p: np.linalg.norm(p, axis=-1, keepdims=True)
    esc = (speed(w) * np.sqrt(speed(p) / (2 * mu)))[..., 0]
    # Barycentric point-mass approximation and one light-time evaluation.
    x = p
    dt = (t - speed(x - ob) / 173.1446) / 48
    a = lambda x: -mu * x / speed(x) ** 3
    for _ in range(48):
        e = a(x)
        m = a(x + w * dt / 2 + e * dt**2 / 8)
        h = x + w * dt + (e + 2 * m) * dt**2 / 6
        w = w + (e + 4 * m + a(h)) * dt / 6
        x = h
    ray = (x - ob) / speed(x - ob)
    return np.concatenate(
        [
            (ray - H) * 206264.8,
            np.maximum(0, esc[..., None] - 1),
            np.maximum(0, chi[..., None] - d.chi.min() - 25),
        ],
        axis=-1,
    )


def estimate(x):
    t = Time(x.mjd, scale="utc", format="mjd")
    a, b = np.deg2rad([x.ra, x.dec])
    h = np.array([np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)])
    obs = get_body_barycentric("earth", t).xyz.to_value("au")
    if x.l2:
        obs *= 1.01

    def fun(q):
        return calc(q, t.tdb.mjd - 60881.7, obs, h)

    q = np.array(
        np.meshgrid(np.linspace(17, 64, 236), np.linspace(-0.004, 0.004, 41))
    ).reshape((2, -1))
    z = fun(q)
    allowed = (z[:, 3:] == 0).all(1)
    scores = np.linalg.norm(z[:, :3], axis=1)
    i = np.argmin(np.where(allowed, scores, np.inf))
    return [*q[:, i], scores[i], allowed.sum()]


if __name__ == "__main__":
    out = []
    for x in u.query("moving and mjd==mjd").itertuples():
        rec = [x.slug, *estimate(x)]
        print(rec[0], np.round(rec[1:], 4), flush=True)
        out.append(rec)
    pd.DataFrame(
        out, columns="slug range_au radial_au_day offset_arcsec sampled".split()
    ).to_csv("separations.csv", index=False, float_format="%.7f")


def roman():
    from scipy.interpolate import CubicSpline

    coords = pd.read_csv("roman-observer.csv")
    f = CubicSpline(coords.mjd_utc, coords.values[:, 1:], axis=0)
    x = pd.read_csv("roman.csv")
    q = np.array(
        np.meshgrid(np.linspace(17, 64, 236), np.linspace(-0.004, 0.004, 41))
    ).reshape((2, -1))
    epochs = np.linspace(coords.mjd_utc.min(), coords.mjd_utc.max(), 17)
    tests = []
    for t in epochs:
        z = calc(q, Time(t, format="mjd").tdb.mjd - 60881.7, f(t), np.zeros(3))
        ok = (z[:, 3:] == 0).all(1)
        tests.append(z[ok, :3])
    interp = CubicSpline(epochs, np.array(tests), axis=0)
    rows = []
    for v in x.itertuples():
        a, b = np.deg2rad([v.ra_deg, v.dec_deg])
        h = np.array([np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)])
        delta = np.linalg.norm(interp(v.mjd_utc) - h * 206264.8, axis=1)
        i = np.argmin(delta)
        rows.append([v.id, *q[:, ok][:, i], delta[i]])
    out = pd.DataFrame(
        rows, columns=["id", "range_au", "radial_au_day", "offset_arcsec"]
    )
    out.to_csv("roman-distance.csv", index=False, float_format="%.6f")
    print(out.nsmallest(5, "offset_arcsec"))


if __name__ == "__main__":
    roman()
