"""Fit point sources to the integration pixels and sample the end-pair locus."""

import json
from functools import lru_cache
from pathlib import Path
import numpy as np, pandas as pd
from scipy.interpolate import PchipInterpolator, CubicSpline
from scipy.optimize import brentq, least_squares
from geometry import BASE, Arc, read

exposures = json.loads((BASE / "exposures.json").read_text())


@lru_cache(None)
def profile(band="F150W2", scale=1.0):
    # Circular approximation from STScI aperture correction, with an exponential
    # core in squared radius matching first available encircled energy and slope.
    d = pd.read_csv(BASE / "aperture.csv")
    u = d["radius"].astype(float) ** 2 * scale**2
    q = d["eefraction"].astype(float)
    c = PchipInterpolator(u, q, extrapolate=False)
    dd = c.derivative()
    w = (
        brentq(
            lambda z: z / np.expm1(z) - np.clip(dd(u[0]) * u[0] / q[0], 0.1, 0.98),
            1.0e-6,
            20.0,
        )
        / u[0]
    )
    a = q[0] * w / (1.0 - np.exp(-w * u[0]))
    x = np.arange(0, 580.0, 1.0 / 512.0)
    val = np.where(x < u[0], a * np.exp(-w * x), dd(np.maximum(x, u[0])))
    return CubicSpline(
        x, np.nan_to_num(np.maximum(val, 0.0) / np.pi), extrapolate=False
    )


def field(d, z, i):
    """Return calibrated, row-corrected estimates in nJy per pixel."""
    n = d["ints"][i]
    center = np.array(n["base"]) + np.array(n["ref"]) @ np.array(n["mat"])
    Y, X = np.mgrid[: d["ny"], : d["nx"]]
    r = np.hypot(X - center[0], Y - center[1])
    y = z["SCI"][i].astype(float)
    err = z["ERR"][i].astype(float)
    good = np.isfinite(y) & np.isfinite(err) & (err > 0) & (z["DQ"][i] == 0)
    h = np.where(good & (r > 10.0), y, np.nan)
    y -= np.nan_to_num(np.nanmedian(h, axis=1))[:, None]
    sky = good & (r > 9.0)
    sd = 1.4826 * np.nanmedian(abs(y[sky] - np.nanmedian(y[sky])))
    factor = d["PHOTMJSR"] * d["PIXAR_SR"] * 1.0e15
    keep = (
        (X >= 40) & (X <= 92) & (Y >= 12) & (Y <= 99) if d["visit"] == 1 else (r <= 9)
    )
    ok = keep & good
    return pd.DataFrame(
        dict(
            k=i,
            x=X[ok],
            y=Y[ok],
            flux=y[ok] * factor,
            error=np.maximum(0.78 * sd, err[ok]) * factor,
        )
    )


def extract(d, z):
    return pd.concat([field(d, z, i) for i in range(3)], ignore_index=True)


class Patch:
    def __init__(self, d, i, f):
        n = d["ints"][i]
        for k in ["ref", "vel", "base", "mat", "t", "mid"]:
            setattr(self, k, np.array(n[k]) if isinstance(n[k], list) else n[k])
        self.pos = np.array([d["ra"], d["de"]])
        self.tag = d["obs"]
        self.k = i
        self.visit = d["visit"]
        ng = d["NGROUPS"]
        ints = np.arange(1, ng, dtype=float)
        self.tau = (ints - ng / 2) * d["TGROUP"] / 3600.0
        self.weight = ints * (ng - ints)
        self.weight /= self.weight.sum()
        self.f = f[f.k == i][["x", "y", "flux", "error"]].to_numpy()
        self.center(self.ref, self.vel)

    def center(self, pos, vel, ap=6.0):
        self.zero = self.base + pos @ self.mat
        dist = np.hypot(self.f[:, 0] - self.zero[0], self.f[:, 1] - self.zero[1])
        a = self.f[dist <= ap]
        self.xy = a[:, :2]
        self.raw = a[:, 2]
        self.sd = a[:, 3]
        self.n = len(a)
        self.sky = (
            np.column_stack([np.ones(self.n), (self.xy - self.zero) / 6.0])
            / self.sd[:, None]
        )
        self.B = np.linalg.qr(self.sky)[0]
        self.Y = self.project(self.raw / self.sd)
        return self.calc(pos, vel)

    def project(self, x):
        return x - self.B @ (self.B.T @ x)

    def calc(self, pos, vel, scale=1.0):
        at = self.base + (pos + self.tau[:, None] * vel) @ self.mat
        r2 = np.sum((self.xy[:, None, :] - at) ** 2, axis=-1)
        ps = profile("F150W2", scale)(r2) @ self.weight
        return self.project(ps / self.sd)


def position(a, scale=1.0, constant=True):
    tv = np.array([p.t for p in a])
    t0 = tv.mean()
    tt = (tv - t0) * 24
    b0 = np.stack([p.ref for p in a])
    v0 = np.stack([p.vel for p in a])
    k = 0 if constant else 1

    def residual(z, output=False):
        psfs = [
            p.calc(b + z[:2] + z[2:] * t, v + z[2:], scale)
            for p, b, v, t in zip(a, b0, v0, tt)
        ]
        w = np.array([u @ u for u in psfs])
        info = np.array([u @ p.Y for u, p in zip(psfs, a)])
        amp = info.sum() / w.sum() if constant else info / np.maximum(1e-9, w)
        if output:
            return info, w, amp
        return np.concatenate(
            [p.Y - u * f for p, u, f in zip(a, psfs, np.broadcast_to(amp, w.shape))]
        )

    def j(z):
        s = np.array([0.00003] * 2 + [0.00025] * 2)
        return np.stack(
            [
                (residual(z + h) - residual(z - h)) / (2 * b)
                for h, b in zip(np.diag(s), s)
            ],
            1,
        )

    q = least_squares(
        residual,
        np.zeros(4),
        jac=j,
        bounds=([-0.022, -0.022, -0.18, -0.18], [0.022, 0.022, 0.18, 0.18]),
        xtol=1e-9,
        ftol=1e-10,
    )
    var = np.linalg.inv(q.jac.T @ q.jac)
    info, w, amp = residual(q.x, True)
    d0 = a[0].pos
    cen = d0 + (b0.mean(0) + q.x[:2]) * [
        1.0 / np.cos(np.deg2rad(d0[1])) / 3600,
        1.0 / 3600,
    ]
    v = v0.mean(0) + q.x[2:]
    rec = dict(
        visit=a[0].visit,
        tdb=t0,
        ra=cen[0],
        de=cen[1],
        ve=v[0],
        vn=v[1],
        se=np.sqrt(var[0, 0]),
        sn=np.sqrt(var[1, 1]),
        sve=np.sqrt(var[2, 2]),
        svn=np.sqrt(var[3, 3]),
        amplitude=info.sum() / w.sum(),
        error=1.0 / np.sqrt(w.sum()),
        S=info.sum() / np.sqrt(w.sum()),
        chi=q.fun @ q.fun,
        n=len(q.fun),
        dx=q.x[0],
        dy=q.x[1],
    )
    return rec, var, info, w


def patches():
    out = []
    for i, d in enumerate(exposures.values()):
        f = pd.read_csv(BASE / f"pixels{i}.csv")
        out.extend(Patch(d, j, f) for j in range(3))
    return out


def fit(a):
    rows = []
    cov = []
    for i in range(3):
        v = [p for p in a if p.visit == i]
        row, var, info, w = position(v)
        d = info.reshape(2, 3).sum(1) / np.sqrt(w.reshape(2, 3).sum(1))
        row.update(dither1=d[0], dither2=d[1])
        rows.append(row)
        cov.append(var)
    return pd.DataFrame(rows), np.stack(cov)


def locus(v, patch):
    """A,C fixed. B excluded from each pair solve, not from selection."""
    a = Arc(v)
    p = [q for q in patch if q.visit == 1]
    sub = Arc(pd.DataFrame([dict(tdb=q.t, ra=q.pos[0], de=q.pos[1]) for q in p]))
    out = []
    # 125 inverse distance samples at the published range plus a finer
    # sampling of the vicinity of the three-position estimate for plotting.
    radii = np.r_[
        1 / np.linspace(1 / 40, 1 / 54.7, 60, endpoint=False),
        45.0174,
        1 / np.linspace(1 / 54.7, 1 / 279.4, 125),
    ]
    for R in np.sort(radii):
        row, b = a.pair(R)
        offset, vel = sub.predict(b, R)
        sums = []
        for q, o, w in zip(p, offset, vel):
            template = q.center(o, w)
            sums.append([template @ q.Y, template @ template, q.n])
        x = np.array(sums)
        f, w, n = x.sum(0)
        s = [x[k : k + 3, 0].sum() / np.sqrt(x[k : k + 3, 1].sum()) for k in (0, 3)]
        out.append(
            dict(
                R=R,
                dr=row["dr"],
                east=row["east"],
                north=row["north"],
                snr=f / np.sqrt(w),
                dither1=s[0],
                dither2=s[1],
                flux=f / w,
                error=1 / np.sqrt(w),
                pixels=int(n),
            )
        )
    return pd.DataFrame(out)


def check():
    a = patches()
    v, cov = fit(a)
    print("Fits to six integrations per visit")
    print(
        v["visit tdb ra de ve vn S dither1 dither2".split()]
        .round(6)
        .to_string(index=False)
    )
    from intervals import VAR

    assert np.allclose(v[["ra", "de"]], read()[["ra", "de"]], rtol=0.0, atol=1e-8)
    assert np.allclose(cov, VAR, atol=3e-6)
    x = locus(v, a)
    print(x[np.isclose(x.R, 45.0174)].round(4).to_string(index=False))
    print(
        "Best S/N in published interval",
        x[x.R > 54.699].nlargest(1, "snr").round(4).to_string(index=False),
    )
    return x


if __name__ == "__main__":
    check()
