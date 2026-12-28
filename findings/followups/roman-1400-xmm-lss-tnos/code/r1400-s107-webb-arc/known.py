"""Numerically propagate nominal osculating MPC Distant.txt orbits for comparison.
The result is a broad veto. Catalogue covariances are not propagated.
"""

from pathlib import Path
from jplephem.spk import SPK
from datetime import datetime
from dynamics import *
import sys, hashlib

gm = mu


def norm(x):
    return np.linalg.norm(x, axis=-1)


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


def accel(x, p):
    a = 0.0
    for b, k in zip(p, gm):
        y = b - x
        a += y * (k / norm(y) ** 3)[:, None]
    return a


def old(d):
    x, v = start(d)
    rem = d.epoch.values.copy().astype(float)
    for sign in [1, -1]:
        t = (
            61200.0 - sign * np.arange(0, abs(min(rem) - 61200) + 32, 8.0)[::-1]
            if sign == 1
            else np.arange(61704.0, 61199.0, -8.0)
        )
        pos = np.stack(
            [
                eph[0, p].compute(t + 2400000.5).T / au
                for p in [10, 1, 2, 3, 4, 5, 6, 7, 8]
            ],
            axis=1,
        )
        for j in range(len(t) - 1):
            I = (rem - t[j + 1]) * sign < 0
            if not I.any():
                continue
            h = (t[j + 1] - rem[I])[:, None]
            r = x[I]
            u = v[I]
            a = accel(r, pos[j])
            b = accel(r + u * h / 2 + a * h * h / 8, (pos[j] + pos[j + 1]) * 0.5)
            c = accel(r + u * h + b * h * h / 2, pos[j + 1])
            x[I] = r + u * h + h * h * (a + 2 * b) / 6
            v[I] = u + h * (a + 4 * b + c) / 6
            rem[I] = t[j + 1]
    assert np.all(rem == 61200)
    return x, v


def read_catalog(path):
    print("MPC Distant file", hashlib.sha256(path.read_bytes()).hexdigest())
    records = []
    for l in path.open("rt", errors="ignore"):
        if not l.strip():
            continue
        M, w, O, i, e, n, a = map(float, l[26:103].split())
        k = l[20:25]
        epoch = (
            datetime((ord(k[0]) - 55) * 100 + int(k[1:3]), int(k[3], 36), int(k[4], 36))
            - datetime(1858, 11, 17)
        ).days
        assert 35000 < epoch < 61700 and 0 <= e < 1 and a > 0
        records.append(
            [
                l[:7].strip(),
                l[166:194].strip(),
                epoch,
                a,
                e,
                i,
                w,
                O,
                M,
                l[194:].strip(),
            ]
        )
    return pd.DataFrame(
        records, columns="packed name epoch a e inc w Om M last".split()
    )


def compare(path):
    cat = read_catalog(path)
    print(len(cat), "elliptical orbits")
    x0, v0 = start(cat)
    oldrow = cat.epoch.ne(61200)
    if oldrow.any():
        x0[oldrow], v0[oldrow] = old(cat[oldrow])
    d = make_obs()
    rows = []
    for direction in [-1, 1]:
        times = 61200.0 + np.arange(0, 256, 2) * direction
        x = x0.copy()
        v = v0.copy()
        planets = np.stack(
            [
                eph[0, p].compute(times + 2400000.5).T / au
                for p in [10, 1, 2, 3, 4, 5, 6, 7, 8]
            ],
            axis=1,
        )
        for j in range(0, len(times) - 2, 2):
            t = times[j]
            h = direction * 4.0
            a = accel(x, planets[j])
            for r in (
                d[(d.tdb - t) * direction >= 0]
                .loc[(d.tdb - t) * direction < 4.0]
                .itertuples(index=False)
            ):
                ob = np.array([r.ox, r.oy, r.oz])
                y = x - ob
                for _ in range(4):
                    dt = (r.tdb - t - norm(y) / 173.14463267)[:, None]
                    y = x - ob + v * dt + 0.5 * a * dt**2
                sep = norm(unit(y) - axes(r.ra, r.de)[0]) * sec
                nearest = np.argpartition(sep, 4)[:4]
                for k in nearest:
                    ra, de = ang(y[k])
                    rows.append(
                        dict(
                            group=r.group,
                            label=r.label,
                            source=r.source,
                            packed=cat.packed.iloc[k],
                            name=cat.name.iloc[k],
                            last=cat["last"].iloc[k],
                            sep_arcsec=sep[k],
                            model_ra=ra,
                            model_de=de,
                        )
                    )
            b = accel(x + v * h / 2 + a * h * h / 8, planets[j + 1])
            c = accel(x + v * h + b * h * h / 2, planets[j + 2])
            x = x + v * h + (a + 2 * b) * h * h / 6
            v = v + (a + 4 * b + c) * h / 6
    hits = pd.DataFrame(rows).sort_values("sep_arcsec").reset_index(drop=True)
    assert len(hits) == 4 * len(d)
    print(hits.groupby(["source", "name"]).sep_arcsec.min().round(2))
    hits.to_csv("neighbors.csv", index=False)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Supply the Distant.txt and de440s.bsp paths in that order.")
    eph = SPK.open(sys.argv[2])
    compare(Path(sys.argv[1]))
