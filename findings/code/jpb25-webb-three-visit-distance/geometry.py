"""Independent chord and observed-parallax curvature tests."""

from pathlib import Path
import numpy as np, pandas as pd
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import root, least_squares, minimize_scalar

from numpy.linalg import norm

sec = 180 * 3600 / np.pi
c = 173.144632674

pole = np.array([0.0, -0.397777156, 0.917482062])


def frame(ra, de):
    a, b = np.deg2rad([ra, de])
    co, si = np.cos, np.sin
    return np.array(
        [
            [co(a) * co(b), si(a) * co(b), si(b)],
            [-si(a), co(a), 0.0],
            [-co(a) * si(b), -si(a) * si(b), co(b)],
        ]
    )


BASE = Path(__file__).resolve().parent


def read():
    return (
        pd.read_csv(BASE / "visits.csv")
        .query("variant=='base'")
        .sort_values("tdb")
        .copy()
    )


def ephemeris():
    q = pd.read_csv(BASE / "webb.csv").to_numpy(float)
    return CubicHermiteSpline(q[:, 0], q[:, 1:4], q[:, 4:])


def proj(t, xyz):
    return (xyz[:, 1:] / xyz[:, :1]) * sec


def measurements(tab):
    B = frame(209.4, -10.87)
    H = np.stack([frame(v.ra, v.de)[0] for v in tab.itertuples()])
    t = tab.tdb.to_numpy()
    obs = ephemeris()(t)
    x = proj(t, H @ B.T)
    s = obs @ B.T
    return B, H, t, obs, x, s


def chord(tab, verbose=True):
    B, H, t, obs, x, s = measurements(tab)
    if len(tab) != 3:
        raise ValueError
    c1 = (t[1] - t[0]) / (t[2] - t[0])
    W = np.array([-(1 - c1), 1.0, -c1])
    y = W @ x
    # exact alpha/BK constant-z barycentric approximation
    u = W @ (x * s[:, 0, None] - s[:, 1:] * sec)
    z = u @ u / (u @ y)
    if verbose:
        print("epochs d from 59974", t - 59974)
        print("angle east/north", x.round(3), "observer xyz AU", s.round(5))
        print(
            "AB,AC,BC arcsec/day",
            np.c_[np.diff(x, axis=0) / np.diff(t)[:, None]].round(5),
            (x[2] - x[0]) / (t[2] - t[0]),
        )
        print("curvature mas, vector", y * 1000, u, "estimated range", z)
    return z, y, u


P = pd.read_csv(BASE / "planets.csv")
PV = P["x y z vx vy vz".split()].to_numpy().reshape(-1, 2, 3)
GM = P.GM.to_numpy()
mu = sum(GM)


def gravity(r, v):
    y = PV[:, 0] - r
    u = PV[:, 1] - v
    k = GM / norm(y, axis=1) ** 3
    a = k @ y
    j = k @ (u - 3 * y * ((y * u).sum(axis=1) / (y * y).sum(axis=1))[:, None])
    return a, j


def elem(r, v):
    ang = np.cross(r, v)
    R = norm(r)
    h = norm(ang)
    inc = np.degrees(np.arccos(ang @ pole / h))
    w = h * h / (R * mu)
    emin = abs(1.0 - w)
    amin = R / (2.0 - w)
    return inc, emin, amin, norm(v) * np.sqrt(R / (2 * mu)), r @ v / R


class Arc:
    def __init__(self, tab):
        self.tab = tab
        B, H, t, obs, x, s = measurements(tab)
        self.B = B
        self.H = H
        self.t = t
        self.obs = obs
        self.x = x
        self.s = s
        self.L = np.stack([frame(a.ra, a.de)[1:] for a in tab.itertuples()])
        self.dt = t - 59974.0
        self.ephem = ephemeris()
        self.obv = self.ephem.derivative()(t)

    def initial(self, R, vr=0.0, sel=(0, 2)):
        dt = self.dt - R / c
        q = (
            self.x * ((R + vr * dt - self.s[:, 0]) / R)[:, None]
            + self.s[:, 1:] * sec / R
        )
        a = np.c_[np.ones(len(dt)), dt]
        s = np.array(sel)
        return np.linalg.lstsq(a[s], q[s], rcond=None)[0].ravel()

    def state(self, b, R, vr=0.0, kind="radial"):
        xy, vxy = (b * R / sec).reshape(2, 2)
        z = np.sqrt(R * R - xy @ xy)
        vz = (vr * R - xy @ vxy) / z if kind == "radial" else vr
        return np.r_[z, xy] @ self.B, np.r_[vz, vxy] @ self.B

    def predict(self, b, R, vr=0.0, kind="radial"):
        r, v = self.state(b, R, vr, kind)
        a, j = gravity(r, v)
        dt = self.dt - R / c
        for k in range(4):
            d = dt[:, None]
            w = r + d * (v + d * (0.5 * a + d * j / 6.0)) - self.obs
            rho = norm(w, axis=1)
            dt = self.dt - rho / c
        h = w / rho[:, None]
        vel = v + d * (a + 0.5 * j * d)
        top = (1 + (self.obv * h).sum(1) / c) / (1 + (vel * h).sum(1) / c)
        vel = vel * top[:, None] - self.obv
        ve = vel - h * (vel * h).sum(1)[:, None]
        resid = np.einsum("ij,ikj->ik", h - self.H, self.L) * sec
        rate = np.einsum("ij,ikj->ik", ve / rho[:, None], self.L) * sec / 24.0
        return resid, rate

    def pair(self, R, vr=0.0, sel=(0, 2), kind="radial"):
        b = self.initial(R, vr, sel)

        def fun(z):
            return self.predict(z, R, vr, kind)[0][list(sel)].ravel()

        z = root(fun, b, tol=1.0e-10)
        if norm(z.fun) > 1.0e-7:
            raise ArithmeticError((R, vr, sel, z.message, z.fun))
        r, v = self.state(z.x, R, vr, kind)
        off, vel = self.predict(z.x, R, vr, kind)
        inc, e, a, esc, dot = elem(r, v)
        miss = ({0, 1, 2} - set(sel)).pop()
        return (
            dict(
                pair="".join("ABC"[k] for k in sel),
                vr=vr,
                kind=kind,
                R=R,
                inc=inc,
                e=e,
                a=a,
                vesc=esc,
                vractual=dot,
                withheld="ABC"[miss],
                east=off[miss, 0],
                north=off[miss, 1],
                dr=norm(off[miss]),
                **{
                    k + ax: vel[i, c]
                    for c, ax in enumerate(["e", "n"])
                    for i, k in enumerate("ABC")
                }
            ),
            z.x,
        )
