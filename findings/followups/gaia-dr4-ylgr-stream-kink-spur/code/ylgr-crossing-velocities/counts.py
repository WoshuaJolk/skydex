"""Exploratory central proper-motion aperture. Evaluate fixed counts and flexible foregrounds."""

import argparse
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import softmax, gammainc, gammaln
from geometry import PAR, fy, pmrot, read
from motion import Field, tnorm


def local_sample():
    u = read("aperture")
    u["cw"] = u.c - 0.68 - 0.12 * np.maximum(u.g - 19, 0)
    a = PAR["axes"]
    from geometry import fvel

    au, av = fvel(a[0], u.x, u.y)
    cu, cv = fvel(a[2], u.x, u.y)
    u["ax"] = (cu - au) / u.sep_mu
    u["ay"] = (cv - av) / u.sep_mu
    return u


def allowed(u, ub=1.5, vb=1.0):
    return (
        u[(abs(u.wpar - 0.5) < ub) & (abs(u.wperp) < vb)].copy().reset_index(drop=True)
    )


def slices(a):
    def count(x):
        return int(np.sum(abs(a.wpar.to_numpy() - x) < 0.20))

    return [count(x) for x in [-0.5, 0.0, 0.5, 1.0, 1.5]]


def field_base(d, R=1.0, L=0.65):
    t = d.copy()
    t["dx"] = (d.wpar - 0.5) / 1.5
    t["dy"] = d.wperp
    return Field(t, R=R, L=L)


def field_mass(f, p, center=0.5, width=0.2, half=0.22, vcenter=0.0):
    g, w = np.polynomial.legendre.leggauss(9)

    def val(a, b, c, d):
        x, y = np.meshgrid(c + a * g, d + b * g)
        xy = np.stack([x, y, x * x, x * y, y * y]).reshape(5, -1)
        wt = np.outer(w, w).ravel() * a * b
        return np.exp(f.theta(p, slice(None)) @ xy) @ wt

    return val(width / 1.5, half, (center - 0.5) / 1.5, vcenter) / val(
        1.0, 1.0, 0.0, 0.0
    )


class Kinematic:
    def __init__(self, d, p, k=1, model="tilted", syst=0.0, bscale=1.0):
        self.d = d
        self.u = (d.wpar.to_numpy() - 0.5) / 1.5
        self.v = d.wperp.to_numpy()
        self.N = len(d)
        self.k = k
        self.syst = syst
        x = (d.x.to_numpy() + 7.58) / 1.3
        y = (d.y.to_numpy() + 1.49) / 1.3
        c = d.cw.to_numpy() / 0.18
        g = (d.g.to_numpy() - 19.45) / 1.0
        self.H = np.stack(
            [np.ones(self.N), x, y, c, g, x * x, y * y, c * c, g * g], axis=1
        )
        self.a = self.H.shape[1]
        self.X = self.H[
            :,
            : {"flat": 1, "tilted": 3, "color": 5, "quadratic": 9, "anchored": 1}[
                model
            ],
        ]
        self.model = model
        self.b = self.X.shape[1]
        self.npar = self.a + self.b * 2 + 3
        self.bg = field_base(d)
        self.lp = self.bg.evaluate(p)
        self.bgpar = p
        self.cov = np.c_[
            (d.c0 + syst**2 / d.sep_mu**2) / 2.25, d.c1 + syst**2, d.c2 / 1.5
        ]
        self.R = (
            np.array(
                [
                    1 / 2.5,
                    1 / 1.2,
                    1 / 1.2,
                    1 / 1.2,
                    1 / 1.2,
                    1 / 1.0,
                    1 / 1.0,
                    1 / 1.5,
                    1 / 1.0,
                ]
            )
            ** 2
        )
        wm = (
            np.array([0.5, 0.25, 0.25, 0.18, 0.18, 0.12, 0.12, 0.12, 0.12])[: self.b]
            * bscale
        )
        self.R = np.r_[self.R, wm**-2, wm**-2, 0.6, 0.6, 0.6]
        self.anchor = model == "anchored"
        if self.anchor:
            self.R[self.a : self.a + 2] = 1 / 0.035**2
        self.center = np.zeros((k, self.npar))
        self.center[:, 0] = -0.4
        self.center[:, self.a] = np.linspace(-1 / 3, 1 / 3, k) if k > 1 else 0.0
        self.center[:, -3:-1] = np.log([0.090, 0.100])
        self.bounds = (
            [(-8, 8)] * self.a
            + [(-0.65, 0.65)] * (2 * self.b)
            + [(-4.6, -0.32), (-4.6, -0.32), (-2.1, 2.1)]
        )
        self.bounds = self.bounds * k
        self.fac = np.tile(
            np.r_[
                np.ones(self.a) * 0.8, np.ones(2 * self.b) * 0.08, [0.75, 0.75, 0.75]
            ],
            k,
        )
        self.zero = np.zeros(self.N * k)

    def split(self, p):
        P = p.reshape(self.k, self.npar)
        pri = self.H @ P[:, : self.a].T
        mu = self.X @ P[:, self.a : self.a + self.b].T
        mv = self.X @ P[:, self.a + self.b : -3].T
        su, sv = np.exp(P[:, -3:-1]).T
        r = np.tanh(P[:, -1])
        v0 = self.cov[:, 0, None] + su * su
        v1 = self.cov[:, 1, None] + sv * sv
        v2 = self.cov[:, 2, None] + r * su * sv
        return pri, mu, mv, v0, v1, v2, su, sv, r

    def mass(self, p, center=0.5, width=0.2, half=0.22, vcenter=0.0):
        _, mu, mv, v0, v1, v2, _, _, _ = self.split(p)
        sx = 1.5 / width
        sy = 1.0 / half
        mass = tnorm(
            ((mu - (center - 0.5) / 1.5) * sx).ravel(),
            ((mv - vcenter) * sy).ravel(),
            (v0 * sx**2).ravel(),
            (v1 * sy**2).ravel(),
            (v2 * sx * sy).ravel(),
            self.zero,
            self.zero,
            1.0,
        )[0]
        full = tnorm(
            mu.ravel(),
            mv.ravel(),
            v0.ravel(),
            v1.ravel(),
            v2.ravel(),
            self.zero,
            self.zero,
            1.0,
        )[0]
        bg = field_mass(self.bg, self.bgpar, center, width, half, vcenter)
        return np.c_[bg, np.exp(mass - full).reshape(mu.shape)]

    def calc(self, p, ret=None):
        pri, mu, mv, v0, v1, v2, su, sv, r = self.split(p)
        det = v0 * v1 - v2 * v2
        du = self.u[:, None] - mu
        dv = self.v[:, None] - mv
        q0 = (du * v1 - dv * v2) / det
        q1 = (dv * v0 - du * v2) / det
        lz, dmu, dmv, d0, d1, d2 = [
            a.reshape(mu.shape)
            for a in tnorm(
                mu.ravel(),
                mv.ravel(),
                v0.ravel(),
                v1.ravel(),
                v2.ravel(),
                self.zero,
                self.zero,
                1.0,
            )
        ]
        lstr = -np.log(2 * np.pi) - 0.5 * (np.log(det) + du * q0 + dv * q1) - lz
        lp = np.c_[self.lp, lstr + pri]
        lm = np.c_[np.zeros(self.N), pri]
        sig = softmax(lp, axis=1)
        pre = softmax(lm, axis=1)
        if ret == "prior":
            return pre
        if ret == "weights":
            return sig
        mx = lp.max(axis=1)
        mn = lm.max(axis=1)
        ll = (
            mx
            + np.log(np.exp(lp - mx[:, None]).sum(axis=1))
            - mn
            - np.log(np.exp(lm - mn[:, None]).sum(axis=1))
        )
        if ret == "ll":
            return ll
        wt = sig[:, 1:]
        pi = pre[:, 1:]
        w = wt - pi
        wu = wt * (q0 - dmu)
        wv = wt * (q1 - dmv)
        t0 = wt * (q0 * q0 - v1 / det - d0)
        t1 = wt * (q1 * q1 - v0 / det - d1)
        t2 = wt * (q0 * q1 + v2 / det - d2)
        g = np.c_[
            w.T @ self.H,
            wu.T @ self.X,
            wv.T @ self.X,
            (t0 * su**2 + t2 * r * su * sv).sum(axis=0),
            (t1 * sv**2 + t2 * r * su * sv).sum(axis=0),
            (t2 * su * sv * (1 - r * r)).sum(axis=0),
        ]
        d = p.reshape(self.k, self.npar) - self.center
        reg = np.sum(d * d * self.R)
        return -ll.sum() + 0.5 * reg, (-g + self.R * d).ravel()

    def fit(self, starts=None, maxiter=260):
        if starts is None:
            starts = []
            if self.k == 1:
                for u, width in [(0, 0.31), (-0.33, 0.09), (0.33, 0.09)]:
                    p = self.center.copy()
                    p[:, self.a] = u
                    p[:, -3] = np.log(width)
                    starts.append(p.ravel())
            else:
                starts = [self.center.ravel()]
        b = np.array(self.bounds) / self.fac[:, None]

        def obj(x):
            f, g = self.calc(x * self.fac)
            return f, g * self.fac

        r = min(
            [
                minimize(
                    obj,
                    x / self.fac,
                    method="L-BFGS-B",
                    jac=True,
                    bounds=b,
                    options={"ftol": 1.0e-10, "maxiter": maxiter, "maxcor": 20},
                )
                for x in starts
            ],
            key=lambda x: x.fun,
        )
        r.x *= self.fac
        return r

    def summarize(self, p):
        ph = self.calc(p, "prior")
        w = self.calc(p, "weights")
        s = np.array(
            [(self.mass(p, c) * ph).sum(axis=0) for c in [-0.5, 0.0, 0.5, 1.0, 1.5]]
        )
        return s, w.sum(axis=0)


def tail(rates, delta=13):
    # P[min(N0,N2)-N1 >= delta] under independent Poisson thinning
    v = np.arange(130)
    r = np.asarray(rates).reshape(-1, 3)
    a, b, c = r[:, 0:1], r[:, 1:2], r[:, 2:3]
    assert max(b[:, 0]) < 55.0
    return (
        np.exp(v * np.log(b) - b - gammaln(1 + v))
        * gammainc(delta + v, a)
        * gammainc(delta + v, c)
    ).sum(axis=1)


def simulate(m, p, rng, n=1, tau=0.0, fluct=0.0, field_mode="fit"):
    d = m.d
    prior = m.calc(p, "prior")
    base = m.split(p)
    _, mu, mv, v0, v1, v2 = base[:6]
    arms = [0.0, 0.5, 1.0]
    fg = np.stack([field_mass(m.bg, m.bgpar, x) for x in arms])
    if field_mode == "flat":
        fg.fill(0.4 * 0.44 / 6.0)
    theta = np.floor((d.x.to_numpy() + 11) * 2).astype(int) * 100 + np.floor(
        (d.y.to_numpy() + 5) * 2
    ).astype(int)
    _, tags = np.unique(theta, return_inverse=True)
    nc = tags.max() + 1
    fx = d.ax.to_numpy()
    fy0 = d.ay.to_numpy()
    mag = d.sep_mu.to_numpy()
    x, y, l, s = pmrot(d.ra.to_numpy(), d.dec.to_numpy(), fy.m)
    fgmarks = fg * prior[None, :, 0]
    lo = np.zeros((n, 3))
    sid = np.zeros((n, 3))
    for i in range(0, n, 32):
        b = min(n - i, 32)
        # Common ICRS PM errors in half-degree cells, and multiplicative field+stream-density fluctuations.
        z = rng.standard_normal((3, b, nc))
        scale = np.exp(fluct * z[2][:, tags] - 0.5 * fluct**2)
        projx = (z[0][:, tags] * l - z[1][:, tags] * s) * tau
        projy = (z[0][:, tags] * s + z[1][:, tags] * l) * tau
        u = mu[None, :, :] + ((projx * fx + projy * fy0) / (1.5 * mag))[:, :, None]
        v = mv[None, :, :] + (projy * fx - projx * fy0)[:, :, None]
        q0, q1, q2 = [np.broadcast_to(q, (b, *q.shape)).ravel() for q in [v0, v1, v2]]
        zero = np.zeros_like(q0)
        den = tnorm(u.ravel(), v.ravel(), q0, q1, q2, zero, zero, 1.0)[0]
        for j, c in enumerate(arms):
            sx, sy = 1.5 / 0.2, 1.0 / 0.22
            a = tnorm(
                (u.ravel() - (c - 0.5) / 1.5) * sx,
                v.ravel() * sy,
                q0 * sx**2,
                q1 * sy**2,
                q2 * sx * sy,
                zero,
                zero,
                1.0,
            )[0]
            weight = (np.exp(a - den).reshape(u.shape) * prior[None, :, 1:]).sum(axis=2)
            lo[i : i + b, j] = scale @ fgmarks[j]
            sid[i : i + b, j] = (scale * weight).sum(axis=1)
    return lo, sid


def empirical(t):
    rows = []
    for k in range(-4, 5):
        mid = k * 0.45
        d = t[abs(t.wperp - mid) < 0.22]
        z = slices(d)
        rows.append([mid, len(d), *z])
    return pd.DataFrame(rows, columns="offset n low A V C high".split())


def main(refit, cells):
    rng = np.random.default_rng(57061227)
    fp = PAR["local_field"]
    if refit:
        test = field_base(read("sideband")).fit()
        np.testing.assert_allclose(test, fp, atol=1.0e-5)
    ds = local_sample()
    d = allowed(ds)
    off = empirical(ds)
    print(off.to_string(index=False))
    shifts = off.loc[off.offset != 0, ["A", "V", "C"]].to_numpy()
    center = off.loc[off.offset == 0, ["A", "V", "C"]].to_numpy()[0]
    delta = int(min(center[0], center[2]) - center[1])
    for k, name in [
        (1, "flat"),
        (1, "tilted"),
        (1, "color"),
        (1, "quadratic"),
        (2, "anchored"),
        (2, "tilted"),
    ]:
        m = Kinematic(d, fp, k, name)
        p = PAR["local"][str(k) + name]
        if refit:
            r = m.fit()
            print(
                "Objective difference of refit from original",
                round(r.fun - m.calc(p)[0], 5),
            )
        a, b = simulate(m, p, rng)
        expected = a + b
        print(
            k,
            name,
            "expected",
            expected[0].round(2),
            "sideband and displaced-field tails",
            round(tail(expected, delta)[0], 8),
            round(tail(shifts + b, delta).mean(), 8),
        )
        summary = read("local_poisson")
        tgt = summary[
            (summary.k == k)
            & (summary.model == name)
            & (summary.foreground == "sideband")
        ]
        np.testing.assert_allclose(
            expected, tgt[["A", "V", "C"]].to_numpy(), atol=0.0001
        )
        # Advance the seeded generator identically to the original simulation.
        simulate(m, p, rng, field_mode="flat")
        if cells:
            for tau, fluct in [(0.03, 0.25), (0.10, 0.40)]:
                aa, bb = simulate(m, p, rng, 512, tau, fluct)
                scaled = tail(aa + bb, delta).mean()
                print(
                    "Cell motion and log-density scatter",
                    tau,
                    fluct,
                    "mean tail",
                    round(scaled, 8),
                )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refit", action="store_true")
    parser.add_argument("--cells", action="store_true")
    args = parser.parse_args()
    main(args.refit, args.cells)
