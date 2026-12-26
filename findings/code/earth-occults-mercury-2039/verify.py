"""Independent solar-emission solver, Monte Carlo, and observer controls."""

from double import DATA, OUT, DAY, MAS, AU, C, JY, RS, PLANETS
from focus import astrom, M, E, L
from functools import lru_cache
from datetime import datetime
from jplephem.spk import SPK
from scipy.interpolate import CubicHermiteSpline
import numpy as np
import pandas as pd

# Reference epoch near the intersection, days from J2000. Search in seconds
# from this instant to avoid subtracting near-equal reception epochs.
REF = (datetime(2039, 11, 7) - datetime(2000, 1, 1, 12)).total_seconds()


def dot(a, b):
    return np.einsum("...k,...k->...", a, b)


def mag(a):
    return dot(a, a) ** 0.5


def scale(a, b):
    return a[..., None] * b


def state(df):
    """True position at REF and velocity, using astrometry at reception epoch."""
    alpha, delta = np.deg2rad(df[["ra", "dec"]].values.T)
    ca, sa = np.cos(alpha), np.sin(alpha)
    cd, sd = np.cos(delta), np.sin(delta)
    direct = np.column_stack([ca * cd, sa * cd, sd])
    e = np.column_stack([-sa, ca, sa * 0])
    n = np.column_stack([-ca * sd, -sa * sd, cd])
    d = AU / (MAS * df.parallax.values)
    vv = df.rv.values
    v = scale(vv, direct) + scale(
        (1 + vv / C) * d * MAS / JY,
        scale(df.pmra.values, e) + scale(df.pmdec.values, n),
    )
    tr = (df.ref_epoch.values - 2000) * JY
    return scale(d, direct) + scale((REF - tr) + d / C, v), v


@lru_cache(None)
def spline():
    # Half-hour knots, then full DE440s for validation at inter-knot epochs.
    t = np.arange(-DAY, 2 * DAY + 1, 1800.0)
    with SPK.open(str(DATA / "de440s.bsp")) as f:

        def p(i, j, u):
            b, w = f[i, j].compute_and_differentiate(2451545.0, (REF + u) / DAY)
            return np.stack([b.T, w.T / DAY])

        def source(b, u):
            if b == "Sun":
                return p(0, 10, u)
            i = PLANETS[b][0]
            return p(0, i // 100, u) + p(i // 100, i, u)

        s = {
            b: CubicHermiteSpline(t, *source(b, t), extrapolate=False)
            for b in ("Sun", M, E, L)
        }
        tt = t[:-1] + 900.0
        err = max(mag(s[b](tt) - source(b, tt)[0]).max() for b in s)
        print(f"Maximum half-knot error {err:.3g} km")
        assert err < 0.001
    return s


class Model:
    def __init__(self, df, dx=0, mode="normal"):
        self.r, self.v = state(df)
        self.r = self.r + dx
        self.n = len(df)
        self.mode = mode
        self.ephem = spline()

    def directions(self, t):
        # Solve |z + v*lag| = c*lag analytically. t is the solar emission
        # time in seconds relative to REF. Returns receive time and axis.
        s = self.ephem["Sun"](t)
        z = self.r + scale(t, self.v) - s
        a = C * C - dot(self.v, self.v)
        b = dot(self.v, z)
        lag = (b + np.sqrt(b * b + a * dot(z, z))) / a
        return (t + lag), scale(1 / (C * lag), z + scale(lag, self.v)), C * lag, s

    def body(self, epoch, body, t):
        receive, k, d, s = epoch
        tb = t
        # Emission time of silhouette from common reception with Sun.
        # Use difference of squares for the distance subtraction.
        for _ in range(1 if self.mode == "instant" else 4):
            p = self.ephem[body](tb) - s
            x = dot(p, k)
            dp = np.sqrt(d * d - 2 * d * x + dot(p, p))
            tb = t + (2 * d * x - dot(p, p)) / (C * (d + dp))
        # Sky tangent plane in km at Sun's distance, with sub-metre angular
        # approximation errors at 58 pc. Do not mix body-plane radii.
        return scale(d / dp, p - scale(x, k)), PLANETS[body][1] * (d / dp)

    def shape(self, t, b):
        t = np.broadcast_to(t, (self.n,))
        epoch = self.directions(t)
        if b == "mutual":
            p, r = self.body(epoch, E, t)
            q, s = self.body(epoch, M, t)
            return p - q, r + s
        p, r = self.body(epoch, b, t)
        return p, r + RS

    def contact(self, b, seed):
        t = np.full(self.n, float(seed))
        for _ in range(5):
            p, r = self.shape(t, b)
            dv = (self.shape(t + 1, b)[0] - self.shape(t - 1, b)[0]) / 2
            t = t - (mag(p) - r) * mag(p) / dot(p, dv)
        p, r = self.shape(t, b)
        assert np.max(np.abs(mag(p) - r)) < 0.001
        return self.directions(t)[0]

    def calculate(self):
        t = np.full(self.n, 32004.0)
        for _ in range(5):
            p, r = self.shape(t, "mutual")
            dv = (self.shape(t + 1, "mutual")[0] - self.shape(t - 1, "mutual")[0]) / 2
            t = t - dot(p, dv) / dot(dv, dv)
        p, r = self.shape(t, "mutual")
        gap = mag(p) - r
        if np.any(gap > 0):
            return pd.DataFrame(dict(gap_km=gap))
        # Conjunction margin is negative when disks overlap. Two distinct
        # T1/T4 roots correspond to the partial occultation geometry.
        t1 = self.contact("mutual", t[0] - 215)
        t4 = self.contact("mutual", t[0] + 215)
        a1 = self.contact(M, 6.71 * 3600)
        a4 = self.contact(M, 10.38 * 3600)
        b1 = self.contact(E, 3.75 * 3600)
        b4 = self.contact(E, 11.42 * 3600)
        c1 = self.contact(L, 0.15 * 3600)
        c4 = self.contact(L, 8.14 * 3600)
        lo = np.maximum.reduce([a1, b1, c1])
        hi = np.minimum.reduce([a4, b4, c4])
        # Include finite-distance ratios in the fraction of Mercury hidden.
        z = self.directions(t)
        pe, er = self.body(z, E, t)
        pm, mr = self.body(z, M, t)
        h = mag(p)
        x = (h * h + mr * mr - er * er) / (2 * h)
        assert np.all(np.abs(x) < mr)
        frac = (
            mr**2 * np.arccos(x / mr)
            + er**2 * np.arccos((h - x) / er)
            - h * np.sqrt(mr**2 - x * x)
        ) / (np.pi * mr**2)
        return pd.DataFrame(
            dict(
                gap_km=gap,
                overlap_min=(t4 - t1) / 60,
                triple_min=(hi - lo) / 60,
                frac_hidden=frac,
                both_min=(np.minimum(a4, b4) - np.maximum(a1, b1)) / 60,
                delay_min=(t1 - c4) / 60,
                solar_s=t,
                receiver_yr=2000 + (REF + z[0]) / JY,
            )
        )


def scatter(df, N):
    fields = ["ra", "dec", "parallax", "pmra", "pmdec"]
    s = df.iloc[0]
    corr = np.eye(5)
    for i, j in zip(*np.triu_indices(5, k=1)):
        corr[i, j] = corr[j, i] = s[fields[i] + "_" + fields[j] + "_corr"]
    sigma = np.array([s[k + "_error"] for k in fields])
    rng = np.random.default_rng(33727794)
    x = rng.multivariate_normal(np.zeros(5), np.outer(sigma, sigma) * corr, size=N)
    x[:, 0] /= 3600000 * np.cos(np.deg2rad(s.dec))
    x[:, 1] /= 3600000
    d = df.iloc[np.zeros(N, dtype=int)].reset_index(drop=True).copy()
    d[fields] = d[fields].values + x
    d["rv"] = rng.normal(0, 35, size=N)
    return d


def summary():
    df = astrom()
    central = Model(df).calculate()
    dr3 = Model(astrom("sample_compact.csv")).calculate()
    print("Nominal DR4 and DR3", pd.concat([central, dr3]).to_string(index=False))
    for sol, tag in [(central, "dr4"), (dr3, "dr3")]:
        focus = pd.read_csv(OUT / f"focus_{tag}.csv")
        overlap = focus[focus.pair == "Mercury-Earth"].set_index("event")
        t = (overlap.loc["T4", "seconds"] - overlap.loc["T1", "seconds"]) / 60
        print(
            "SPICE difference",
            tag,
            "km",
            sol.gap_km.iat[0] - overlap.loc["mid", "mutual_gap"],
            "seconds",
            60 * (sol.overlap_min.iat[0] - t),
        )
        assert abs(sol.gap_km.iat[0] - overlap.loc["mid", "mutual_gap"]) < 0.01
        assert abs(sol.overlap_min.iat[0] - t) < 0.001
    # ESA gaiadr4.gaia_source tentative_parallax_bias for 33727794061085696
    # is subtracted from the measured parallax in this additional test.
    corrected = df.copy()
    corrected["parallax"] = df.parallax - (-0.06426404055963401)
    print("Bias-corrected DR4", Model(corrected).calculate().to_string(index=False))
    # An artificially frozen sight line approximates ignoring both stellar
    # light paths; an instantaneous Solar System omits planet retardation.
    fixed = df.copy()
    fixed[["pmra", "pmdec", "rv"]] = 0.0
    print("Frozen catalogue position", Model(fixed).calculate().to_string(index=False))
    print(
        "Instant solar state",
        Model(df, mode="instant").calculate().to_string(index=False),
    )
    vr = np.arange(-1000, 1001, 50)
    rvdf = df.iloc[np.zeros(len(vr), dtype=int)].copy()
    rvdf["rv"] = vr
    vrout = Model(rvdf).calculate()
    vrout["rv"] = vr
    print("RV endpoints", vrout.iloc[[0, -1]].to_string(index=False))
    vrout.to_csv(OUT / "rv_test.csv", index=False, float_format="%.7f")
    dx = np.deg2rad(np.arange(360))
    a, d = np.deg2rad(df[["ra", "dec"]].values[0])
    east = np.array([-np.sin(a), np.cos(a), 0])
    north = np.array([-np.cos(a) * np.sin(d), -np.sin(a) * np.sin(d), np.cos(d)])
    star = df.iloc[np.zeros(len(dx), dtype=int)].copy()
    offs = Model(
        star, AU * (scale(np.sin(dx), east) + scale(np.cos(dx), north))
    ).calculate()
    print("Offsets at 1 AU", offs.gap_km.min(), offs.gap_km.max())
    res = Model(scatter(df, 10000)).calculate()
    table = res.describe(percentiles=[0.025, 0.16, 0.5, 0.84, 0.975]).T
    print(table.round(5).to_string())
    table.to_csv(OUT / "uncertainty.csv", float_format="%.8f")


if __name__ == "__main__":
    summary()
