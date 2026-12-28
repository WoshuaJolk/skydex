"""Data access, tangent rotations, smooth Galactic reference and radial-velocity diagnostic."""

from pathlib import Path
import io
import json
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent


def read(name):
    path = ROOT / (name + ".csv")
    if path.exists():
        return pd.read_csv(path)
    rows = json.loads((ROOT / "auxiliary.json").read_text())[name]
    return pd.read_csv(io.StringIO("\n".join(rows)))


def vectors(d):
    return {
        k: (
            vectors(v)
            if isinstance(v, dict)
            else (
                [np.array(x) for x in v]
                if k in ("extended_field", "extended_even_field")
                else np.array(v)
            )
        )
        for k, v in d.items()
    }


PAR = vectors(json.loads((ROOT / "models.json").read_text()))


def decode():
    return vectors(json.loads((ROOT / "blind-lock.json").read_text()))


rad = np.pi / 180
K = 4.74047046
T = 0.001022712165


def xyz(a, b):
    a, b = np.broadcast_arrays(np.asarray(a) * rad, np.asarray(b) * rad)
    return np.stack((np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)), axis=-1)


def ang(u):
    return np.rad2deg(np.arctan2(u[..., 1], u[..., 0])), np.rad2deg(
        np.arctan2(u[..., 2], np.hypot(u[..., 0], u[..., 1]))
    )


def norm(x):
    return np.linalg.norm(x, axis=-1)


def unit(x):
    return x / norm(x)[..., None]


def tangent(a, b):
    return xyz(a + 90, 0), xyz(a, b + 90)


def pmrot(a, b, m):
    p, q = ang(xyz(a, b) @ m.T)
    E, N = tangent(a, b)
    e, n = tangent(p, q)
    l = np.sum((E @ m.T) * e, axis=-1)
    s = np.sum((E @ m.T) * n, axis=-1)
    return p, q, l, s


class Frame:
    def __init__(self):
        self.m = PAR["frame_icrs"]
        self.t = read("reference").rename(
            columns={"x": "phi1", "rv": "radial_velocity"}
        )

    def sky(self, x, y):
        a, b = ang(xyz(x, y) @ self.m)
        return a % 360, b

    def rot(self, a, b):
        return ang(xyz(a, b) @ self.m.T)

    def vals(self, x, key):
        return np.interp(x, self.t.phi1, self.t[key])

    def transform(self, a):
        a = a.copy()
        p, q, l, s = pmrot(a.ra.values, a.dec.values, self.m)
        a["x"] = p
        a["y"] = q
        a["mux"] = l * a.pmra - s * a.pmdec
        a["muy"] = s * a.pmra + l * a.pmdec
        r, d, c = a.pmra_error, a.pmdec_error, a.pmra_pmdec_corr
        a["errx"] = np.sqrt((l * r) ** 2 + (s * d) ** 2 - 2 * l * s * r * d * c)
        a["erry"] = np.sqrt((s * r) ** 2 + (l * d) ** 2 + 2 * l * s * r * d * c)
        a["cov"] = l * s * (r * r - d * d) + (l * l - s * s) * c * r * d
        return a


fy = Frame()


class Model:
    def __init__(self):
        self.R = PAR["frame_galactic"]
        self.vs = PAR["solar_velocity"]
        self.origin = PAR["solar_position"]
        self.pot = PAR["potential"]
        self.orbit = read("perspective")

    def tr(self, x, p):
        if not np.allclose(p, decode()["orbit"]):
            raise ValueError("Only the frozen reference orbit is tabulated.")
        return np.column_stack(
            [
                np.interp(x, self.orbit.x, self.orbit[k])
                for k in ["beta", "dist", "mux", "muy", "rv"]
            ]
        )

    def state(self, x, y, d, u, v, r):
        e, n = tangent(np.asarray(x), np.asarray(y))
        b = xyz(x, y)
        pos = (b * np.asarray(d)[..., None]) @ self.R + self.origin
        vel = (
            b * np.asarray(r)[..., None]
            + (e * np.asarray(u)[..., None] + n * np.asarray(v)[..., None])
            * np.asarray(d)[..., None]
            * K
        ) @ self.R + self.vs
        return np.ascontiguousarray(np.concatenate([pos, vel], axis=-1))

    def obs(self, z):
        w = (z[:, :3] - self.origin) @ self.R.T
        d = norm(w)
        v = (z[:, 3:] - self.vs) @ self.R.T
        x, y = ang(w)
        e, n = tangent(x, y)
        u = np.sum(v * e, axis=-1) / d / K
        dy = np.sum(v * n, axis=-1) / d / K
        vr = np.sum(v * unit(w), axis=-1)
        return np.c_[x, y, d, u, dy, vr]


def refcoef(m, x, p):
    b, d, u, v, r = m.tr(np.asarray(x), p).T
    return (r * np.cos(b * rad) - K * d * v * np.sin(b * rad)) / (K * d * u)


def loadp(k=3):
    return PAR["extended"][str(k)]


def transform(p, k, shift=0.85, span=2.45, back=False):
    q = p.copy()
    r = q[-18 * k :].reshape(k, 18)
    scale = span / 1.6
    if back:
        r[:, [10, 11, 12, 14]] *= scale
        r[:, 10] += shift
        r[:, 16] += np.log(scale)
    else:
        r[:, 10] -= shift
        r[:, [10, 11, 12, 14]] /= scale
        r[:, 16] -= np.log(scale)
    return q


def coeff3():
    return transform(loadp(), 3, back=True)[-54:].reshape(3, 18)


def icov(p):
    su, sv = np.exp(p[15:17])
    return su**2, sv**2, su * sv * np.tanh(p[17])


def invnorm(u, v, c0, c1, c2):
    return np.sqrt((u * u * c1 + v * v * c0 - 2 * c2 * u * v) / (c0 * c1 - c2 * c2))


def formula(p):
    b = p[3:6]
    return p[7:10] - p[13] * b, p[10:13] - p[14] * b, p[13], p[14]


def fvel(p, x, y):
    a, b, c, d = formula(p)
    return np.polyval(a[::-1], x / 10) + c * y, np.polyval(b[::-1], x / 10) + d * y


def acceleration(z, p):
    x = np.asarray(z)
    rr = np.sum(x[:, :2] ** 2, axis=1)
    h = x[:, 2]
    a, b, md, c, mb, rc, q, v2 = p
    r = norm(x)
    zz = np.hypot(h, b)
    disk = -43009.1727 * md / (rr + (a + zz) ** 2) ** 1.5
    bulge = -43009.1727 * mb / (r * (r + c) ** 2)
    halo = -v2 / (rr + (h / q) ** 2 + rc**2)
    return (
        x
        * np.c_[
            disk + bulge + halo,
            disk + bulge + halo,
            disk * (a + zz) / zz + bulge + halo / q**2,
        ]
    )


def diagnostic(m, x, y, d, u, v, ux, vx, uy=0.0, vy=0.0):
    X = m.state(x, y, d, u, v, np.zeros_like(x))[:, :3]
    acc = acceleration(X, m.pot) @ m.R.T
    S = m.R @ m.vs
    e, n = tangent(x, y)
    w = xyz(x, y)
    cos = np.cos(y * rad)
    sin = np.sin(y * rad)
    sl = e @ S
    sb = n @ S
    sr = w @ S
    xdot = (K * u + sl / d) / cos
    ydot = K * v + sb / d
    al = np.sum(acc * e, axis=1)
    ab = np.sum(acc * n, axis=1)
    Udot = (ux * xdot + uy * ydot) / rad
    Vdot = (vx * xdot + vy * ydot) / rad
    rl = K * u + cos * xdot
    rb = K * v + ydot
    lu = al - K * d * Udot - K * u * sr + K * d * v * sin * xdot
    bv = ab - K * d * Vdot - K * v * sr - K * d * u * sin * xdot
    vrl = lu / rl
    vrb = bv / rb
    vr = (lu * rl + bv * rb) / (rl**2 + rb**2)
    return pd.DataFrame(
        dict(
            x=x,
            y=y,
            d=d,
            u=u,
            v=v,
            vrl=vrl,
            vrb=vrb,
            vr=vr,
            al=al,
            ab=ab,
            rl=rl,
            rb=rb,
            xdot=xdot,
            ydot=ydot,
            sr=sr,
        )
    )


def nominal(x, k):
    return 10 ** ((np.array([14.89, 14.83, 14.74])[k] + 0.020 * x - 10) / 5)


def fromfit(k, x, y, d=None, p=None, m=None):
    if p is None:
        p = coeff3()[k]
    if d is None:
        d = nominal(x, k)
    if m is None:
        m = Model()
    a, b, uy, vy = formula(p)
    du, dv = fvel(p, x, y)
    u = fy.vals(x, "mux") + du
    v = fy.vals(x, "muy") + dv

    def rate(name):
        return (fy.vals(x + 0.07, name) - fy.vals(x - 0.07, name)) / 0.14

    ux = rate("mux") + (a[1] + 2 * a[2] * x / 10) / 10
    vx = rate("muy") + (b[1] + 2 * b[2] * x / 10) / 10
    return diagnostic(m, x, y, d, u, v, ux, vx, uy, vy)
