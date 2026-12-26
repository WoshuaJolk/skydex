"""Direct search for simultaneous solar transits using moving stellar directions."""

from pathlib import Path
from itertools import combinations
from functools import lru_cache
from datetime import datetime, timedelta
import spiceypy as sp
import pandas as pd
import numpy as np
from jplephem.spk import SPK
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = ROOT / "results"
C = sp.clight()
JY = sp.jyear()
DAY = 86400.0
AU = 149597870.700
MAS = np.pi / 648000000.0
EPOCH = datetime(2000, 1, 1, 12)
RS = 695700.0
# Centre ID, geometric radius in km, bound on heliocentric speed km/s
PLANETS = {
    "Mercury": (199, 2439.4, 61.0),
    "Venus": (299, 6051.8, 37.0),
    "Earth": (399, 6378.1, 32.0),
    "Moon": (301, 1737.4, 33.0),
}


def date(t):
    return (EPOCH + timedelta(seconds=float(t))).isoformat(timespec="seconds")


def year(y):
    return (datetime(y, 1, 1) - EPOCH).total_seconds()


def dot(a, b):
    return np.sum(a * b, axis=-1)


def norm(a):
    return np.sqrt(dot(a, a))


def unit(a):
    return a / norm(a)[..., None]


def stars(df):
    a, d = np.deg2rad(df.ra.to_numpy()), np.deg2rad(df.dec.to_numpy())
    u = np.stack([np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)], axis=1)
    east = np.stack([-np.sin(a), np.cos(a), np.zeros_like(a)], axis=1)
    north = np.cross(u, east)
    D = AU / (df.parallax.to_numpy() * MAS)
    vr = df.rv.to_numpy()
    pm = df.pmra.to_numpy()[:, None] * east + df.pmdec.to_numpy()[:, None] * north
    v = vr[:, None] * u + pm * ((1 + vr / C) * D * MAS / JY)[:, None]
    r = D[:, None] * u - v * ((df.ref_epoch.to_numpy() - 2000) * JY - D / C)[:, None]
    return r, v


def unit_rays(t, r, v):
    recv = t + norm(r) / C
    for _ in range(6):
        recv = t + norm(r + recv[:, None] * v) / C
    return unit(r + recv[:, None] * v)


def directions(kernel, t, step, names):
    # Each grid epoch is a solar emission time, with outward planet states.
    def coord(i, j, t0):
        return kernel[i, j].compute(2451545.0, t0 / DAY).T

    sun = coord(0, 10, t)
    cones = {}
    for name in names:
        j, radius, speed = PLANETS[name]
        k = j // 100 if j > 100 else j
        at = t
        for _ in range(3):
            d = coord(0, k, at) - sun
            if j != k:
                d += coord(k, j, at)
            at = t + norm(d) / C
        # Candidate search only. Add displacement from half grid step, then
        # extra clearance for using block-centre direction, finite distance,
        # time propagation, radial vs ray delay. Check exact geometry later.
        width = (RS + radius + 0.51 * step * speed + 350000) / norm(d)
        cones[name] = unit(d), width
    return cones


def coarse(r, v, names, begin, end, step=21600.0):
    candidate = {}
    with SPK.open(str(DATA / "de440s.bsp")) as kernel:
        for y in range(begin, end, 5):
            t = np.arange(year(y) - step, year(min(y + 5, end)) + 1.1 * step, step)
            dirs = directions(kernel, t, step, names)
            st = unit_rays(0.5 * (t[0] + t[-1]), r, v)
            for a, b in combinations(names, 2):
                da, wa = dirs[a]
                db, wb = dirs[b]
                ix = np.flatnonzero(dot(da, db) > np.cos(wa + wb))
                for i in ix:
                    ids = np.flatnonzero(
                        ((st @ da[i]) > np.cos(wa[i])) & ((st @ db[i]) > np.cos(wb[i]))
                    )
                    for j in ids:
                        candidate.setdefault((j, a, b), []).append(t[i])
    for (j, a, b), ts in candidate.items():
        ts = np.unique(ts)
        for cluster in np.split(ts, 1 + np.flatnonzero(np.diff(ts) > 2 * DAY)):
            yield int(j), a, b, float(np.median(cluster))


def tr0(t, r, v):
    recv = t + norm(r) / C
    for _ in range(8):
        recv = t + norm(r + v * recv) / C
    return recv


class Receiver:
    def __init__(self, t, r, v):
        self.zero = tr0(t, r, v)
        self.state = np.r_[r, v]
        self.pos = {}

    @lru_cache(maxsize=500)
    def ray(self, body, dt):
        targ, rad = (10, RS) if body == "Sun" else PLANETS[body][:2]
        # Common receiver time can exceed DE440s coverage. Start iteration
        # at SSB retarded epoch and avoid evaluating at the reception epoch.
        tr = self.zero + dt
        obs = self.state[:3] + tr * self.state[3:]
        tb = tr - sp.vnorm(obs) / C
        for _ in range(7):
            s, _ = sp.spkgeo(targ, tb, "J2000", 0)
            x = s[:3] - obs
            lt = sp.vnorm(x) / C
            if abs(tr - lt - tb) < 1e-5:
                break
            tb = tr - lt
        else:
            raise ArithmeticError("Light-time solver did not converge")
        n = x / sp.vnorm(x)
        v = s[3:] * (C + n @ self.state[3:]) / (C + n @ s[3:]) - self.state[3:]
        d = sp.vnorm(x)
        n = x / d
        dn = (v - n * (v @ n)) / d
        self.pos[body, dt] = s[:3]
        return n, dn, d, np.arcsin(rad / d), self.zero + dt - lt

    def sep(self, a, b, dt):
        # Use the difference of the *barycentric* positions before projecting.
        # Subtraction of stellar-distance vectors loses sub-km precision.
        na = self.ray(a, dt)[0]
        db = self.ray(b, dt)[2]
        z = self.pos[b, dt] - self.pos[a, dt]
        return np.arcsin(sp.vnorm(sp.vcrss(na, z)) / db)

    def gap(self, a, b, dt, inside=False):
        na, _, da, ra, _ = self.ray(a, dt)
        nb, _, db, rb, _ = self.ray(b, dt)
        return (self.sep(a, b, dt) - (abs(ra - rb) if inside else ra + rb)) * min(
            da, db
        )

    def closest(self, a, b, lo, hi):
        def deriv(dt):
            na, va, *_ = self.ray(a, dt)
            nb, vb, *_ = self.ray(b, dt)
            delta = self.pos[a, dt] - self.pos[b, dt]
            return (delta - na * (delta @ na)) @ (va - vb)

        if deriv(lo) >= 0:
            return lo
        if deriv(hi) <= 0:
            return hi
        return brentq(deriv, lo, hi, xtol=0.0002)

    def windows(self, a):
        tm = self.closest("Sun", a, -5 * DAY, 5 * DAY)
        if self.gap("Sun", a, tm) > 0:
            return None

        def g(dt):
            return self.gap("Sun", a, dt)

        return [
            brentq(g, tm - 6 * DAY, tm, xtol=0.0002),
            brentq(g, tm, tm + 6 * DAY, xtol=0.0002),
            tm,
        ]

    def evaluate(self, a, b):
        w1 = self.windows(a)
        if w1 is None:
            return
        w2 = self.windows(b)
        if w2 is None:
            return
        start = max(w1[0], w2[0])
        stop = min(w1[1], w2[1])
        if start >= stop:
            return
        t = self.closest(a, b, start, stop)

        def when(dt):
            return self.ray("Sun", dt)[4]

        s = when(t)
        if min(self.ray(k, t)[4] - s for k in [a, b]) < 0:
            return
        w3 = self.windows("Moon") if b == "Earth" else None
        triple = (
            0.0 if w3 is None else max(0.0, min(stop, w3[1]) - max(start, w3[0])) / 60
        )
        result = dict(
            a=a,
            b=b,
            sun_tdb=date(s),
            recv_tdb=date(self.zero + t),
            moon_overlap_min=triple,
            solar_s=s,
            overlap_min=(stop - start) / 60,
            closest_gap_km=self.gap(a, b, t),
            a_inside_km=-self.gap("Sun", a, t, True),
            b_inside_km=-self.gap("Sun", b, t, True),
            a_miss_km=self.gap("Sun", a, w1[2]),
            b_miss_km=self.gap("Sun", b, w2[2]),
            a_mid_s=w1[2] - t,
            b_mid_s=w2[2] - t,
            start_s=start - t,
            stop_s=stop - t,
        )
        self.ray.cache_clear()
        return result


def survey(begin, end, names, step=21600):
    d = pd.read_csv(DATA / "sample.csv", dtype={"source_id": str})
    assert d.source_id.is_unique and len(d) == 6760
    r, v = stars(d)
    start = year(begin)
    finish = year(end)
    candidates = list(coarse(r, v, names, begin, end, step))
    print("candidates", len(candidates), flush=True)
    sp.furnsh(str(DATA / "de440s.bsp"))
    results = []
    for i, (j, a, b, t) in enumerate(candidates):
        o = Receiver(t, r[j], v[j])
        row = o.evaluate(a, b)
        if row and start <= row["solar_s"] < finish:
            results.append(
                {
                    "source_id": d.source_id[j],
                    "pc": 1000 / d.parallax[j],
                    "ruwe": d.ruwe[j],
                    "rv_src": d.rv_src[j],
                    "astro_src": d.astro_src[j],
                    **row,
                }
            )
    out = pd.DataFrame(results).sort_values("solar_s").reset_index(drop=True)
    OUT.mkdir(exist_ok=True)
    out.to_csv(OUT / f"pairs_{int(step)}.csv", index=False, float_format="%.7f")
    print("Nominal pair events", len(out), "sight lines", out.source_id.nunique())
    print(out.groupby(["a", "b"]).closest_gap_km.agg(["size", "min"]))
    print("Also Moon", sum(out.moon_overlap_min > 0))
    sp.kclear()
    return out


if __name__ == "__main__":
    names = ["Mercury", "Venus", "Earth"]
    a = survey(2000, 2050, names)
    b = survey(2000, 2050, names, 3600)
    assert a[["source_id", "a", "b"]].equals(b[["source_id", "a", "b"]])
    assert np.max(abs(a.closest_gap_km.to_numpy() - b.closest_gap_km.to_numpy())) < 0.01
    print("Both grids agree")
