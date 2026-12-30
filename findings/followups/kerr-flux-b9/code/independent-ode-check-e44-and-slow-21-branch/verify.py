"""Replay the projected calculation and refit saved odd spin differences (Python 3.10+).

The pair tables contain F(t) - F(-t) modulo each prime, before division
by 2q. L and E label angular momentum and energy. The number following
the letter is the power of v. Muted columns suppress positive powers of
v in the slow frequency log. The wider grid is summarized in fields.csv.
"""

import csv
import sys
from fractions import Fraction as Q
from math import isqrt, prod
from pathlib import Path
from random import Random

sys.dont_write_bytecode = True
if not __debug__:
    raise SystemExit("Run without -O so that every check is active.")
import projection

HERE = Path(__file__).resolve().parent
OLD = (999999937, 909999997, 809999989)
B = (890000021, 890000081, 890000093, 890000113)
C = (890000117, 890000129, 890000141)
SECTORS = [
    "ordinary",
    "slow21",
    "slow22",
    "higher",
    "axis",
    "muted21",
    "muted22",
    "mutedHigher",
]


def rows(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def series(a, count):
    # Coefficients of (1-x)^a.
    out = [Q(1)]
    for i in range(1, count):
        out.append(out[-1] * (i - 1 - a) / i)
    return out


def mul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def candidate():
    # Youssef, Eqs. (2) and (3), in increasing powers of x = e^2.
    a = "-45115/48 -162765/32 -887113/256 -83933/192 569857/4096 134193/4096 -15/1024"
    b = "45115/48 34535/16 82303/128 37851/512 18573/2048"
    out = mul(list(map(Q, b.split())), series(Q(3, 2), 23))
    for j, x in enumerate(a.split()):
        out[j] += Q(x)
    return out[:23]


def direct():
    for m in range(3):
        for h in (0, 1, -1, 2):
            first, second = projection.resonance(m, h)
            assert (first, second) == (0, Q(214, 105))
    assert -2 * second == Q(-428, 105) and -8 * second == Q(-1712, 105)
    assert projection.resonance(2, 1, 1)[1] == Q(47, 21)
    assert len(projection.check_identities()) == 2
    result = projection.projected()
    for i, row in zip(range(11), rows("controls"), strict=True):
        assert int(row["e_power"]) == 2 * i
        for k in range(7, 11):
            assert result[k][i] == row[f"B{k}"], (k, i)
    print(
        "PASS 12 radial tests, injected 47/21, both source identities, 44/44 controls"
    )
    return list(map(Q, result[9]))


def mod(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def height(primes):
    return isqrt(prod(primes) // 2)


def recover(values):
    # Incremental Chinese remainder theorem followed by rational reconstruction.
    r, M = 0, 1
    for p, v in zip(B, values, strict=True):
        r += M * ((v - r) * pow(M, -1, p) % p)
        M *= p
    a, b, u, w = M, r, 0, 1
    while b > height(B):
        quotient, rem = divmod(a, b)
        a, b, u, w = b, rem, w, u - quotient * w
    assert 0 < abs(w) <= height(B)
    x = Q(b, w)
    assert [mod(x, p) for p in B] == values
    return x


def spin(t, p):
    inv = pow(1 + t * t, -1, p)
    return 2 * t * inv % p, (t * t - 1) * inv % p


def fit(p, ts, values, k, pad):
    # Interpolate the odd part times kappa^pad / q by Newton differences.
    n = k + pad
    x, y = [], []
    for t, v in zip(ts, values, strict=True):
        q, h = spin(t, p)
        x.append(h)
        y.append(v * pow(h, pad, p) * pow(2 * q, -1, p) % p)
    assert len(set(x)) == len(x) > n and k % 2 == 1
    co = y[:n]
    for step in range(1, n):
        for i in range(n - 1, step - 1, -1):
            co[i] = (co[i] - co[i - 1]) * pow(x[i] - x[i - step], -1, p) % p
    bad = 0
    for z, want in zip(x[n:], y[n:]):
        val = co[-1]
        for i in reversed(range(n - 1)):
            val = (val * (z - x[i]) + co[i]) % p
        bad += val != want
    return (-1) ** (k // 2) * co[-1] % p, bad


def grid(name, primes, ts, keys):
    data = rows(name)
    assert [(int(r["prime"]), int(r["t"])) for r in data] == [
        (p, t) for p in primes for t in ts
    ]
    for p in primes:
        part = [r for r in data if int(r["prime"]) == p]
        assert all(set(r) == {"prime", "t", *keys} for r in part)
        columns = {key: [int(r[key]) for r in part] for key in keys}
        assert all(0 <= v < p for col in columns.values() for v in col)
        yield p, columns


def b9(projected):
    ts = range(201, 221)
    keys = [f"e{2 * i}" for i in range(23)]
    residues = [[] for _ in keys]
    held = rejected = 0
    for p, cols in grid("b9_pairs", B, ts, keys):
        for i, key in enumerate(keys):
            v, bad = fit(p, ts, cols[key], 9, 4)
            assert bad == 0 and fit(p, ts, cols[key], 9, 6) == (v, 0)
            held += (len(ts) - 13) + (len(ts) - 15)
            residues[i].append(v)
        damaged = cols["e44"].copy()
        damaged[0] = (damaged[0] + 1) % p
        wrong, bad = fit(p, ts, damaged, 9, 6)
        assert wrong != residues[-1][-1] and bad == 5
        rejected += bad
    assert (held, rejected) == (1104, 20)
    assert (height(OLD), height(B)) == (19197655340206, 560099378293923084)
    values = [recover(r) for r in residues]
    assert values == projected == candidate()
    for i, (val, row) in enumerate(zip(values, rows("b9"), strict=True)):
        h = max(abs(val.numerator), val.denominator)
        assert list(row.values()) == list(
            map(str, [2 * i, val, h, height(OLD), height(B)])
        )
        assert (h > height(OLD)) == (i == 22) and h <= height(B)
    assert min(values[-1].numerator, values[-1].denominator) > height(OLD)
    print(
        "PASS 23/23 B9 coefficients, 1104/1104 withheld, 20/20 damaged comparisons rejected"
    )
    print("Symmetric bounds", height(OLD), height(B))
    for i in (11, 21, 22):
        print(f"e^{2 * i} = {values[i]}")


def slow(m, energy, k):
    # Compute log P from the alternating expansion in P-1.
    P = [1, Q(-4, 3), Q(1, 2)]
    power = [1]
    log = [Q(0)] * (k + 1)
    for j in range(1, k + 1):
        power = mul(power, [0, *P[1:]])[: k + 1]
        for i, v in enumerate(power):
            log[i] += v * Q((-1) ** (j + 1), j)
    n = 7 + energy
    source = [Q(-4, 3), 2] if m == 1 else [1]
    pref = Q(-428, 105) * (1 if energy else m) * (3 * m) ** n / 64
    pref *= (Q(-3, 2) if m == 1 else Q(5, 2)) ** 2
    wave = mul(source, source)
    for _ in range(n):
        wave = mul(wave, P)
    alpha = Q(3 * n - 3 - 4 * m, 2)
    return pref * mul(wave, log)[k], [0] * m + series(alpha, 6 - m)


def audit_counts():
    # Count held-out scalar comparisons in the original full grid, both parities.
    def count(k, width):
        return (
            sum(48 - (1 + b + 2 * (k // 2)) for b in [12, 14]) * width if k >= 0 else 0
        )

    total = count(23, 2 * 6)
    for j in range(46):
        for offset, width in [(20, 8 * 6), (22, 8 * 6), (22, 8)]:
            cap = max(j // 2, j - offset)
            total += count(cap, width) + count(cap - 1, width)
    assert total == 442624
    doubled = {p: 0 for p in C}
    for (p, t), row in zip(
        [(p, t) for p in C for t in [-301, 301]], rows("cutoffs"), strict=True
    ):
        assert (int(row["prime"]), int(row["t"])) == (p, t)
        assert int(row["entries"]) == 8 * 2 * 46 * 6
        doubled[p] += int(row["entries"])
        assert row["standard_sha256"] == row["doubled_sha256"]
        assert len(bytes.fromhex(row["standard_sha256"])) == 32
    assert sum(doubled.values()) == 26496 and len(C) * total == 1327872
    for p, row in zip(C, rows("fields"), strict=True):
        rng = Random(0xD15030000 + p)
        atoms = [rng.randrange(p) for _ in range(104)]
        correlated = (3 + 35) - (2 + 35) - 1
        shift = (atoms[103] - atoms[102] - 1) % p
        assert shift and list(map(int, row.values())) == [
            p,
            48,
            total,
            doubled[p],
            0,
            correlated,
            shift,
        ]
        yield shift


def sectors():
    expected = {}
    for (flux, k, j, m), row in zip(
        [("L", 21, 41, 2), ("E", 23, 45, 2), ("L", 23, 45, 1)],
        rows("weights"),
        strict=True,
    ):
        factor, weights = slow(m, flux == "E", k)
        assert list(row.values()) == list(map(str, [flux, k, j, m, factor, *weights]))
        expected[flux + str(j)] = (k, "slow2" + str(m), [factor * w for w in weights])
        print(flux, k, j, "multiplier", factor, "weights", *weights[m:])
    # L45 has a tighter bound only at e^2 or within the slow 21 sector.
    keys = {
        f"{name}_{s}_e{2 * i}": (k, v[i] if s == active else Q(0))
        for name, (k, active, v) in expected.items()
        for s in SECTORS
        for i in range(6)
        if name != "L45" or i == 1 or s in ("slow21", "muted21")
    }
    ts = range(301, 349)
    replayed = 0
    for (p, cols), shift in zip(
        grid("sector_pairs", C, ts, keys), audit_counts(), strict=True
    ):
        for name, (k, exact) in keys.items():
            for pad in [12, 14]:
                replayed += len(ts) - (k + pad)
                assert fit(p, ts, cols[name], k, pad) == (mod(exact, p), 0), (
                    p,
                    name,
                    pad,
                )
        # A degree-compatible error can pass interpolation. Check the shift itself.
        damaged = [
            (v + 2 * shift * pow(spin(t, p)[0], 21, p)) % p
            for t, v in zip(ts, cols["L41_ordinary_e4"])
        ]
        assert fit(p, ts, damaged, 21, 14) == (shift, 0)
    assert replayed == 8784
    print("PASS 8784 target holdouts, muted and energy zeros, 3/3 random shifts")
    print(
        "PASS full-run count and digest checks only: 1327872 withheld, 0/26496 changed"
    )


if __name__ == "__main__":
    # Companion arithmetic only. P(0) + Q(0) for the horizon angular bracket.
    assert Q(-1324040101, 2328480) + Q(5738353, 10080) == Q(759721, 1164240)
    b9(direct())
    sectors()
    print("PASS all checks")
