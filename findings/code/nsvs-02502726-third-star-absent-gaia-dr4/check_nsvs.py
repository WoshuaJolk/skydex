#!/usr/bin/env python3
"""NSVS 02502726, Gaia DR4 1030389974598928768: does the pair move the way a third star with a 2.51-year orbit requires?

Needs numpy; no network; a few seconds. Reads gaia_visits.csv (one mean position per Gaia DR4 visit).
"""
import math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
P, eP, A_AU, eA = 2.510 * 365.25, 0.062 * 365.25, 0.194, 0.027    # published cycle and orbit of the pair (arXiv:1211.1105)
PLX, BIAS = 4.33104, -0.06255                                     # Gaia DR4 parallax and its listed bias, mas
t, psi, plx, y, sig = np.loadtxt(os.path.join(HERE, "gaia_visits.csv"), delimiter=",", skiprows=1).T
s, c = np.sin(psi), np.cos(psi)
yr = (t - t.mean()) / 365.25
FIVE = np.column_stack([s, c, yr * s, yr * c, plx])


def setup(extra):
    global w, Q
    w = 1 / np.hypot(sig, extra); Q = np.linalg.qr(FIVE * w[:, None])[0]


clean = lambda M: M - Q @ (Q.T @ M)


def waves(period):
    X, Y = np.cos(2 * np.pi * t / period), np.sin(2 * np.pi * t / period)
    return np.column_stack([X * c, X * s, Y * c, Y * s])


def fit(z, period):
    """chi2 without and with a circular orbit, and the size of that orbit (mas)."""
    r = clean(z * w); D = clean(waves(period) * w[:, None])
    q = np.linalg.lstsq(D, r, rcond=None)[0]; a, b, f, g = q
    u, v = q @ q / 2, a * g - b * f
    return r @ r, float(((r - D @ q) ** 2).sum()), math.sqrt(u + math.sqrt(max(u * u - v * v, 0)))


def orbit(size, rng):
    i = math.acos(rng.uniform(-1, 1)); O, o = rng.uniform(0, 2 * np.pi, 2); C, S = math.cos, math.sin
    return size * np.array([C(o) * C(O) - S(o) * S(O) * C(i), C(o) * S(O) + S(o) * C(O) * C(i),
                            -S(o) * C(O) - C(o) * S(O) * C(i), -S(o) * S(O) + C(o) * C(O) * C(i)])


setup(0.0); n = len(t); extra = 0.0
while fit(y, P)[0] > n - 5:                       # extra error that explains the scatter without any orbit
    extra += 0.0005; setup(extra)
setup(0.0); none, with_, size = fit(y, P)
need, least = A_AU * PLX, (A_AU - eA) * PLX
print(f"{n} visits over {np.ptp(t) / 365.25:.2f} years; chi2 {none:.1f} without an orbit ({n - 5} degrees of freedom), {with_:.1f} with one of 2.51 years (4 more numbers)")
print(f"orbit found {size:.3f} mas; orbit required {need:.2f} mas ({A_AU * (PLX - BIAS):.2f} with the corrected parallax; {least:.2f} at the lower edge of the published error); edge-on, larger for any other tilt")
print("orbit found for periods across the published error:", ", ".join(f"{p / 365.25:.2f} yr {fit(y, p)[2]:.3f}" for p in (P - 2 * eP, P - eP, P + eP, P + 2 * eP)))
setup(extra); size_x = fit(y, P)[2]; rng = np.random.default_rng(7)
model = y - clean(y * w) / w; err = 1 / w; B = waves(P)
noise = [fit(model + rng.normal(0, err), P)[2] for _ in range(2000)]
print(f"with an extra error of {extra:.3f} mas the orbit found is {size_x:.3f} mas; chance alone gives {np.median(noise):.3f}, and {np.quantile(noise, 0.9973):.3f} in 1 of 370 copies")
for m in (0.03, 0.05, 0.07):
    r = np.array([fit(model + rng.normal(0, err) + B @ orbit(m, rng), P)[2] for _ in range(1000)])
    print(f"   an orbit of {m:.2f} mas would look as small as ours in {np.mean(r <= size_x):.1%} of copies")
for m in (need, least):
    r = [fit(y + B @ orbit(m, rng), P) for _ in range(500)]
    print(f"required orbit of {m:.2f} mas added 500 times with random directions: chi2 without an orbit at least {min(x[0] for x in r):.0f}; size found at least {min(x[2] for x in r):.2f} mas")
M12, M3 = 0.689 + 0.341, 0.115
print(f"light that would hide the motion: {M3 / (M3 + M12):.0%} of the total; the paper gives the third star 0.5%")
size_687 = fit(y, 6.87 * 365.25)[2]
need_687 = (4.1e-5 * 6.87 ** 2) ** (1 / 3) * PLX
r = np.array([fit(model + rng.normal(0, err) + waves(6.87 * 365.25) @ orbit(need_687, rng), 6.87 * 365.25)[2] for _ in range(1000)])
print(f"other published orbit, 6.87 years: required {need_687:.2f} mas, found {size_687:.3f}; as small as ours in {np.mean(r <= size_687):.1%} of copies with that orbit added")
