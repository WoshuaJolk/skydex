"""Recheck candidate acquisition from reduced pairs, including translations of A."""

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from geometry import BASE, frame, sec, ephemeris
from numpy.linalg import norm


def groups():
    return [pd.read_csv(BASE / f"pairs{i}.csv") for i in range(3)]


class Triangles:
    def __init__(self, groups, sign=1):
        q = [
            x[(x.same > 0.06) & x.flux.between(4, 35)].reset_index(drop=True)
            for x in groups
        ]
        self.q = q
        # Rounded clock offset suffices for this acquisition step.
        times = np.array([v.mid.median() for v in q]) + 69.184 / 86400.0
        self.times = times
        dt = (times - times[1]) * 24
        f = dt[0] / dt[2]
        ang = frame(209.35, -10.9)
        pix = np.array([3600 * np.cos(np.deg2rad(-10.9)) / 3540.0, 1.0])
        ep = ephemeris()
        ob = ep(times) @ ang[1:].T * sec * sign
        ob -= ob[1].copy()
        self.n = n = ob[2] * f - ob[0]
        self.app = ep.derivative()(times) @ ang[1:].T * sec / 24 * sign
        self.pos = [v[["X", "Y"]].values * pix for v in q]
        self.vs = [v[["ve", "vn"]].values * pix for v in q]
        a, b, c = self.pos
        j, k = (
            cKDTree(b)
            .sparse_distance_matrix(cKDTree(c), 9.0, output_type="coo_matrix")
            .nonzero()
        )
        dif = c[k] - b[j]
        speed = dif / dt[2]
        self.ref = ref = ob[2] / dt[2]
        self.lo, self.hi = lo, hi = 1.0 / 450, 1.0 / 36
        # Necessary condition only, to reduce the size of pair comparisons.
        zz = np.clip(-speed @ ref / (ref @ ref), lo, hi)
        keep = (norm(dif, axis=1) >= 0.2) & (
            norm(speed + zz[:, None] * ref, axis=1)
            < np.sqrt(2 * 0.000296 * hi) * hi * sec / 24 + 0.012
        )
        self.j = j[keep]
        self.k = k[keep]
        self.speed = speed[keep]
        self.tail = (b[j] + dif * f)[keep]
        self.center = self.tail + n * (lo + hi) * 0.5

    def solve(self, shift=(0.0, 0.0), width=1.0):
        q = self.q
        n = self.n
        P = np.stack(
            [
                n / (n @ n) * 2 / (self.hi - self.lo),
                np.array([-n[1], n[0]]) / norm(n) / (0.75 * width),
            ]
        )
        a, b, c = self.pos
        a = a + np.array(shift)
        ii, x = (
            cKDTree(a @ P.T)
            .sparse_distance_matrix(
                cKDTree(self.center @ P.T), 1.00001, p=np.inf, output_type="coo_matrix"
            )
            .nonzero()
        )
        chord = a[ii] - self.tail[x]
        inv = chord @ n / (n @ n)
        resid = norm(chord - inv[:, None] * n, axis=1)
        rho = 1 / inv
        j, k = self.j[x], self.k[x]
        esc = np.sqrt(2 * 0.000296 / rho) * sec / 24
        v0 = self.speed[x] * rho[:, None] + self.ref
        dm = (v0[:, None, :] - self.app) / rho[:, None, None]
        meas = np.stack([w[u] for w, u in zip(self.vs, [ii, j, k])], 1)
        e = norm(meas - dm, axis=-1)
        valid = (
            (inv > self.lo)
            & (inv < self.hi)
            & (resid < 0.75 * width)
            & (norm(v0, axis=1) < esc + 0.012 * rho)
            & (e.max(1) < 0.39 * width)
        )
        out = []
        for m in np.flatnonzero(valid):
            ids = [ii[m], j[m], k[m]]
            sn = np.array([v.score.iloc[h] for v, h in zip(q, ids)])
            drms = norm(e[m]) / np.sqrt(3)
            rank = (
                np.sum((sn - [8.6, 12.2, 8.7]) ** 2) + 20 * resid[m] ** 2 + 35 * drms**2
            )
            out.append(
                dict(
                    rho=rho[m],
                    rank=rank,
                    drms=drms,
                    off=resid[m],
                    ids=ids,
                    sn=sn,
                    xy=np.stack([a[ii[m]], b[j[m]], c[k[m]]]),
                )
            )
        return out


def endpoint(bank, trial):
    # Approximate ecliptic inclination and minimum eccentricity with equal
    # endpoint radii for the acquisition-stage positions only.
    from geometry import pole, mu, c

    p = trial["xy"][[0, 2]] / [3600 * np.cos(np.deg2rad(-10.9)), 3600.0] + [
        209.35,
        -10.9,
    ]
    h = np.stack([frame(*u)[0] for u in p])
    t = bank.times[[0, 2]]
    ob = ephemeris()(t)
    a = np.sum(ob * h, axis=1)
    R = 279.4
    rho = -a + np.sqrt(R**2 + a * a - np.sum(ob**2, axis=1))
    r = ob + rho[:, None] * h
    v = (r[1] - r[0]) / (t[1] - t[0] - (rho[1] - rho[0]) / c)
    k = np.cross(r[0], v)
    inc = np.rad2deg(np.arccos(k @ pole / norm(k)))
    e = abs(1 - R * (v @ v) / mu)
    return inc, e


def translations(bank, count=256):
    rng = np.random.default_rng(309244)
    ang = rng.uniform(0.0, 2 * np.pi, count)
    shifts = (
        np.stack([np.cos(ang), np.sin(ang)], 1)
        * np.sqrt(rng.uniform(2**2, 8**2, count))[:, None]
    )
    trial = bank.solve()[0]
    summary = []
    for e, n in shifts:
        rows = bank.solve((e, n))
        good = [z for z in rows if z["rank"] <= trial["rank"]]
        vals = [endpoint(bank, z) for z in good]
        summary.append(
            dict(
                east=e,
                north=n,
                n=len(rows),
                best=min([x["rank"] for x in rows], default=np.nan),
                competitive=len(good),
                same_bc=sum(z["ids"][1:] == trial["ids"][1:] for z in good),
                similar=sum(
                    abs(i - 164.4) < 2 and abs(e0 - 0.08) < 0.04 for i, e0 in vals
                ),
            )
        )
    return pd.DataFrame(summary)


def check():
    q = groups()
    b = Triangles(q)
    rows = b.solve()
    print("Acquisition after flux and stationary cuts", list(map(len, b.q)))
    print("Nominal", rows, "endpoint at 279.4 au", endpoint(b, rows[0]))
    print(
        "Widths 0.8, 1, 1.2, 1.5, 2 times original",
        [len(b.solve(width=w)) for w in [0.8, 1, 1.2, 1.5, 2]],
    )
    print("Reversed reflex", len(Triangles(q, -1).solve()))
    assert len(rows) == 1 and abs(rows[0]["rho"] - 44.725) < 0.001
    x = translations(b)
    print(
        "Translations with >=1, with equal/better rank, total",
        sum(x.n > 0),
        sum(x.best <= rows[0]["rank"]),
        len(x),
    )
    print(x[["competitive", "same_bc", "similar"]].sum())
    return x


if __name__ == "__main__":
    check()
