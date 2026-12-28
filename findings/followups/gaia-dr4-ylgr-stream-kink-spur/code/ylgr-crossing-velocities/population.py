"""Three-component exploratory continuation, stellar membership and sensitivity."""

import argparse
import numpy as np
import pandas as pd
from scipy.optimize import minimize, linear_sum_assignment
from geometry import read, PAR, coeff3, transform, loadp, fvel, fromfit, icov, invnorm
from motion import Field, bf, tnorm


class Strands:
    def __init__(self, d, k, bg, logf, pmgrad=True, correct=False):
        x, y, g, c, u, v = Field.inputs(d)
        self.d = d
        self.k = k
        self.bg = bg
        self.logf = logf
        self.grad = pmgrad
        self.correct = correct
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
        self.A = np.column_stack([1 + 0 * x, x, x * x])
        self.y = y[:, None] * 3
        self.u = u[:, None]
        self.v = v[:, None]
        self.e0 = d.errx.to_numpy()[:, None] ** 2
        self.e1 = d.erry.to_numpy()[:, None] ** 2
        self.e2 = d["cov"].to_numpy()[:, None]
        self.n = self.H.shape[1]
        self.ns = 18
        self.reg = np.r_[
            np.repeat(0.11, 9),
            np.repeat(3.0, 4),
            np.tile(
                [
                    0.075,
                    0.08,
                    0.13,
                    0.045,
                    0.14,
                    0.65,
                    0.018,
                    0.22,
                    0.8,
                    1.5,
                    0.22,
                    0.8,
                    1.5,
                    9.0,
                    9.0,
                    0.12,
                    0.12,
                    0.11,
                ],
                k,
            ),
        ]
        self.mean = np.r_[
            np.zeros(self.n),
            np.tile(
                [
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    np.log(0.6),
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    -0.045,
                    np.log(0.085),
                    np.log(0.085),
                    0,
                ],
                k,
            ),
        ]
        L = (-0.6, 0.6) if pmgrad else (0.0, 0.0)
        self.bounds = [(-9.0, 9.0)] * self.n + (
            [(-8, 8)] * 3
            + [(-3.5, 3.5)]
            + [(-6, 6)] * 2
            + [(-2.55, 0.82)]
            + [(-1, 1), (-2, 2), (-2, 2)] * 2
            + [L, L]
            + [(-4.1, -0.9)] * 2
            + [(-2.0, 2.0)]
        ) * k
        assert len(self.reg) == len(self.bounds) == len(self.mean)

    def split(self, p):
        return p[: self.n], p[self.n :].reshape(self.k, self.ns)

    def join(self, alpha, p):
        return np.r_[alpha, p.ravel()]

    def calc(self, p, ret=None):
        alpha, b = self.split(p)
        Y = self.A @ b[:, 3:6].T
        sy = np.exp(b[:, 6])
        dy = self.y - Y
        zy = dy / sy
        logy = -0.5 * zy**2 - np.log(sy) - 0.5 * np.log(2 * np.pi)
        mu = self.A @ b[:, 7:10].T + b[:, 13] * dy
        mv = self.A @ b[:, 10:13].T + b[:, 14] * dy
        su, sv = np.exp(b[:, 15:17]).T
        r = np.tanh(b[:, 17])
        h = (self.H @ alpha - self.logf)[:, None] + self.A @ b[:, :3].T + logy
        v0 = su**2 + self.e0
        v1 = sv**2 + self.e1
        v2 = r * su * sv + self.e2
        det = v0 * v1 - v2**2
        du = self.u - mu
        dv = self.v - mv
        q0 = (du * v1 - dv * v2) / det
        q1 = (dv * v0 - du * v2) / det
        if self.correct:
            zero = np.zeros(mu.size)
            logz, dx, dv0, d0, d1, d2 = [
                z.reshape(mu.shape)
                for z in tnorm(
                    mu.ravel(),
                    mv.ravel(),
                    v0.ravel(),
                    v1.ravel(),
                    v2.ravel(),
                    zero,
                    zero,
                    1.6,
                )
            ]
        else:
            logz, dx, dv0, d0, d1, d2 = (0.0,) * 6
        lp = -np.log(2 * np.pi) - 0.5 * (np.log(det) + q0 * du + q1 * dv) - logz
        # log-odds and normalized likelihood, stable over wide tails
        mx = np.maximum(0, h.max(axis=1))
        mt = np.maximum(self.bg, (h + lp).max(axis=1))
        a = np.exp(h - mx[:, None])
        t = np.exp(h + lp - mt[:, None])
        n = a.sum(axis=1) + np.exp(-mx)
        m = t.sum(axis=1) + np.exp(self.bg - mt)
        score = mt + np.log(m) - mx - np.log(n)
        if ret == "score":
            return score
        wt = t / m[:, None]
        pi = a / n[:, None]
        if ret == "wt":
            return wt
        if ret == "pi":
            return pi
        if ret == "params":
            return Y, mu, mv, sy, su, sv, r, wt
        t0 = wt * (q0 * q0 - v1 / det - d0)
        t1 = wt * (q1 * q1 - v0 / det - d1)
        t2 = wt * (q0 * q1 + v2 / det - d2)
        w = wt - pi
        wu = wt * (q0 - dx)
        wv = wt * (q1 - dv0)
        ga = w.sum(axis=1) @ self.H
        g = np.c_[
            w.T @ self.A,
            (w * zy / sy - wu * b[:, 13] - wv * b[:, 14]).T @ self.A,
            (w * (zy * zy - 1)).sum(axis=0),
            wu.T @ self.A,
            wv.T @ self.A,
            (wu * dy).sum(axis=0),
            (wv * dy).sum(axis=0),
            (t0 * su * su + t2 * r * su * sv).sum(axis=0),
            (t1 * sv * sv + t2 * r * su * sv).sum(axis=0),
            (t2 * su * sv * (1 - r * r)).sum(axis=0),
        ]
        return -score.sum() + 0.5 * self.reg @ ((p - self.mean) ** 2), self.reg * (
            p - self.mean
        ) - self.join(ga, g)


def make(src, k, **opts):
    return Strands(src[0], k, src[1], src[2], **opts)


def scales(m):
    return np.r_[
        [0.5, 0.8, 1.0, 1.0, 0.6, 0.45, 0.7, 0.45, 0.6, 0.6, 0.6, 0.6, 0.6],
        np.tile(
            [
                0.65,
                1.25,
                1.65,
                0.36,
                0.63,
                1.0,
                0.6,
                0.077,
                0.16,
                0.26,
                0.08,
                0.16,
                0.26,
                0.09,
                0.09,
                0.58,
                0.58,
                0.68,
            ],
            m.k,
        ),
    ]


def optimize(m, p0, mit=500):
    fac = scales(m)

    def obj(q):
        v, g = m.calc(q * fac)
        return v, g * fac

    b = np.array(m.bounds) / fac[:, None]
    e = minimize(
        obj,
        p0 / fac,
        jac=True,
        bounds=b,
        method="L-BFGS-B",
        options={"ftol": 2.0e-10, "maxiter": mit, "maxcor": 24},
    )
    e.x *= fac
    return e


def transformed(x, shift, scale):
    t = x.copy().reset_index(drop=True)
    t["scale"] = scale
    t["shift"] = shift
    t["dy"] = (t.dy - shift) / scale
    t["erry"] /= scale
    t["cov"] /= scale
    return t


def src(d, params=None):
    F = Field(d, L=1.17)
    if params is None:
        fp = F.fit()
        sf, b = bf(d)
    else:
        fp, sf = params
        b = bf(d, sf)[1]
    return (d, F.evaluate(fp), b), (fp, sf)


def seed():
    # Rounded broad starting shapes, no data-driven PM coefficients or selection weights carried over.
    h = np.zeros(13)
    h[[4, 5, 6, 7]] = [-1.0, -1.0, 0.4, -0.6]
    b = np.zeros((3, 18))
    b[:, 0] = -0.8
    b[:, 3:6] = np.array([[-1.0, 1.0, 0.0], [1.0, 1.0, 1.0], [-1.0, 1.5, 0.5]])
    b[:, 6] = np.log([0.8, 0.7, 1.7])
    b[:, 7:10] = np.array([[0.05, 0.0, 0.0], [0.1, -0.25, 0.0], [0.0, -0.5, 0.0]])
    b[:, 10:13] = np.array([[-0.2, 0.2, 0.0], [-0.15, 0.3, 0.0], [1.0, 0.4, 0.0]])
    b[:, 13:15] = np.array([[0.08, -0.09], [0.1, -0.09], [0.05, -0.2]])
    b[:, 15:17] = np.log(0.15)
    return transform(np.r_[h, b.ravel()], 3)


def srcfit(d, L=1.17, initial=None, precise=True):
    F = Field(d, L=L)
    fp = F.fit()
    sp, lf = bf(d)
    m = make((d, F.evaluate(), lf), 3)
    x0 = seed() if initial is None else initial
    f = optimize(m, x0, mit=400)
    if precise:
        m.correct = True
        f = optimize(m, f.x, mit=330)
    if not f.success:
        f = optimize(m, f.x, mit=380)
    return m, f, (fp, sp)


def preds(z, a, P, coef):
    p = transform(P, 3, back=True)[-54:].reshape(3, 18)

    # Use historic label ordering by maximum proximity in central y and proper motion.
    scores = np.linalg.norm(
        (p[:, None, [3, 7, 10]] - coeff3()[None, :, [3, 7, 10]])
        / np.array([1.0, 0.3, 0.35]),
        axis=2,
    )
    i, j = linear_sum_assignment(scores)
    idx = np.argsort(j)
    p = p[idx]
    m = make(src(z, coef)[0], 3, correct=True)
    w = m.calc(P, "wt")[:, idx]
    data = z[["source_id", "tag", "rv", "branch"]].copy()
    ux = z.dx.to_numpy()
    vy = z.dy.to_numpy() * z.scale.to_numpy() + z["shift"].to_numpy()
    x = z.x.to_numpy()
    y = z.y.to_numpy()
    for k, b in enumerate(p):
        u, v = fvel(b, x, y)
        data[f"d{k}"] = np.hypot(ux - u, vy - v)
        data[f"pred{k}"] = fromfit(k, x, y, p=b).vr
        data[f"w{k}"] = w[:, k]
    data["assigned"] = np.argmax(w, axis=1)
    data["maxwt"] = w.max(axis=1)
    data["pc"] = np.choose(data.assigned, [data[f"pred{i}"] for i in range(3)])
    data["fixed"] = np.choose(data.branch, [data[f"pred{i}"] for i in range(3)])
    data["nearest"] = np.argmin(data[["d0", "d1", "d2"]].to_numpy(), axis=1)
    return data


def variants():
    p = seed()
    h = transform(p, 3, back=True)
    b = h[13:].reshape(3, 18)
    b[:, 4] = [1.0, 1.0, 2.0]
    b[:, 5] = [0.0, 1.7, 1.0]
    b[:, 8] = [0.0, -0.4, -0.7]
    b[:, 11] = [0.2, 0.4, 0.5]
    b[:, 13] = [0.12, 0.14, 0.06]
    b[:, 14] = [-0.12, -0.10, -0.28]
    b[:, 15] = np.log([0.07, 0.1, 0.13])
    b[:, 16] = np.log([0.08, 0.16, 0.065])
    b[:, 17] = [-1.1, -0.7, 0.0]
    return [("rounded", p), ("narrow", transform(h, 3)), ("full_init", loadp())]


def prior(p, level=-2.8, s=0.13):
    # c ~ .72 + .12(G-19.3) with a broad old-population color ridge.
    h = p.copy()
    h[:13] = 0.0
    a, b, c = 0.11, 0.27, 0.12 * 1.6
    h[0] = level - 0.5 * (a / s) ** 2
    h[4:9] = np.array([-a * b, -0.5 * b * b, a * c, -0.5 * c * c, b * c]) / s**2
    return h


def multistart(d, L=1.17, more=True):
    cold = prior(seed(), -2.75, 0.13)
    starts = [loadp(), cold]
    if more:
        starts.append(prior(variants()[1][1], -1.5, 0.15))
    m, r, fp = srcfit(d, L, starts[0])
    solutions = [r]
    for p in starts[1:]:
        m.correct = False
        x = optimize(m, p, mit=450)
        m.correct = True
        f = optimize(m, x.x, mit=300)
        if not f.success:
            f = optimize(m, f.x, mit=300)
        solutions.append(f)
    return m, min(solutions, key=lambda z: z.fun), fp, [f.fun for f in solutions]


def prepare():
    a, b = [transformed(read(name), 0.85, 2.45 / 1.6) for name in ["even", "odd"]]
    d = pd.concat([a, b], ignore_index=True)
    test = (
        read("stars")
        .drop(columns=["g"])
        .rename(columns={"phot_g_mean_mag": "g", "bp_rp": "c"})
    )
    return a, b, d, transformed(test, 0.85, 2.45 / 1.6)


def check():
    a, b, d, z = prepare()
    # Exploratory inspection used these same stars to choose model order.
    fg = PAR["extended_even_field"]
    x = src(b, fg)[0]
    print("Exploratory scores on odd stars, 2 to 6 components")
    for k in range(2, 7):
        m = make(x, k, correct=True)
        print(k, round(m.calc(PAR["extended_even"][str(k)], "score").sum(), 3))
    fg = PAR["extended_field"]
    m = make(src(d, fg)[0], 3, correct=True)
    w = m.calc(loadp(), "wt")
    print("Total weights", w.sum(axis=0).round(2))
    print(
        "Above 0.7",
        (w > 0.7).sum(axis=0),
        "previously catalogued",
        (w[d.published == 1] > 0.7).sum(axis=0),
    )
    res = preds(z, d, loadp(), fg)
    np.testing.assert_allclose(res.fixed, z.prediction, atol=0.0001)
    np.testing.assert_allclose(
        res[["w0", "w1", "w2"]].to_numpy()[3:],
        z[["w0", "w1", "w2"]].to_numpy()[3:],
        atol=1.0e-5,
    )
    print(
        res[["tag", "branch", "nearest", "assigned", "maxwt", "fixed", "rv"]]
        .round(4)
        .to_string(index=False)
    )
    # On the SDSS sample, use the full astrometric covariance and intrinsic spread.
    s = read("sdss")
    for p in coeff3():
        u, v = fvel(p, s.x, s.y)
        c0, c1, c2 = icov(p)
        q = invnorm(s.dx - u, s.dy - v, c0 + s.errx**2, c1 + s.erry**2, c2 + s["cov"])
        s["qcheck"] = q if "qcheck" not in s else np.minimum(q, s.qcheck)
    np.testing.assert_allclose(s.qcheck, s.qmin, atol=0.0001)
    print("SDSS matches outside historic list with q<3", sum(~s.known & (s.qcheck < 3)))


def resample(n):
    a, b, d, z = prepare()
    # Exclude legacy and survey matches, then refit from three initializations.
    d = d[(d.published == 0) & (d.sdss == 0)].reset_index(drop=True)
    m, r, fp, L = multistart(d)
    print("Loss by start", np.round(L, 4))
    q = preds(z, d, r.x, fp)
    print(q[["tag", "maxwt", "fixed", "rv"]].round(3).to_string(index=False))
    print(
        "C minus A, fixed sequence labels",
        (q.fixed.to_numpy()[[0, 4]] - q.fixed.to_numpy()[[1, 5]]).round(3),
    )
    if not n:
        return
    tags = np.floor((d.x + 10.0) / 2) * 4 + np.floor((d.y + 3.5) / 1.75)
    cells = [np.flatnonzero(tags == i) for i in range(40)]
    rng = np.random.default_rng(56715206)
    out = []
    for i in range(n):
        idx = np.concatenate([cells[q] for q in rng.integers(0, 40, 40)])
        u = d.iloc[idx].reset_index(drop=True)
        m, fit, fg = srcfit(u, initial=r.x)
        data = preds(z, u, fit.x, fg)
        w = data.fixed.to_numpy()
        out.append([w[0] - w[1], w[4] - w[5]])
    print(
        "Bootstrap sensitivity, fixed labels",
        np.quantile(out, [0.025, 0.50, 0.975], axis=0).round(2),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refit", action="store_true")
    parser.add_argument("--bootstrap", type=int, default=0)
    args = parser.parse_args()
    check()
    if args.refit or args.bootstrap:
        resample(args.bootstrap)
