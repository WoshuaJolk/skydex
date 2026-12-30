"""The five delays with a second program (needs numpy and scipy): python3 fit.py

Model: random walk with free strength and memory, a smooth slow drift of the second image
(Matern 5/2, 1,200 days), free extra scatter. It follows the program of David Jimenez Alba's page
with eleven delays step by step. Of 42 delays in Raiteri and others 2026, 26 pass the limits of that
page (function passes), and all 26 are right within 25 days.
Delay: positive if the second image comes later.
"""
import csv
import math
import os
import sys
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
SHIFTS = np.arange(-520.0, 520.1, 4.0)
DEEP = "deep" in sys.argv   # carry the search to the end, not only 160 and 140 steps


def rows(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def curves():
    out = {}
    for r in rows("curves.csv"):
        out.setdefault(r["name"], []).append(
            np.array([[float(x) for x in r[k].split()] for k in ("days", "magnitudes", "errors")]))
    return out


class Pair:
    def __init__(self, A, B):
        self.na, self.nb = A.shape[1], B.shape[1]
        self.n = self.na + self.nb
        self.ta, self.tb = A[0], B[0]
        self.y = np.r_[A[1], B[1]]
        self.e2 = np.r_[A[2], B[2]] ** 2
        H = np.zeros((self.n, 2))
        H[:self.na, 0] = 1
        H[self.na:, 1] = 1
        self.right = np.column_stack([self.y, H])
        r = math.sqrt(5) * abs(B[0][:, None] - B[0][None]) / 1200.0
        self.slow = (1 + r + r * r / 3) * np.exp(-r)
        self.da = abs(A[0][:, None] - A[0][None])
        self.db = abs(B[0][:, None] - B[0][None])
        self.i = np.arange(self.n)
        self.start = max(0.5 * (A[1].std() + B[1].std()), 0.05)

    def likelihood(self, shifts, p, apart=False):
        strength, memory, drift, scatter = p
        v, tau, a = math.exp(2 * strength), math.exp(memory), self.na
        C = np.zeros((len(shifts), self.n, self.n))
        C[:, :a, :a] = v * np.exp(-self.da / tau)
        C[:, a:, a:] = v * np.exp(-self.db / tau) + math.exp(2 * drift) * self.slow
        if not apart:
            moved = self.tb[None, None, :] - np.asarray(shifts)[:, None, None]
            X = v * np.exp(-abs(self.ta[None, :, None] - moved) / tau)
            C[:, :a, a:] = X
            C[:, a:, :a] = X.transpose(0, 2, 1)
        C[:, self.i, self.i] += self.e2 + math.exp(2 * scatter)
        L = np.linalg.cholesky(C)
        Z = np.linalg.solve(L, np.broadcast_to(self.right, (len(L),) + self.right.shape))
        z, h = Z[:, :, 0], Z[:, :, 1:]
        M = np.einsum("lna,lnb->lab", h, h)
        M[:, [0, 1], [0, 1]] += 1e-8
        b = np.einsum("lna,ln->la", h, z)
        x = np.linalg.solve(M, b[:, :, None])[:, :, 0]
        return -0.5 * ((z * z).sum(1) - (b * x).sum(1) + 2 * np.log(L[:, self.i, self.i]).sum(1)
                       + np.linalg.slogdet(M)[1] + (self.n - 2) * math.log(2 * math.pi))

    def search(self, p0, shift, apart, steps):
        def f(p):
            s, m, d, j = p
            if not (-4.5 <= s <= 1.2 and 2.5 <= m <= 7.8 and -6.5 <= d <= 0.8 and -6.5 <= j <= -1.2):
                return 1e12
            try:
                value = -float(self.likelihood([shift], p, apart)[0])
            except np.linalg.LinAlgError:
                return 1e12
            return (value + 0.5 * ((m - math.log(300.0)) / 1.4) ** 2
                    + 0.5 * ((d - math.log(0.08)) / 1.5) ** 2)
        x = np.array(p0)
        for n in ((2000, 2000) if DEEP else (steps,)):
            x = minimize(f, x, method="Nelder-Mead", options=dict(maxiter=n)).x
        return x


def fit(A, B):
    P = Pair(A, B)
    p = P.search([math.log(P.start), math.log(300.0), math.log(0.06), math.log(0.015)], 0.0, True, 160)
    apart = P.likelihood([0.0], p, True)[0]
    first = SHIFTS[P.likelihood(SHIFTS, p).argmax()]
    q = P.search(p, first, False, 140)
    apart = max(apart, P.likelihood([0.0], q, True)[0])
    c = P.likelihood(SHIFTS, q)
    top = SHIFTS[c.argmax()]
    fine = np.arange(max(-540.0, top - 45), min(540.0, top + 45.5))
    f = P.likelihood(fine, q)
    k = int(f.argmax())
    w = np.exp(c - c.max())
    w /= w.sum()
    v = np.cumsum(np.exp(f - f.max()))
    v /= v[-1]
    at = lambda x: fine[min(len(fine) - 1, int(np.searchsorted(v, x)))]
    none = P.likelihood([0.0], q)[0]
    return dict(delay=float(at(0.5)), error=float(max(0.5 * (at(0.84135) - at(0.15865)), 1.0)),
                gain=float(f[k] - apart), over_none=float(f[k] - none),
                weight=float(w[abs(SHIFTS - fine[k]) <= 45].sum()))


def passes(o):
    d = abs(o["delay"])
    return (o["gain"] >= 9.5 and o["over_none"] >= 7 and o["weight"] >= 0.9 and d / o["error"] >= 2.8
            and min(abs(d - 182.625), abs(d - 365.25)) >= 12)


def show(label, o):
    print("%-34s delay %6.0f +- %4.1f, gain %6.2f, over no delay %6.2f, weight %.2f, %s"
          % (label, o["delay"], o["error"], o["gain"], o["over_none"], o["weight"],
             "passes" if passes(o) else "fails"), flush=True)


if __name__ == "__main__":
    for name, (A, B) in curves().items():
        show(name, fit(A, B))
