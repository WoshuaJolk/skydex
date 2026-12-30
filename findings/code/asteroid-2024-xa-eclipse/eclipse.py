"""Retarded straight rays in ICRF, with constant Earth and Sun velocities over a light travel time."""

from refine import *
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import minimize_scalar, brentq
from astropy.time import Time
from astropy.coordinates import get_body_barycentric_posvel
from astropy.utils import iers
import re, warnings

iers.conf.auto_download = False
AU = 149597870.7
c = 299792.458


def norm(x):
    return np.linalg.norm(x, axis=-1)


def geom(path):
    s = json.load(open(path))["result"]
    q = np.array(
        [
            [float(a[i]) for i in [0, 2, 3, 4, 5, 6, 7]]
            for a in (
                l.split(",")
                for l in s.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()
            )
        ]
    )
    j = q[len(q) // 2, 0]
    tt = Time(q[:, 0], format="jd", scale="tdb")
    e, v = get_body_barycentric_posvel("earth", tt)
    sun, sv = get_body_barycentric_posvel("sun", tt)
    u = (q[:, 0] - j) * 86400
    ve = v.xyz.to_value("km/s").T
    svel = sv.xyz.to_value("km/s").T
    v0 = CubicHermiteSpline(u, q[:, 1:4], q[:, 4:7])
    es = CubicHermiteSpline(u, (sun.xyz - e.xyz).to_value("km").T, svel - ve)
    ev = CubicHermiteSpline(u, ve, np.gradient(ve, u, axis=0))
    ss = CubicHermiteSpline(u, svel, np.gradient(svel, u, axis=0))

    def fn(t):
        x = v0(t)
        r = -x - ev(t) * np.expand_dims(norm(x) / c, -1)
        z = es(t) - x
        z = z - ss(t) * np.expand_dims(norm(z) / c, -1)
        re = norm(r)
        rs = norm(z)
        phi = np.arctan2(norm(np.cross(r, z)), (r * z).sum(axis=-1))
        return re, rs, phi

    return fn, j, u, s.split("Target body name:")[1].splitlines()[0].strip()


def compute(path):
    fn, j, u, name = geom(path)

    def loss(t, rsign=1, R=6371):
        a, b, phi = fn(t)
        return a * (phi + rsign * np.arcsin(695700 / b) - np.arcsin(R / a))

    m = loss(u)
    i = int(np.nanargmin(m))
    l = u[max(i - 2, 0)]
    h = u[min(i + 2, len(u) - 1)]
    best = minimize_scalar(loss, bounds=(l, h), method="bounded")
    t = best.x

    def bounds(sign=1, R=6371):
        f = lambda x: loss(x, sign, R)
        if f(t) >= 0 or f(u[0]) <= 0 or f(u[-1]) <= 0:
            return [np.nan, np.nan]
        return [brentq(f, u[0], t), brentq(f, t, u[-1])]

    a, b = bounds()
    s, e = bounds(-1)
    a2, b2 = bounds(1, 6356.75)
    a3, b3 = bounds(1, 6421)
    utc = Time(
        j
        + np.array([t, a if np.isfinite(a) else t, b if np.isfinite(b) else t]) / 86400,
        format="jd",
        scale="tdb",
    ).utc
    return dict(
        target=name,
        jd_tdb=j + t / 86400,
        time=utc.isot[0],
        start=utc.isot[1] if np.isfinite(a) else "",
        stop=utc.isot[2] if np.isfinite(a) else "",
        dist=fn(t)[0],
        margin=-best.fun,
        total_s=b - a,
        ingress_s=a - s,
        egress_s=e - b,
        polar_s=b2 - a2,
        plus50_s=b3 - a3,
        penumbra_s=e - s,
    )


def main():
    out = []
    for q in load().itertuples():
        p = Path("raw") / str(int(q.idx))
        if p.exists():
            try:
                out.append(dict(idx=int(q.idx), des=q.des, **compute(p)))
            except Exception as e:
                print(q.des, e, flush=True)
    x = pd.DataFrame(out).sort_values("time")
    x.to_csv("eclipses.csv", index=False, float_format="%.9f")
    print(len(x), x.total_s.count())
    print(
        x.dropna(subset=["total_s"])
        .nsmallest(10, "ingress_s")[
            ["des", "time", "dist", "margin", "total_s", "ingress_s", "egress_s"]
        ]
        .round(2)
        .to_string(index=False)
    )


if __name__ == "__main__":
    main()
