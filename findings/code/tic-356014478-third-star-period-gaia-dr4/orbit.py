"""One orbit fitted to Gaia DR4 visit positions: 5 astrometric terms and 4 Thiele-Innes constants. Needs numpy.

The visit file has the columns: days since BJD 2455197.5, scan angle, parallax factor, position along the scan, error.
"""
import math
import numpy as np


def simplex(f, x0, step, maxiter=1500, ftol=1e-4):
    n = len(x0)
    S = np.array([x0] + [[x0[j] + (step[j] if j == i else 0) for j in range(n)] for i in range(n)], float)
    v = np.array([f(x) for x in S])
    for _ in range(maxiter):
        o = np.argsort(v); S, v = S[o], v[o]
        if v[-1] - v[0] < ftol:
            break
        c = S[:-1].mean(0); r = 2 * c - S[-1]; fr = f(r)
        if fr < v[0]:
            e = 3 * c - 2 * S[-1]; fe = f(e)
            S[-1], v[-1] = (e, fe) if fe < fr else (r, fr)
        elif fr < v[-2]:
            S[-1], v[-1] = r, fr
        else:
            k = 0.5 * (c + S[-1]); fk = f(k)
            if fk < v[-1]:
                S[-1], v[-1] = k, fk
            else:
                S[1:] = 0.5 * (S[1:] + S[0]); v[1:] = [f(x) for x in S[1:]]
    i = int(np.argmin(v))
    return S[i], float(v[i])


def ellipse(t, P, e, phase):
    """phase = fraction of an orbit; closest approach at t = phase * P."""
    M = np.mod(2 * np.pi * (t / P - phase), 2 * np.pi)
    E = M + e * np.sin(M)
    for _ in range(40):
        E = E - np.clip((E - e * np.sin(E) - M) / (1 - e * np.cos(E)), -1, 1)
    return np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)


def size_and_tilt(A, B, F, G):
    """Thiele-Innes constants -> size of the orbit (mas), tilt (degrees)."""
    u, v = 0.5 * (A * A + B * B + F * F + G * G), A * G - B * F
    a = math.sqrt(u + math.sqrt(max(u * u - v * v, 0)))
    return a, math.degrees(math.acos(max(-1, min(1, v / a ** 2))))


def companion(f, m1):
    """Mass solving m2^3 / (m1 + m2)^2 = f, in Suns."""
    lo, hi = 0.0, 1000.0
    for _ in range(80):
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if m ** 3 / (m1 + m) ** 2 < f else (lo, m)
    return 0.5 * (lo + hi)


class Orbit:
    def __init__(self, path, jitter=None):
        self.t, psi, plx, self.y, self.sig = np.loadtxt(path, delimiter=",", skiprows=1).T
        s, c = np.sin(psi), np.cos(psi)
        self.s, self.c = s, c
        self.five = np.column_stack([s, c, s * (self.t - 2700) / 365.25, c * (self.t - 2700) / 365.25, plx])
        self.jitter = 0.0 if jitter is None else jitter
        self.n = len(self.t)

    @property
    def w(self):
        return 1 / np.hypot(self.sig, self.jitter)

    def solve(self, D, z):
        w = self.w
        q = np.linalg.lstsq(D * w[:, None], z * w, rcond=None)[0]
        return q, float(np.sum(((z - D @ q) * w) ** 2))

    def null(self):
        return self.solve(self.five, self.y)[1]

    def design(self, p):
        X, Y = ellipse(self.t, *p)
        return np.column_stack([self.five, X * self.c, X * self.s, Y * self.c, Y * self.s])

    def chi2(self, p):
        if not (p[0] > 5 and 0 <= p[1] < 0.97):
            return 1e18
        return self.solve(self.design(p), self.y)[1]

    def periods(self, pmin=10.0, pmax=4000.0, over=5):
        span = self.t.max() - self.t.min()
        nu = np.arange(1 / pmax, 1 / pmin, 1 / (over * span))
        return 1 / nu[::-1]

    def scan(self, periods, eccs=(0.0, 0.2, 0.4, 0.6, 0.75, 0.9), nphase=20):
        """Best chi2 (and its e, phase) at every trial period."""
        ee, ph = (x.ravel() for x in np.meshgrid(eccs, np.arange(nphase) / nphase, indexing="ij"))
        w = self.w
        z = self.y * w
        Q = np.linalg.qr(self.five * w[:, None])[0]
        z = z - Q @ (Q.T @ z)
        out = np.empty((len(periods), 3))
        for k, P in enumerate(periods):
            X, Y = ellipse(self.t[None, :], P, ee[:, None], ph[:, None])
            D = np.stack([X * self.c, X * self.s, Y * self.c, Y * self.s], axis=2) * w[None, :, None]
            D = D - Q @ (Q.T @ D)
            N = D.transpose(0, 2, 1) @ D + 1e-9 * np.eye(4)
            b = D.transpose(0, 2, 1) @ z
            chi = z @ z - np.sum(b * np.linalg.solve(N, b[..., None])[..., 0], axis=1)
            i = int(np.argmin(chi))
            out[k] = chi[i], ee[i], ph[i]
        return out

    def refine(self, p):
        for scale in (1.0, 0.2):
            p, c = simplex(self.chi2, p, (0.02 * p[0] * scale, 0.07 * scale, 0.05 * scale), ftol=1e-5)
        return p, c

    def fit(self, pmin=10.0, pmax=4000.0, tries=8):
        """Search all periods, refine the best ones."""
        per = self.periods(pmin, pmax)
        g = self.scan(per)
        starts = []
        for i in np.argsort(g[:, 0]):
            if all(abs(per[i] / q[0] - 1) > 0.03 for q in starts):
                starts.append((per[i], min(g[i, 1], 0.95), g[i, 2]))
            if len(starts) == tries:
                break
        self.peaks = sorted((self.refine(q) for q in starts), key=lambda r: r[1])
        self.p, self.best = self.peaks[0]
        self.describe()
        return self

    def set_jitter(self):
        """Extra error that makes chi2 equal the degrees of freedom (12 fitted numbers)."""
        lo, hi = 0.0, 5.0
        dof = self.n - 12
        self.jitter = 0.0
        if self.chi2(self.p) <= dof:
            return 0.0
        for _ in range(50):
            self.jitter = 0.5 * (lo + hi)
            lo, hi = (self.jitter, hi) if self.chi2(self.p) > dof else (lo, self.jitter)
        return self.jitter

    def describe(self):
        q = self.solve(self.design(self.p), self.y)[0]
        self.q = q
        self.parallax = q[4]
        self.a, self.tilt = size_and_tilt(*q[5:])

    def copies(self, n=60, seed=1):
        """Noise copies of the best fit: scatter of period, e, size, tilt and parallax."""
        rng = np.random.default_rng(seed)
        y0, p0 = self.y.copy(), self.p
        D = self.design(p0)
        model = D @ self.solve(D, y0)[0]
        rows = []
        for _ in range(n):
            self.y = model + rng.normal(0, 1 / self.w)
            p, _ = simplex(self.chi2, p0, (0.01 * p0[0], 0.03, 0.02), maxiter=300, ftol=1e-3)
            q = self.solve(self.design(p), self.y)[0]
            rows.append((p[0], p[1], *size_and_tilt(*q[5:]), q[4]))
        self.y = y0
        self.err = dict(zip(("P", "e", "a", "tilt", "parallax"), np.std(rows, axis=0)))
        self.samples = np.array(rows)
        return self.err

    def held(self, P, e=None):
        """Best orbit with the period (and if given the eccentricity) held."""
        eccs = (e,) if e is not None else (0.0, 0.2, 0.4, 0.6, 0.75, 0.9)
        g = self.scan([P], eccs=eccs, nphase=60)[0]
        if e is None:
            x, c = simplex(lambda x: self.chi2((P, x[0], x[1])), (min(g[1], 0.95), g[2]), (0.05, 0.03))
            p = (P, x[0], x[1])
        else:
            x, c = simplex(lambda x: self.chi2((P, e, x[0])), (g[2],), (0.02,))
            p = (P, e, x[0])
        q = self.solve(self.design(p), self.y)[0]
        return c, size_and_tilt(*q[5:])[0]
