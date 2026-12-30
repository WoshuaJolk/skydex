"""Predict MPC ITF J1wc1 from the JMRD227 data on Skydex.

Run python check.py de440s.bsp with numpy, scipy, astropy and jplephem.
Kernel: https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp
Model adapted from James Mifflin's findings/code/jupiter-itf-2011-2026/i-replay.py
(MIT). DE440s tides, Jupiter J2 and orbit-averaged Galilean quadrupole.
Topocentric, iterated light time, unweighted tangent-plane least squares.
"""

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 skydex contributors. See LICENSE-CODE.
from pathlib import Path
import sys, csv, json
import numpy as np, erfa
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation
from astropy.time import Time
from astropy.utils import iers
from jplephem.spk import SPK

iers.conf.auto_download = False
iers.conf.auto_max_age = None
AU = 149597870.7
C = 173.14463267424
AS = 180 * 3600 / np.pi
DAY = 86400.0
gm = (
    np.array(
        [
            132712440041.9394,
            22031.86855,
            324858.592,
            403503.23550,
            42828.375816,
            126712764.10,
            37940584.8418,
            5794556.40,
            6836527.10,
            975.5,
        ]
    )
    * DAY**2
    / AU**3
)
bodies = [10, 1, 2, 3, 4, 5, 6, 7, 8, 9]
if len(sys.argv) not in (2, 3):
    sys.exit("Usage: python check.py de440s.bsp [output.csv]")
kernel = SPK.open(sys.argv[1])
grid = np.arange(52270, 60690)
daily = np.empty((len(grid), len(bodies), 6))
for i, b in enumerate(bodies):
    p, v = kernel[0, b].compute_and_differentiate(grid + 2400000.5)
    daily[:, i, :3] = p.T / AU
    daily[:, i, 3:] = v.T / AU


def planets(t):
    k = int(np.floor(t)) - grid[0]
    u = t - np.floor(t)
    a, b = daily[k : k + 2]
    return (
        a[:, :3] * (1 - 3 * u * u + 2 * u**3)
        + a[:, 3:] * (u - 2 * u * u + u**3)
        + b[:, :3] * (3 * u * u - 2 * u**3)
        + b[:, 3:] * (u**3 - u * u)
    )


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def sky(ra, dec):
    a, d = np.deg2rad(ra), np.deg2rad(dec)
    return np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], axis=-1)


sites = {}
# Station constants from the MPC observatory code list
for line in [
    "304 289.308580.875513-0.482346",
    "568 204.5278 0.94171 +0.33725 ",
    "T09 204.523960.941711+0.337239",
    "T14 204.531090.941717+0.337240",
    "W84 289.193580.865572-0.499793",
]:
    lon, r, z = float(line[4:13]), float(line[13:21]), float(line[21:30])
    sites[line[:3]] = (
        np.array([r * np.cos(np.radians(lon)), r * np.sin(np.radians(lon)), z]) * 6378.137 / AU
    )


def setup(rows):
    t = Time([float(x["mjd_utc"]) for x in rows], format="mjd", scale="utc")
    spin = erfa.c2t06a(
        t.tt.jd1, t.tt.jd2, t.ut1.jd1, t.ut1.jd2, np.zeros(len(t)), np.zeros(len(t))
    )
    ob = (kernel[0, 3].compute(t.tdb.jd) + kernel[3, 399].compute(t.tdb.jd)).T / AU
    ob += np.einsum("nji,nj->ni", spin, np.array([sites[x["stn"]] for x in rows]))
    u = sky([float(x["ra_deg"]) for x in rows], [float(x["dec_deg"]) for x in rows])
    east = unit(np.cross([0.0, 0.0, 1.0], u))
    bas = np.stack([east, np.cross(u, east)], axis=1)
    return t.tdb.mjd, ob, u, bas


eye = np.eye(3)


class Model:
    def __init__(self):
        self.p = 5
        self.mu = gm[self.p]
        self.other = np.arange(len(gm)) != self.p
        self.pole = sky(268.056595, 64.495303)
        mq = np.array([5959.916, 3202.712, 9887.833, 7179.283])
        aq = np.array([421800, 671100, 1070400, 1882700])
        self.q = (
            0.0146965735 * 71492**2 * (126686534.9 / 126712764.1)
            + np.sum(mq * aq**2) / (2 * 126712764.1)
        ) / AU**2

    def rhs(self, t, y):
        x = y[:3]
        r = np.linalg.norm(x)
        ps = planets(t)
        d = ps[self.other] - ps[self.p]
        v = d - x
        v2 = np.sum(v * v, axis=1)
        w = gm[self.other] / v2**1.5
        a = -self.mu * x / r**3 + np.sum(
            w[:, None] * v - (gm[self.other] / np.sum(d * d, axis=1) ** 1.5)[:, None] * d,
            axis=0,
        )
        grad = (
            self.mu / r**3 * (3 * np.outer(x, x) / r**2 - eye)
            + 3 * (v.T * (w / v2)) @ v
            - w.sum() * eye
        )
        if self.q:
            z = x @ self.pole
            g = 5 * z * z / r**2 - 1
            b = g * x - 2 * z * self.pole
            fac = 1.5 * self.mu * self.q / r**5
            a += fac * b
            grad += fac * (
                g * eye
                + np.outer(x, 10 * z * self.pole / r**2 - 10 * z * z * x / r**4)
                - 2 * np.outer(self.pole, self.pole)
                - 5 * np.outer(b, x) / r**2
            )
        phi = y[6:].reshape(6, 6)
        return np.r_[y[3:6], a, phi[3:].ravel(), (grad @ phi[:3]).ravel()]

    def pred(self, ep, st, tdb, ob, rtol=2e-10):
        init = np.r_[st, np.eye(6).ravel()]
        ends = [min(tdb.min() - 0.13, ep - 0.01), max(tdb.max() + 0.01, ep + 0.01)]
        sols = [
            solve_ivp(
                self.rhs,
                (ep, end),
                init,
                method="DOP853",
                rtol=rtol,
                atol=rtol * 0.001,
                dense_output=True,
            )
            for end in ends
        ]
        if not all(s.success for s in sols):
            raise RuntimeError("integration failed")
        delay = np.zeros(len(tdb))
        for _ in range(5):
            te = tdb - delay
            y = np.array([sols[int(t >= ep)].sol(t) for t in te])
            pos = kernel[0, self.p].compute(te + 2400000.5).T / AU
            vec = pos + y[:, :3] - ob
            dist = np.linalg.norm(vec, axis=1)
            delay = dist / C
        u = vec / dist[:, None]
        _, vel = kernel[0, self.p].compute_and_differentiate(te + 2400000.5)
        vel = vel.T / AU + y[:, 3:6]
        jac = y[:, 6:].reshape(-1, 6, 6)[:, :3]
        dte = -np.einsum("ni,nij->nj", u, jac) / (C + np.sum(u * vel, axis=1))[:, None]
        jac += vel[:, :, None] * dte[:, None, :]
        jac = (
            (jac - u[:, :, None] * np.einsum("ni,nij->nj", u, jac)[:, None, :])
            / dist[:, None, None]
            * AS
        )
        return u, jac

    def res(self, ep, st, arr, rtol=2e-10):
        t, ob, u, bas = arr
        pr, j = self.pred(ep, st, t, ob, rtol)
        return np.einsum("nij,nj->ni", bas, u - pr) * AS, -np.einsum(
            "nik,nkj->nij", bas, j
        ).reshape(-1, 6)


def rms(rr):
    return np.sqrt(np.mean(np.sum(rr * rr, axis=1)))


def decode(line):
    assert len(line) == 80
    day = Time(line[15:25].replace(" ", "-"), scale="utc").mjd + float(line[25:32])
    h, m, s = map(float, line[32:44].split())
    d, a, b = map(float, line[45:56].split())
    return dict(
        mjd_utc=day,
        stn=line[77:80],
        ra_deg=15 * (h + m / 60 + s / 3600),
        dec_deg=(-1 if line[44] == "-" else 1) * (d + a / 60 + b / 3600),
    )


def start(elements):
    # Parent's rounded ecliptic elements at 2025-01-01 TDB.
    a, e = elements["a_mkm"] * 1e6 / AU, elements["e"]
    m = np.radians(elements["M_deg"])
    E = m
    for _ in range(8):
        E -= (E - e * np.sin(E) - m) / (1 - e * np.cos(E))
    rot = Rotation.from_euler("x", 84381.448 / 3600, degrees=True) * Rotation.from_euler(
        "ZXZ", [elements["om_deg"], elements["i_deg"], elements["w_deg"]], degrees=True
    )
    c, s, f = np.cos(E), np.sin(E), np.sqrt(1 - e**2)
    return np.r_[
        a * rot.apply([c - e, f * s, 0]),
        np.sqrt(gm[5] / a) / (1 - e * c) * rot.apply([-s, f * c, 0]),
    ]


here = Path(__file__).resolve().parent
parent = here.parents[3] / "code" / here.parents[1].name
data = (parent / "jmrd_all_combined.txt").read_text().splitlines()
published = [decode(s) for s in data if s[5:12] == "JMRD227"]
extra = [decode(s) for s in (here / "J1wc1.txt").read_text().splitlines()]
elements = next(
    x for x in json.loads((parent / "orbits.json").read_text()) if x["name"] == "JMRD227"
)
assert len(published) == 32 and len(extra) == 3
arr = setup(published + extra)
mask = np.arange(35) < 32
outside = mask & ((arr[0] < 55197) | (arr[0] >= 55562))
assert outside.sum() == 27
model = Model()
epoch = 60676.0
seed = start(elements)


def test(use):
    # Refit each subset separately, starting on the published orbital branch.
    # Only rows selected by use enter the least-squares corrections.
    state = seed.copy()
    for _ in range(6):
        residual, jac = model.res(epoch, state, arr)
        step = np.linalg.lstsq(
            jac.reshape(-1, 2, 6)[use].reshape(-1, 6), -residual[use].ravel(), rcond=None
        )[0]
        state += step
        if np.max(np.abs(jac @ step)) < 0.0001:
            break
    else:
        raise RuntimeError("Did not converge")
    r, _ = model.res(epoch, state, arr, rtol=2e-11)
    print("N", use.sum(), "fit RMS", rms(r[use]), "J1wc1 RMS", rms(r[-3:]), flush=True)
    print("O-C east, north and radial (arcsec)")
    print(np.c_[r[-3:], np.linalg.norm(r[-3:], axis=1)], flush=True)
    return r


base = test(mask)
held = test(outside)
combined = test(np.ones(35, bool))
kernel.close()

if len(sys.argv) == 3:
    with open(sys.argv[2], "w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(
            [
                "sample",
                "station",
                "mjd_utc",
                "east_arcsec",
                "north_arcsec",
                "radial_arcsec",
                "no_2010_radial_arcsec",
                "joint_radial_arcsec",
            ]
        )
        for i, row in enumerate(published + extra):
            sample = "JMRD227 fit" if mask[i] else "J1wc1 prediction"
            values = [
                *base[i],
                np.linalg.norm(base[i]),
                np.linalg.norm(held[i]),
                np.linalg.norm(combined[i]),
            ]
            writer.writerow(
                [sample, row["stn"], f"{row['mjd_utc']:.6f}", *[f"{v:.5f}" for v in values]]
            )
