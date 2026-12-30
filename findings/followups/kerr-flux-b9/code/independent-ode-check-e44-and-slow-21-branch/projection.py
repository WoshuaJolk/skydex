"""Exact graded Teukolsky and source projection, standard library only."""

from fractions import Fraction as Q
from math import comb


# Real rational arithmetic by substituting q = i h. Each target has degree <=2 in h.
def resonance(m, h, inject=0):
    D = {(0, 0): 1, (0, 1): -2, (0, 2): -h * h}
    # Kbar=i K/r
    K = {(1, 0): 1, (1, 2): -h * h, (0, 1): m * h}
    lam = {
        (0, 0): 4,
        (1, 1): -Q(10, 3) * m * h,
        (2, 2): h * h * (Q(10, 189) * (9 - m * m) + inject),
    }

    def mul(a, b):
        out = {}
        for (j, k), x in a.items():
            for (l, n), y in b.items():
                key = (j + l, k + n)
                out[key] = out.get(key, 0) + x * y
        return out

    lin = {(0, 0): 1, (0, 1): -1}
    op = [
        (mul(D, D), lambda d: d * (d - 1)),
        (mul(lin, D), lambda d: -2 * d),
        (mul(K, K), lambda d: -1),
        (mul(lin, K), lambda d: 4),
        (mul({(1, 0): 1}, D), lambda d: -8),
        (mul(lam, D), lambda d: -1),
    ]
    R = {(0, 0): Q(1)}
    logs = []
    for i in range(3):
        for j in range(3):
            if not i + j:
                continue
            forcing = sum(
                x * f(4 + i - j - a + b) * R.get((i - a, j - b), 0)
                for p, f in op
                for (a, b), x in p.items()
                if a + b
            )
            if i == j:
                logs.append(-Q(forcing, 5))
                R[i, j] = 0  # normalization freedom, first log vanishes
            else:
                R[i, j] = -Q(forcing, (i - j) * (5 + i - j))
    return logs


# Monomials A^a v^b u^j y^k t^n i^d w^f with y=sqrt(1-e²), t=e sin chi.
def term(a=0, b=0, j=0, k=0, n=0, d=0, f=0, c=1):
    return Poly({(a, b, j, k, n, d, f): Q(c)})


def poly(x):
    return x if isinstance(x, Poly) else term(c=x)


class Poly(dict):
    def __add__(self, o):
        p = Poly(self)
        for key, x in poly(o).items():
            p[key] = p.get(key, 0) + x
            if not p[key]:
                del p[key]
        return p

    __radd__ = __add__

    def __neg__(self):
        return self * (-1)

    def __sub__(self, o):
        return self + (-o)

    def __rsub__(self, o):
        return -self + o

    def __truediv__(self, n):
        return self * Q(1, n)

    def __mul__(self, o):
        out = Poly()
        other = poly(o)
        for (a, b, j, k, n, d, f), x in self.items():
            for (l, g, r, h, t, i, w), z in other.items():
                if a + l > 10 or b + g > 1:
                    continue
                key = (a + l, b + g, j + r, k + h, n + t, (d + i) % 2, f + w)
                out[key] = out.get(key, 0) + (-x if d + i == 2 else x) * z
        return Poly((k, v) for k, v in out.items() if v)

    __rmul__ = __mul__

    def __pow__(self, n):
        out = term()
        for _ in range(n):
            out = out * self
        return out

    def diff(self, i):
        d = Poly()
        for key, x in self.items():
            if key[i]:
                k = list(key)
                k[i] -= 1
                d[tuple(k)] = key[i] * x
        return d

    def conj(self):
        return Poly((k, -v if k[5] else v) for k, v in self.items())

    def omega(self, order):
        assert all(k[-1] <= 1 for k in self)
        return Poly((k[:-1] + (0,), v) for k, v in self.items() if k[-1] == order)


def power(p, h):
    # Binomial in an A-adically small perturbation of 1.
    f = p - term()
    assert all(k[0] > 0 for k in f)
    out = z = term()
    for i in range(1, 12):
        z = z * f * (h - i + 1) / i
        if not z:
            break
        out += z
    return out


A, v, u, y, t, I, w = [term(*([0] * i + [1])) for i in range(7)]
r = term(j=-1)
s = y * y
H = power((1 - s * A * A) ** 2 + 4 * A * A, Q(1, 2))
K = A * A - 2 * v * A * H
L = H + v * A * (s - 4 - s * s * A * A + 2 * u)
B2 = 1 - (s + 2 * u) * K
B = power(B2, Q(1, 2))
delta = 1 + A * A * u * u
inv = power(delta, -1)
rate = L * u * u * inv
U = t * B


def dt(g, m):
    return u * u * B * ((u - 1) * g.diff(4) - t * g.diff(2)) - I * m * rate * g


def moment(m):
    # Ingoing static branch from the zero-mass radial operator. Incident
    # normalization at order a*omega from the outer solution at fixed incidence.
    R = power(1 - I * A * u, 2 + Q(m, 2)) * power(1 + I * A * u, 2 - Q(m, 2))
    c = A * v * w
    R = R * (1 + 2 * I * v * w * r / 3 + 5 * m * c / 9)

    def grad(g):
        return 4 * g - u * g.diff(2) - I * (v * w * r - m * A * u * inv) * g

    dR = grad(R)
    # Equatorial harmonics normalized relative to m=2.
    S = (3 - m) * (1 - 2 * m * c / 9)
    Sp = m * S + (3 - m) * 2 * c / 3
    sep = 4 - 10 * m * c / 3
    h = (c - m) * S - Sp
    g = (2 * (c - m) ** 2 - sep) * S + 2 * (m - c) * Sp
    P = delta + v * (U - A * H * u * u)
    T = (A - v * H) * u
    F = (
        r
        * r
        * (
            P * P * inv * inv * (g - 2 * I * A * u * h) * R
            - 2 * I * P * T * inv * h * (dR - 2 * R)
            - T * T * S * (grad(dR) - 3 * dR)
        )
        / 12
    )
    # Move the Fourier frequency onto the entire phased source.
    return F.omega(0) + I * dt(F.omega(1), m)


def mean(p):
    out = Poly()
    for (a, b, j, k, n, d, f), c in p.items():
        if d or n % 2:
            continue
        assert not f
        for (_, _, l, h, _, _, _), z in ((2 * u - u * u - s) ** (n // 2)).items():
            J = j + l
            assert J >= -2
            if J < 0:
                out += term(a, b, k=k + h + 2 * J + 1, c=c * z)
            else:
                for i in range(J // 2 + 1):
                    out += (
                        term(
                            a,
                            b,
                            k=k + h,
                            c=c * z * Q(comb(J, 2 * i) * comb(2 * i, i), 4**i),
                        )
                        * (1 - s) ** i
                    )
    return out


def projected():
    contraction = Poly()
    for m in (1, 2):
        F = moment(m)
        second = dt(dt(F, m), m)
        contraction += I * m * dt(second, m) * second.conj() / 64
    measure = r * r * power(B2, -Q(1, 2))
    bracket = mean(contraction * measure) * power(y**3 * mean(measure), -1)
    result = {}
    for spin in (7, 8, 9, 10):
        row = [Q(0)] * 23
        for (a, b, j, k, n, d, f), val in bracket.items():
            if (a, b) != (spin, spin % 2):
                continue
            assert j == n == d == f == 0
            for e in range(23):
                row[e] += val
                val *= Q(2 * e - k, 2 * e + 2)
        result[spin] = list(map(str, row))
    return result


def check_identities():
    checks = []
    for m in (1, 2):
        # Remove exp(-i m phi). Verify the integrated source without
        # using the expressions on the right to generate the flux.
        Y = r * power(delta, Q(1, 2))
        expected = (
            Y * Y
            if m == 2
            else 2 * I * A * Y + v * (2 * A * A * dt(Y, 1) / 3 - 4 * I * L * Y / 3)
        )
        residual = moment(m) - expected
        assert not residual, list(residual.items())[:3]
        R = (
            power(1 - I * A * u, 2 + Q(m, 2))
            * power(1 + I * A * u, 2 - Q(m, 2))
            * (1 + 2 * I * v * w * r / 3 + 5 * m * A * v * w / 9)
        )

        def d(F):
            return 4 * F - u * F.diff(2)

        K = v * w * r * delta - m * A * u
        lam = 4 - 10 * m * A * v * w / 3
        residual = (
            delta * (d(d(R)) - d(R))
            - 2 * d(R)
            + ((K * K + 4 * I * K) * inv - 8 * I * v * w * r - lam) * R
        )
        assert not residual, list(residual.items())[:3]
        checks.append({"m": m, "source_residual_terms": 0, "radial_residual_terms": 0})
    return checks
