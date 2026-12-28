"""Veto nominal coincidences among all readable MPCORB.DAT.gz elliptic entries,
including those outside the distant list. This compares positions at two
published times. Covariances and unreported observations are not included.
Requires an input containing tdb, ra, de, ox, oy, oz at two times and the DE440s
kernel. See README for commands, download dates and original hashes.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import sys, ctypes, time, hashlib
from jplephem.spk import SPK

base = Path(__file__).resolve().parent
au, sec = 149597870.7, 206264.806247
gm = pd.read_csv(base / "gm.csv").GM.to_numpy().copy()


def norm(x):
    return np.linalg.norm(x, axis=-1)


def ang(v):
    u = v / norm(v)[..., None]
    return np.rad2deg(np.arctan2(u[..., 1], u[..., 0])) % 360, np.rad2deg(
        np.arcsin(u[..., 2])
    )


def axes(ra, de):
    a, d = np.deg2rad([ra, de])
    return np.stack([np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)], axis=-1)


import gzip
from datetime import datetime
from functools import lru_cache
from collections import Counter


@lru_cache(None)
def epoch(s):
    return (
        datetime((ord(s[0]) - 55) * 100 + int(s[1:3]), int(s[3], 36), int(s[4], 36))
        - datetime(1858, 11, 17)
    ).days


def stream(file):
    start = False
    rows = []
    skipped = 0
    with gzip.open(file, "rt", errors="replace") as f:
        for line in f:
            if line.startswith("-------"):
                start = True
                continue
            if not start or not line.strip():
                continue
            try:
                M, w, O, i, e, n, a = map(float, line[26:103].split())
                t = epoch(line[20:25])
                if not (0 <= e < 1 and 0 < a and 26000 < t < 65500):
                    raise ValueError("unreadable")
            except Exception:
                skipped += 1
                if skipped <= 4:
                    print("exclude", line[:128], flush=True)
                continue
            rows.append(
                [
                    line[:7].strip(),
                    line[166:194].strip(),
                    t,
                    a,
                    e,
                    i,
                    w,
                    O,
                    M,
                    line[194:].strip(),
                    line[105:106],
                    line[117:126].strip(),
                    line[127:136].strip(),
                ]
            )
            if len(rows) >= 26000:
                yield rows
                rows = []
    if rows:
        yield rows
    print("excluded", skipped, flush=True)


lib = ctypes.CDLL(str(Path(sys.argv[4]).resolve()))
double = np.ctypeslib.ndpointer(dtype="float64", flags="C_CONTIGUOUS")
go = lib.integrate
go.argtypes = [
    double,
    ctypes.c_double,
    ctypes.c_int,
    ctypes.c_int,
    double,
    double,
    ctypes.c_int,
    double,
    double,
    double,
]
go.restype = None


class Motion:
    def __init__(self, T, t, obs, step=8):
        self.T = T
        self.step = step
        self.t = np.ascontiguousarray(np.array(t) - T, dtype="f8")
        self.obs = np.ascontiguousarray(obs, dtype="f8")
        self.lo = int(np.floor(min(self.t.min() - 6, 0.0) / self.step))
        self.hi = int(np.ceil(max(self.t.max() + 5, 0.0) / self.step))
        jt = T + 2400000.5 + np.arange(2 * self.lo, 2 * self.hi + 1) * self.step / 2
        self.planets = (
            np.stack(
                [eph[0, p].compute(jt).T / au for p in [10, 1, 2, 3, 4, 5, 6, 7, 8]],
                axis=1,
            )
            .reshape((len(jt), 27))
            .copy()
        )

    def path(self, z):
        dest = np.empty_like(self.obs)
        go(
            np.ascontiguousarray(z, dtype="f8"),
            self.step,
            self.lo,
            self.hi,
            self.planets,
            gm,
            len(self.t),
            self.t,
            self.obs,
            dest,
        )
        return dest


def start(d):
    t = d.epoch.values
    M, w, O, i = np.deg2rad(d[["M", "w", "Om", "inc"]].to_numpy().T)
    a, e = d.a.values, d.e.values
    M = (M + np.pi) % (2 * np.pi) - np.pi
    E = np.where(M > 0, np.pi, -np.pi)
    for _ in range(24):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    c, s = np.cos, np.sin
    ob = np.deg2rad(84381.448 / 3600)
    rot = np.array([[1, 0, 0], [0, c(ob), s(ob)], [0, -s(ob), c(ob)]])
    P = (
        np.column_stack(
            [
                c(w) * c(O) - s(w) * s(O) * c(i),
                c(w) * s(O) + s(w) * c(O) * c(i),
                s(w) * s(i),
            ]
        )
        @ rot
    )
    Q = (
        np.column_stack(
            [
                -s(w) * c(O) - c(w) * s(O) * c(i),
                -s(w) * s(O) + c(w) * c(O) * c(i),
                c(w) * s(i),
            ]
        )
        @ rot
    )
    x0, v0 = eph[0, 10].compute_and_differentiate(t + 2400000.5)
    x = (
        (a * (c(E) - e))[:, None] * P
        + (a * np.sqrt(1 - e * e) * s(E))[:, None] * Q
        + x0.T / au
    )
    v = (
        np.sqrt(gm[0] / a)[:, None]
        * (-s(E)[:, None] * P + (np.sqrt(1 - e * e) * c(E))[:, None] * Q)
        / (1 - e * c(E))[:, None]
        + v0.T / au
    )
    return x, v


def scan():
    global eph
    file = Path(sys.argv[1])
    eph = SPK.open(sys.argv[2])
    with open(file, "rb") as f:
        print("sha", hashlib.file_digest(f, "sha256").hexdigest())
    d = pd.read_csv(sys.argv[3])
    assert len(d) == 2
    t = d.tdb.to_numpy()
    obs = d[["ox", "oy", "oz"]].to_numpy()
    ref = axes(d.ra, d.de)

    @lru_cache(128)
    def path(ep):
        return Motion(ep, t, obs, step=4.0)

    n = 0
    stat = []
    ticks = time.monotonic()
    ivec = Counter()
    for k, rows in enumerate(stream(file)):
        df = pd.DataFrame(
            rows, columns="packed name epoch a e inc w Om M last qual nobs arc".split()
        )
        x, v = start(df)
        z = np.column_stack([x, v])
        pred = np.zeros((len(df), 2, 3))
        # Unique 4-day paths shared by all objects at each osculating epoch.
        for epoch, ix in df.groupby("epoch").groups.items():
            q = path(float(epoch))
            ivec[epoch] += len(ix)
            pred[ix] = np.array([q.path(b) for b in z[ix]])
        a, b = ang(pred[:, 0])
        sep = norm(pred - ref[None, :, :]) * sec
        assert np.isfinite(sep).all()
        df["first"], df["second"] = sep.T
        df["ra1"] = a
        df["de1"] = b
        df["combined"] = np.sqrt(np.mean(sep**2, axis=1))
        stat.append(
            pd.concat(
                [
                    df.nsmallest(12, "combined"),
                    df.nsmallest(6, "first"),
                    df.nsmallest(6, "second"),
                    df[df["first"] < 900],
                ]
            ).drop_duplicates("packed")
        )
        n += len(df)
        if k % 5 == 0:
            print(
                n,
                "min sep",
                round(df["first"].min(), 2),
                len(ivec),
                round(time.monotonic() - ticks),
                flush=True,
            )
    f = pd.concat(stat).drop_duplicates("packed").sort_values("combined")
    f.to_csv(sys.argv[5], index=False)
    print("checked", n, ivec.most_common(3), flush=True)
    print(
        f["name epoch a e ra1 de1 first second combined".split()]
        .head(9)
        .round(4)
        .to_string(index=False)
    )
    print(
        "nearest second",
        f.nsmallest(4, "second")[["name", "first", "second"]]
        .round(2)
        .to_string(index=False),
    )
    print(
        "nearest first",
        f.nsmallest(4, "first")[["name", "first", "second"]]
        .round(2)
        .to_string(index=False),
    )


if __name__ == "__main__":
    scan()
