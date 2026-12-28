"""Score the frozen proper-motion and morphology models on odd-index Gaia stars.
Optionally refit all three samples and compute sandwich errors with estimated foreground.
"""

import argparse
import numpy as np
import pandas as pd
from numpy.polynomial.legendre import leggauss
from scipy.special import expit, logsumexp, ndtr
from scipy.optimize import minimize
from scipy.optimize._numdiff import approx_derivative
from scipy.stats import t as tdist
from geometry import read, rad, decode, Model, refcoef

NODES, WGTS = leggauss(14)
PHI = (2 * np.pi) ** -0.5


class Field:
    """Background conditional on longitude, latitude, magnitude and color. Fit only in PM sidebands."""

    def __init__(self, a, R=1.6, L=0.86):
        x, y, g, c, u, v = self.inputs(a)
        self.u = u
        self.v = v
        self.R = R
        self.L = L
        self.w = np.maximum(np.abs(u), np.abs(v)) >= L
        self.Z = np.column_stack([1 + 0 * x, x, y, g, c, x * x, x * y])
        self.W = np.column_stack([1 + 0 * x, x, y, g, c])
        self.nz = self.Z.shape[1]
        self.nw = self.W.shape[1]
        self.A = np.column_stack(
            [self.Z * u[:, None], self.Z * v[:, None], u * u, u * v, v * v]
        )
        self.p = np.zeros(self.A.shape[1])

    @staticmethod
    def inputs(a):
        return (
            a.x.to_numpy() / 10,
            a.y.to_numpy() / 3,
            (a.g.to_numpy() - 19.3) / 1.6,
            (a.c.to_numpy() - 0.83) / 0.27,
            a.dx.to_numpy(),
            a.dy.to_numpy(),
        )

    def grid(self, full=False):
        R, L = self.R, self.L
        if full:
            rect = [(-R, R, -R, R)]
        else:
            rect = [(-R, -L, -R, R), (L, R, -R, R), (-L, L, -R, -L), (-L, L, L, R)]
        nodes, w = leggauss(7 if full else 6)
        vals = []
        for a, b, c, d in rect:
            u, v = np.meshgrid(
                (a + b) / 2 + (b - a) * nodes / 2, (c + d) / 2 + (d - c) * nodes / 2
            )
            wt = np.outer(w, w) * (b - a) * (d - c) / 4
            vals.append(
                np.c_[
                    u.ravel(),
                    v.ravel(),
                    (u * u).ravel(),
                    (u * v).ravel(),
                    (v * v).ravel(),
                    wt.ravel(),
                ]
            )
        vals = np.vstack(vals)
        return vals[:, :5].T.copy(), vals[:, 5].copy()

    def theta(self, p, sel):
        z = self.Z[sel]
        return np.c_[
            z @ p[: self.nz], z @ p[self.nz : 2 * self.nz], np.tile(p[-3:], (len(z), 1))
        ]

    def fit(self):
        w = self.w
        z = self.Z[w]
        S = self.A[w].sum(axis=0)
        x, wt = self.grid()

        def obj(p):
            t = self.theta(p, w)
            e = np.exp(t @ x) * wt
            norm = e.sum(axis=1)
            g = (e @ x.T) / norm[:, None]
            grad = np.r_[g[:, 0] @ z, g[:, 1] @ z, g[:, 2:].sum(axis=0)] - S
            return np.sum(np.log(norm)) - S @ p + 0.5 * (p @ p), grad + p

        res = minimize(
            obj,
            self.p,
            jac=True,
            method="L-BFGS-B",
            bounds=[(-3, 3)] * len(self.p),
            options={"ftol": 1e-12},
        )
        self.p = res.x
        return self.p

    def evaluate(self, p=None):
        if p is None:
            p = self.p
        x, wt = self.grid(full=True)
        return self.A @ p - np.log(np.exp(self.theta(p, slice(None)) @ x) @ wt)


class Mixture:
    """Probability of each measured proper motion, given position and field/stream mixture."""

    def __init__(self, a, bg, ord=3, extras=""):
        self.data = a
        self.bg = bg
        self.extras = extras
        x, y, g, c, u, v = Field.inputs(a)
        self.x = x
        self.y = y
        self.u = a.mux.to_numpy()
        self.v = a.muy.to_numpy()
        self.u0 = self.u - u
        self.v0 = self.v - v
        self.r0 = self.v0 / self.u0
        self.cos = np.cos(y * 3 * rad)
        self.sin = np.sin(y * 3 * rad)
        self.e0 = a.errx.to_numpy() ** 2
        self.e1 = a.erry.to_numpy() ** 2
        self.e2 = a["cov"].to_numpy()
        self.A = np.column_stack(
            [x**j for j in range(ord + 1)]
            + [y, x * y]
            + ([y**2] if "Q" in extras else [])
        )
        self.B = np.column_stack(
            [x**j for j in range(ord + 1)]
            + ([x * y] if "T" in extras else [])
            + ([y**2] if "Q" in extras else [])
        )
        self.H = np.column_stack(
            [
                1 + 0 * x,
                x,
                y,
                x * x,
                x * y,
                y * y,
                x**3,
                x**2 * y,
                x * y**2,
                y**3,
                c,
                c * c,
                g,
                g * g,
                c * g,
            ]
        )
        self.n1 = self.A.shape[1]
        self.n2 = self.B.shape[1]
        self.n3 = self.H.shape[1]
        self.init = np.r_[
            np.zeros(self.n1 + self.n2),
            np.log(0.13),
            np.log(0.14),
            0,
            0,
            0,
            -1.0,
            0.0,
            -1.0,
            0.0,
            -1.0,
            0,
            0,
            0,
            0,
            -1.0,
            -1.0,
            0.0,
            -0.3,
            0,
        ]
        self.bounds = (
            [(-2, 2)] * (self.n1 + self.n2)
            + [(-4, -0.55)] * 2
            + [(-2, 2), (-6, 6)]
            + [(-9, 9)] * self.n3
        )
        self.kidx = self.n1 + self.n2 + 3
        self.reg = np.r_[np.zeros(self.n1 + self.n2 + 4), np.ones(self.n3) * 0.11]
        assert len(self.init) == len(self.bounds) == len(self.reg)

    def fit(self, k=None, init=None):
        bounds = self.bounds.copy()
        if k is not None:
            bounds[self.kidx] = (k, k)
        res = minimize(
            self.calc,
            self.init if init is None else init,
            jac=True,
            method="L-BFGS-B",
            bounds=bounds,
            options={"ftol": 1e-11, "maxiter": 800},
        )
        if not res.success:
            print("fit warning", res.message)
        return res.x

    def info(self, p):
        z = self.calc(p, "params")
        return [self.calc(p, "score").sum(), p[self.kidx], z[3].sum(), *z[4:]]


def tnorm(mu, mv, v0, v1, v2, u0, v00, R):
    """log box mass and derivatives wrt means, twice variances, covariance. Includes Plackett corner formula."""
    sx = np.sqrt(v0)
    sy = np.sqrt(v1)
    r = v2 / sx / sy
    ax = (u0 - mu - R) / sx
    bx = ax + 2 * R / sx
    ay = (v00 - mv - R) / sy
    by = ay + 2 * R / sy
    A = np.maximum(ndtr(bx) - ndtr(ax), 0.0)
    B = np.maximum(ndtr(by) - ndtr(ay), 0.0)
    Z = A * B
    d2 = 1 - r * r

    def cdfdiff(a, b, z):
        return ndtr((b - r * z) / np.sqrt(d2)) - ndtr((a - r * z) / np.sqrt(d2))

    def deriv(q, a, b):
        return PHI * np.exp(-0.5 * q * q) * cdfdiff(a, b, q)

    a0 = -deriv(ax, ay, by)
    b0 = deriv(bx, ay, by)
    a1 = -deriv(ay, ax, bx)
    b1 = deriv(by, ax, bx)

    def corner(a, b, r, v):
        return np.exp(-0.5 * (a * a + b * b - 2 * r * a * b) / v)

    def corners(a, b, c, d, r):
        v = 1 - r * r
        return (
            corner(a, c, r, v)
            - corner(b, c, r, v)
            - corner(a, d, r, v)
            + corner(b, d, r, v)
        ) / (2 * np.pi * np.sqrt(v))

    dr = corners(ax, bx, ay, by, r)
    m = (
        (np.minimum(abs(ax), abs(bx)) < 5.7)
        & (np.minimum(abs(ay), abs(by)) < 5.7)
        & (abs(r) > 1e-10)
    )
    rs = r[m, None] * (NODES + 1) / 2
    Z[m] += (
        (corners(ax[m, None], bx[m, None], ay[m, None], by[m, None], rs) @ WGTS)
        * r[m]
        / 2
    )
    valid = Z > 1e-13
    Z = np.maximum(Z, 1e-13)
    mfac = valid.astype(float) / Z
    return (
        np.log(Z),
        -(a0 + b0) * mfac / sx,
        -(a1 + b1) * mfac / sy,
        -(a0 * ax + b0 * bx + r * dr) * mfac / v0,
        -(a1 * ay + b1 * by + r * dr) * mfac / v1,
        dr * mfac / sx / sy,
    )


class Projected(Mixture):
    def __init__(self, a, bg, ord=3, extras="", R=1.6, kbase=0.0, corr=True):
        super().__init__(a, bg, ord, extras)
        self.R = R
        self.kbase = kbase
        self.corr = corr

    def calc(self, p, ret=None):
        a, b = self.n1, self.n1 + self.n2
        h = self.H @ p[(b + 4) :]
        k = p[b + 3] + self.kbase
        pi = expit(h)
        su, sv = np.exp(p[b : b + 2])
        r = np.tanh(p[b + 2])
        mu = self.u0 + self.A @ p[:a]
        vr = (self.r0 + (self.B @ p[a:b]) / 8) * self.cos - k * self.sin
        mv = mu * vr
        v0 = su**2 + self.e0
        v1 = sv**2 + self.e1
        v2 = r * su * sv + self.e2
        det = v0 * v1 - v2**2
        du = self.u - mu
        dv = self.v - mv
        q0 = (du * v1 - dv * v2) / det
        q1 = (dv * v0 - du * v2) / det
        logz, dx, dy, d0, d1, d2 = (
            tnorm(mu, mv, v0, v1, v2, self.u0, self.v0, self.R)
            if self.corr
            else (0.0,) * 6
        )
        lp = -np.log(2 * np.pi) - 0.5 * (np.log(det) + q0 * du + q1 * dv) - logz
        wt = expit(h + lp - self.bg)
        score = np.logaddexp(self.bg, lp + h) - np.logaddexp(h, 0)
        if ret == "score":
            return score
        if ret == "signal":
            return lp
        if ret == "wt":
            return wt
        if ret == "params":
            return mu, mv, pi, wt, su, sv, r
        t0 = wt * (q0 * q0 - v1 / det - d0)
        t1 = wt * (q1 * q1 - v0 / det - d1)
        t2 = wt * (q0 * q1 + v2 / det - d2)
        q0 = q0 - dx
        q1 = q1 - dy
        g = np.r_[
            (wt * (q0 + q1 * vr)) @ self.A,
            (wt * q1 * mu * self.cos) @ self.B / 8,
            (t0 * su * su + t2 * r * su * sv).sum(),
            (t1 * sv * sv + t2 * r * su * sv).sum(),
            (t2 * su * sv * (1 - r * r)).sum(),
            -np.sum(wt * q1 * mu * self.sin),
            (wt - pi) @ self.H,
        ]
        return -score.sum() + 0.5 * np.sum(self.reg * p * p), -g + self.reg * p


class Shape:
    def __init__(self, k, gate=2, slope=2):
        self.k = k
        self.slope = slope
        self.gate = gate
        self.mm = [1 + slope, 1, gate + 1]
        self.gsize = (k - 1) * (gate + 1)
        self.nm = k * (slope + 1)
        self.ns = k
        self.np = self.nm + self.ns + self.gsize
        self.ranges = (
            ([(-3.0, 3.0)] + [(-4.0, 4.0)] * slope) * k
            + [(-2.53, 0.85)] * k
            + [(-6.0, 6.0)] * self.gsize
        )
        self.reg = np.r_[
            np.tile([0.05] + [0.08, 0.7, 0.8, 0.95, 1.0][0:slope], k),
            [0.03] * k,
            [0.14] * self.gsize,
        ]

    def design(self, a):
        self.x = a.x.to_numpy() / 10
        self.y = a.y.to_numpy()[:, None]
        self.f = np.column_stack([self.x**j for j in range(self.slope + 1)])
        self.h = np.column_stack([self.x**j for j in range(self.gate + 1)])
        self.w = a.wt.to_numpy() if "wt" in a.columns else np.ones(len(a))
        return self

    def params(self, p):
        a, b = self.nm, self.nm + self.ns
        m = self.f @ p[:a].reshape((self.k, -1)).T
        s = np.exp(p[a:b])
        h = self.h @ p[b:].reshape((self.k - 1, self.gate + 1)).T
        fit = np.column_stack([np.zeros(len(self.y)), h])
        logp = fit - logsumexp(fit, axis=1)[:, None]
        return m, s, logp

    def calc(self, p, ret=None):
        m, s, lp = self.params(p)
        d = self.y - m
        z1 = (3.5 - m) / s
        z0 = (-3.5 - m) / s
        norm = np.maximum(ndtr(z1) - ndtr(z0), 1e-20)
        lpj = (
            lp - 0.5 * np.log(2 * np.pi) - np.log(s) - 0.5 * (d / s) ** 2 - np.log(norm)
        )
        lt = logsumexp(lpj, axis=1)
        if ret == "density":
            return np.exp(lt)
        mwt = np.exp(lpj - lt[:, None])
        if ret == "probs":
            return mwt
        a0 = np.exp(-0.5 * z0**2) / np.sqrt(2 * np.pi) / norm
        a1 = np.exp(-0.5 * z1**2) / np.sqrt(2 * np.pi) / norm
        w = mwt * self.w[:, None]
        gm = w * (d / s**2 + (a1 - a0) / s)
        gs = w * ((d / s) ** 2 - 1 + a1 * z1 - a0 * z0)
        gp = self.w[:, None] * (mwt - np.exp(lp))
        grad = np.r_[
            (gm.T @ self.f).ravel(), gs.sum(axis=0), (gp[:, 1:].T @ self.h).ravel()
        ]
        return (
            -np.sum(lt * self.w) + 0.5 * np.sum(self.reg * p * p),
            -grad + self.reg * p,
        )

    def init(self):
        a = np.zeros(self.np)
        b = a[: self.nm].reshape((self.k, -1))
        b[:, 0] = np.linspace(-1.25, 1.25, self.k) if self.k > 1 else [0.0]
        b[:, 1] = 1.35 if self.k > 1 else 0.0
        a[self.nm : self.nm + self.ns] = np.log(1.06 if self.k == 1 else 0.46)
        return a

    def fit(self, restarts=0):
        rng = np.random.default_rng(472089)
        best = None
        for i in range(restarts + 1):
            p0 = self.init() + (rng.normal(scale=0.47, size=self.np) if i else 0.0)
            res = minimize(
                self.calc,
                p0,
                jac=True,
                method="L-BFGS-B",
                bounds=self.ranges,
                options={"ftol": 1e-10, "maxiter": 400},
            )
            if best is None or res.fun < best.fun:
                best = res
        return best


class Flexible:
    """Single smooth ridge and step alternatives with varying width, fitted to discovery weights."""

    def __init__(self, d, step=False):
        self.x = d.x.to_numpy() / 10
        self.y = d.y.to_numpy()
        self.step = step
        self.w = d.wt.to_numpy() if "wt" in d.columns else np.ones(len(d))

    def dens(self, p):
        x, y = self.x, self.y
        z = p[0] + p[1] * x + p[2] * x * x + p[3] * x**3
        if self.step:
            z += p[7] * np.tanh((x - p[8]) / np.exp(p[9]))
        s = np.exp(p[4] + p[5] * x + p[6] * x * x)
        return (
            -0.5 * ((z - y) / s) ** 2
            - 0.5 * np.log(2 * np.pi)
            - np.log(s)
            - np.log(np.maximum(ndtr((3.5 - z) / s) - ndtr((-3.5 - z) / s), 1e-20))
        )

    def fit(self):
        bounds = [
            (-2.0, 2.0),
            (-3.0, 3.0),
            (-3.0, 3.0),
            (-3.0, 3.0),
            (-1.0, 0.85),
            (-1.0, 1.0),
            (-1.0, 1.0),
        ]
        p0 = np.r_[0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0]
        reg = np.r_[0.05, 0.08, 0.7, 0.8, 0.03, 0.6, 0.6]
        if self.step:
            bounds += [(-2.0, 2.0), (-0.5, 0.3), (np.log(0.025), np.log(0.75))]
            p0 = np.r_[p0, 0.55, -0.1, np.log(0.27)]
            reg = np.r_[reg, 0.05, 0.0, 0.0]

        def obj(p):
            return -self.w @ self.dens(p) + 0.5 * reg @ (p * p)

        best = None
        for start in (
            [p0]
            if not self.step
            else [
                np.r_[p0[:7], a, x, np.log(w)]
                for a, x, w in [
                    (0.6, -0.1, 0.3),
                    (-0.6, 0.0, 0.1),
                    (0.6, -0.4, 0.09),
                    (0.6, 0.12, 0.09),
                ]
            ]
        ):
            r = minimize(
                obj, start, bounds=bounds, method="L-BFGS-B", options={"ftol": 1e-11}
            )
            if best is None or r.fun < best.fun:
                best = r
        return best.x


def fz(d, ys):
    x, y = (d.x.to_numpy() / 10)[..., None], ys
    return np.stack(
        np.broadcast_arrays(y, x * y, y * y, x * x * y, x * y * y, y**3), axis=-1
    )


def bf(d, pars=None):
    """Field latitude counts from raw outer-PM annulus integrated using Legendre nodes."""
    a = fz(d, d.y.to_numpy()[:, None] / 3)[:, 0, :]
    nodes, w = leggauss(13)
    v = fz(d, nodes[None, :] * 3.5 / 3)

    def den(p):
        return np.exp(v @ p) * w[None, :] * 3.5

    if pars is None:
        m = np.maximum(abs(d.dx), abs(d.dy)).to_numpy() >= 0.86

        def obj(p):
            w = den(p)
            z = w.sum(axis=1)
            return (
                np.sum(np.log(z[m]) - a[m] @ p) + 0.5 * p @ p,
                ((w[m] / z[m, None])[..., None] * v[m]).sum(axis=(0, 1))
                - a[m].sum(axis=0)
                + p,
            )

        pars = minimize(obj, np.zeros(6), jac=True, method="BFGS").x
    return pars, a @ pars - np.log(den(pars).sum(axis=1))


def model(d, name, p):
    if name in ["smooth", "step"]:
        return Flexible(d, name == "step").dens(p)
    return np.log(
        Shape(int(name), slope=3 if name == "1" else 2).design(d).calc(p, "density")
    )


class Spatial:
    """Use morphology-dependent odds of stream versus field. All PM shapes held fixed."""

    def __init__(self, M, p, logf):
        self.logf = logf
        self.S = M.calc(p, "signal")
        self.bg = M.bg
        x, y, g, c, u, v = Field.inputs(M.data)
        self.H = np.column_stack(
            [
                1 + 0 * x,
                x,
                x * x,
                x * x * x,
                c,
                c * c,
                g,
                g * g,
                c * g,
                x * c,
                x * g,
                y * c,
                y * g,
            ]
        )
        self.n = self.H.shape[1]
        self.reg = np.r_[np.repeat(0.11, 9), np.repeat(3.0, 4)]

    def eval(self, sy, p, ret=None):
        h = self.H @ p + sy - self.logf
        s = np.logaddexp(self.bg, self.S + h) - np.logaddexp(0, h)
        wt = expit(h + self.S - self.bg)
        if ret == "score":
            return s
        if ret == "wt":
            return wt
        return (
            -s.sum() + 0.5 * self.reg @ (p * p),
            self.reg * p - (wt - expit(h)) @ self.H,
        )

    def fit(self, sy):
        return minimize(
            lambda p: self.eval(sy, p),
            np.zeros(self.n),
            jac=True,
            method="L-BFGS-B",
            bounds=[(-9.0, 9.0)] * self.n,
            options={"ftol": 1e-11},
        ).x


def field_mom(F, p):
    w = np.flatnonzero(F.w)
    x, wt = F.grid()
    z = F.Z[w]
    y = np.exp(F.theta(p, w) @ x) * wt
    y /= y.sum(axis=1)[:, None]
    mean = y @ x.T
    second = (y @ (x[:, None, :] * x[None, :, :]).reshape(25, -1).T).reshape(-1, 5, 5)
    C = second - mean[:, :, None] * mean[:, None, :]
    m = F.nz
    T = np.zeros((len(z), 5, len(p)))
    T[:, 0, :m] = z
    T[:, 1, m : 2 * m] = z
    for j in range(3):
        T[:, 2 + j, 2 * m + j] = 1.0
    g = np.zeros_like(F.A)
    g[w] = F.A[w] - np.einsum("ijk,ij->ik", T, mean)
    H = np.einsum("iaj,iab,ibk->jk", T, C, T, optimize=True) + np.eye(len(p))
    return g, H


def influence(F, fp, M, p):
    h, A = field_mom(F, fp)
    g = approx_derivative(
        lambda q: M.calc(q, "score"), p, method="3-point", abs_step=3e-6
    )
    H = approx_derivative(lambda q: M.calc(q)[1], p, method="3-point", abs_step=3e-6)
    H = (H + H.T) * 0.5

    def fun(r):
        M.bg = F.evaluate(r)
        return M.calc(p)[1]

    old = M.bg
    B = approx_derivative(fun, fp, method="3-point", abs_step=3e-6)
    M.bg = old
    iH = np.linalg.pinv(H)
    corrected = g - h @ np.linalg.solve(A, B.T)
    return corrected @ iH.T, iH


def blocks(d):
    x = np.minimum(9, ((d.x.to_numpy() + 10) / 2.0).astype(int))
    y = np.minimum(3, ((d.y.to_numpy() + 3.5) / 1.75).astype(int))
    return {"individual": np.arange(len(x)), "sky": 4 * x + y, "longitude": x}


def se(d, w):
    out = {}
    for k, indices in blocks(d).items():
        b = np.bincount(indices, weights=w)
        b = b[np.unique(indices)]
        n = len(b)
        s = np.std(b, ddof=1) * np.sqrt(n)
        out[k] = (n, s, tdist.ppf(0.975, n - 1) * s)
    return out


def scores(d, L):
    F = Field(d)
    M = Projected(d, F.evaluate(L["field"]))
    mo = Model()
    korbit = refcoef(mo, d.x.to_numpy(), L["orbit"])
    Md = Projected(d, M.bg, kbase=korbit)
    out = d[["source_id", "x", "y"]].copy()
    for k, p in L["pm_train"].items():
        out[k] = (Md if k == "orbit" else M).calc(p, "score")
    _, logf = bf(d, L["field_lat"])
    S = Spatial(M, L["pm_train"]["free"], logf)
    for k, p in L["shapes"].items():
        out[k] = S.eval(model(d, k, p), L["priors"][k], "score")
    out["p_stream"] = M.calc(L["pm_train"]["free"], "wt")
    return out


def pair(d, scores):
    rows = []
    for a, b in [
        ("free", "orbit"),
        ("free", "half"),
        ("free", "unity"),
        ("free", "zero"),
        ("3", "step"),
        ("3", "smooth"),
        ("3", "2"),
        ("2", "step"),
        ("2", "smooth"),
        ("step", "smooth"),
    ]:
        diff = scores[a].to_numpy() - scores[b].to_numpy()
        err = se(d, diff)
        rows.append(
            dict(
                alternative=a,
                reference=b,
                log_gain=diff.sum(),
                **{k + "_se": v[1] for k, v in err.items()},
                **{k + "_lo": diff.sum() - v[2] for k, v in err.items()}
            )
        )
    return pd.DataFrame(rows)


def localize(M):
    j = M.n1 + M.n2
    x = M.data.x.to_numpy()
    M.B = np.c_[M.B, -8.0 * M.sin / M.cos * ((x >= -5) & (x <= 3))]
    M.init = np.insert(M.init, j, 0.0)
    M.reg = np.insert(M.reg, j, 0.0)
    M.bounds.insert(j, (-5, 5))
    M.n2 += 1
    M.kidx += 1
    return M, j


def refit(d, name, L, verbose=True):
    F = Field(d)
    bg = F.evaluate(F.fit())
    M = Projected(d, bg)
    p = M.fit()
    w = M.calc(p, "wt")
    rows = []

    def add(phase, M, p, tests):
        inf, iH = influence(F, F.p, M, p)
        row = dict(
            sample=name,
            model=phase,
            n=len(d),
            weight=M.calc(p, "wt").sum(),
            log_likelihood=M.calc(p, "score").sum(),
        )
        for key, J in tests.items():
            b = np.zeros(len(p))
            b[J] = 1
            err = se(d, inf @ b)
            rows.append(
                dict(
                    **row,
                    quantity=key,
                    estimate=float(p @ b),
                    hessian_se=float(np.sqrt(b @ iH @ b)),
                    **{k + "_se": v[1] for k, v in err.items()},
                    **{k + "_hi": p @ b + v[2] for k, v in err.items()}
                )
            )
            if verbose:
                print(
                    name,
                    phase,
                    key,
                    (p @ b).round(3),
                    "±",
                    round(err["sky"][1], 3),
                    round(err["longitude"][1], 3),
                    flush=True,
                )

    add("free", M, p, {"k": [M.kidx]})
    for k in [-0.5, 0.0, 0.5, 1.0]:
        q = M.fit(k, p)
        rows[0]["ll_k_" + str(k)] = M.calc(q, "score").sum()
    mo = Model()
    Md = Projected(d, bg, kbase=refcoef(mo, d.x.to_numpy(), L["orbit"]))
    b = Md.fit()
    add("orbit", Md, b, {"k_minus_ref": [Md.kidx]})
    rows[-1]["ll_k_0.0"] = Md.calc(Md.fit(0.0, b), "score").sum()
    MM, j = localize(Projected(d, bg))
    q = MM.fit(init=np.insert(p, j, 0.0))
    add(
        "segmented",
        MM,
        q,
        {"wings": [MM.kidx], "inside": [MM.kidx, j], "difference": [j]},
    )
    data = d.copy()
    data["weight"] = w
    data["weight_fixed"] = M.calc(L["pm_train"]["free"], "wt")
    return pd.DataFrame(rows), data, p


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refit", action="store_true")
    args = parser.parse_args()
    h = read("odd").query("abs(dy)<1.6").reset_index(drop=True)
    t = read("even").query("abs(dy)<1.6").reset_index(drop=True)
    L = decode()
    s = scores(h, L)
    targets = read("scores").set_index("source_id").loc[h.source_id]
    for name in targets.columns:
        i, j = name.split("_")
        np.testing.assert_allclose(
            (s[i] - s[j]).to_numpy(), targets[name].to_numpy(), atol=3.0e-5
        )
    a = pair(h, s)
    print(
        "Fitted on",
        len(t),
        "even-index sources. Scores for",
        len(h),
        "odd-index sources",
    )
    print(
        a[["alternative", "reference", "log_gain", "sky_se", "longitude_se"]]
        .round(3)
        .to_string(index=False)
    )
    if args.refit:
        v = []
        for name, d in [
            ("holdout", h),
            ("train", t),
            ("nonrv", pd.concat([t, h], ignore_index=True)),
        ]:
            v.append(refit(d, name, L)[0])
        comp = pd.concat(v, ignore_index=True)
        np.testing.assert_allclose(
            comp.estimate, read("validation").estimate, atol=0.003
        )


if __name__ == "__main__":
    main()
