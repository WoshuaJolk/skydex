#!/usr/bin/env python3
"""TY Puppis, Gaia DR4 5620104860188835200: does the pair move the way a third star with a 3.62-year orbit requires?

Needs numpy; no network; a few seconds. Reads gaia_visits.csv (one mean position per Gaia DR4 visit) and
eclipse_shifts.csv (yearly eclipse shifts, minutes, against the published formula without its cycle).
"""
import csv, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
P, A_AU, PLX = 3.62 * 365.25, 1.25, 4.52883       # published cycle and orbit of the pair (arXiv:1807.00478); Gaia DR4 parallax
t, psi, plx, y, sig = np.loadtxt(os.path.join(HERE, "gaia_visits.csv"), delimiter=",", skiprows=1).T
s, c, w = np.sin(psi), np.cos(psi), 1 / sig
yr = (t - t.mean()) / 365.25
Q = np.linalg.qr(np.column_stack([s, c, yr * s, yr * c, plx]) * w[:, None])[0]
clean = lambda M: M - Q @ (Q.T @ M)


def fit(z, period):
    """chi2 without and with a circular orbit, and the size of that orbit (mas)."""
    X, Y = np.cos(2 * np.pi * t / period), np.sin(2 * np.pi * t / period)
    B = np.column_stack([X * c, X * s, Y * c, Y * s]); r = clean(z * w); D = clean(B * w[:, None])
    q = np.linalg.lstsq(D, r, rcond=None)[0]; a, b, f, g = q
    u, v = q @ q / 2, a * g - b * f
    return r @ r, float(((r - D @ q) ** 2).sum()), math.sqrt(u + math.sqrt(max(u * u - v * v, 0))), B


def orbit(size, rng, edge_on=None):
    i = math.acos(rng.uniform(-1, 1)) if edge_on is None else edge_on
    O, o = rng.uniform(0, 2 * np.pi, 2); C, S = math.cos, math.sin
    return size * np.array([C(o) * C(O) - S(o) * S(O) * C(i), C(o) * S(O) + S(o) * C(O) * C(i),
                            -S(o) * C(O) - C(o) * S(O) * C(i), -S(o) * S(O) + C(o) * C(O) * C(i)])


none, with_, size, B = fit(y, P)
need = A_AU * PLX
print(f"{len(t)} visits over {np.ptp(t) / 365.25:.2f} years; chi2 {none:.1f} without an orbit, {with_:.1f} with one of 3.62 years (4 more numbers)")
print(f"orbit found {size:.3f} mas; orbit required {need:.2f} mas (edge-on; larger for any other tilt)")
model = y * w - clean(y * w); rng = np.random.default_rng(7)
noise = [fit(model / w + rng.normal(0, sig), P)[2] for _ in range(2000)]
print(f"chance alone gives {np.median(noise):.3f} mas; {np.quantile(noise, 0.9973):.3f} mas in 1 of 370 copies")
test = [fit(y + B @ orbit(need, rng), P) for _ in range(500)]
print(f"required orbit added 500 times with random directions: chi2 without an orbit at least {min(r[0] for r in test):.0f}; size found at least {min(r[2] for r in test):.2f} mas")
for m in (0.03, 0.04, 0.05, 0.06):
    r = np.array([fit(model / w + rng.normal(0, sig) + B @ orbit(m, rng), P)[2] for _ in range(1000)])
    print(f"   an orbit of {m:.2f} mas would look as small as ours in {np.mean(r <= size):.1%} of copies")
L12, M12, M3 = 17.974, 1.953, 1.117
print(f"light that would hide the motion: {L12 * M3 / M12:.1f} Suns, {M3 / (M3 + M12):.0%} of the total")

rows = list(csv.DictReader(open(os.path.join(HERE, "eclipse_shifts.csv"))))
col = lambda k, rr=rows: np.array([float(r[k]) for r in rr])
rms = lambda z: math.sqrt(np.mean(z ** 2))
x = (col("t_mid_bjd") - 2455197.5) / 3652.5; d = col("shift_min"); q = np.polyfit(x, d, 2)
print(f"\n{len(rows)} eclipse shifts, 2001 to 2026; scatter about the published cycle {rms(d - col('pred_full_printed_min')):.1f} min "
      f"({rms(d - col('pred_full_minus_min')):.1f} with the sign that fits the paper's own table), about a parabola fitted here {rms(d - np.polyval(q, x)):.1f} min")
left = [rms(z - np.polyval(np.polyfit(x, z, 2), x)) for z in (d, d - col("pred_full_printed_min"), d - col("pred_full_minus_min"))]
print(f"parabola fitted here in every case: scatter {left[0]:.1f} min without the cycle, {left[1]:.1f} with the published cycle, {left[2]:.1f} with its other sign")
W = 2 * np.pi * col("t_mid_bjd") / P; M = np.column_stack([x * 0 + 1, x, x ** 2, np.cos(W), np.sin(W)]); k = np.linalg.lstsq(M, d, rcond=None)[0]
print(f"cycle of 3.62 years left on top of the parabola: {math.hypot(k[3], k[4]):.1f} min; published 10.4 min")
