#!/usr/bin/env python3
"""Recompute the numbers in the post from the tables next to this file. Needs numpy and scipy.

    python3 verify.py            print the numbers
    python3 verify.py --write    also rewrite misses.csv (the chart)

Lens model: singular isothermal ellipse centered on the galaxy, no external shear.
Five free numbers (Einstein radius, axis ratio, angle, source x and y), eight measured ones, so three left over.
A weak prior keeps the axis ratio near 0.8 +- 0.2. The miss is the rms over the eight coordinates.
Positions are in arcsec from the galaxy: x to the west, y to the north."""
import csv, sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
SIGMA = 0.012  # position error used to weigh the fit, arcsec


def rows(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def deflect(x, y, b, q, t):
    c, s = np.cos(t), np.sin(t)
    u, v = x * c + y * s, -x * s + y * c
    f = np.sqrt(max(1 - q * q, 1e-9))
    w = np.sqrt(q * q * u * u + v * v) + 1e-12
    k = b * np.sqrt(q) / f
    au, av = k * np.arctan(f * u / w), k * np.arctanh(np.clip(f * v / w, -0.999999, 0.999999))
    return au * c - av * s, au * s + av * c


def residuals(p, X, Y):
    """Image-plane misses (linearized with the magnification matrix) for the best source, plus the prior."""
    b, q, t = p[0], np.clip(p[1], 0.2, 0.999), p[2]
    h = 1e-4
    ax, ay = deflect(X, Y, b, q, t)
    ax1, ay1 = deflect(X + h, Y, b, q, t)
    ax2, ay2 = deflect(X, Y + h, b, q, t)
    J = np.array([[1 - (ax1 - ax) / h, -(ax2 - ax) / h], [-(ay1 - ay) / h, 1 - (ay2 - ay) / h]]).transpose(2, 0, 1)
    M = np.linalg.inv(J + 1e-6 * np.eye(2))
    W = np.einsum("nji,njk->nik", M, M)
    B = np.stack([X - ax, Y - ay], -1)
    src = np.linalg.solve(W.sum(0), np.einsum("nij,nj->i", W, B))
    r = np.einsum("nij,nj->ni", M, src - B) / SIGMA
    return np.r_[r.ravel(), (p[1] - 0.8) / 0.2], src


def fit(X, Y):
    best = None
    for t in np.arange(0, np.pi, np.pi / 4):
        for q in (0.6, 0.85):
            try:
                o = least_squares(lambda p: residuals(p, X, Y)[0], [np.hypot(X, Y).mean(), q, t], max_nfev=50)
            except Exception:
                continue
            if best is None or o.cost < best.cost:
                best = o
    r, src = residuals(best.x, X, Y)
    return float(np.sqrt((r[:8] ** 2).mean()) * SIGMA), best.x, src


def exact_miss(X, Y, p, src):
    """Same model, but solve the lens equation for each image instead of linearizing."""
    d = []
    for x, y in zip(X, Y):
        g = lambda v: np.array(v) - np.array(deflect(v[0], v[1], p[0], np.clip(p[1], 0.2, 0.999), p[2])) - src
        o = least_squares(g, [x, y])
        d += list(o.x - [x, y])
    return float(np.sqrt(np.mean(np.square(d))))


def group(name, key):
    g = {}
    for r in rows(name):
        g.setdefault(r[key], []).append((float(r["x_west_arcsec"]), float(r["y_north_arcsec"])))
    return {k: np.array(v) for k, v in g.items()}


def masses():
    """Speed of stars and mass inside the ring that a lens would need. Flat universe, H0 = 70, matter 0.3."""
    c = 299792.458
    chi = lambda z: c / 70 * quad(lambda x: 1 / np.sqrt(0.3 * (1 + x) ** 3 + 0.7), 0, z)[0]
    print("If the source is at redshift 2: sigma (km/s) and mass inside the ring (solar masses)")
    for r in rows("candidates.csv"):
        zl, t = float(r["photo_z"]), float(r["ring_radius_arcsec"]) / 206265
        a, b = chi(zl), chi(2)
        dl, ds, dls = a / (1 + zl), b / 3, (b - a) / 3
        print(f"  {r['candidate']:5s} {c * np.sqrt(t / (4 * np.pi) * ds / dls):.0f}  {c ** 2 / (4 * 4.30091e-9) * t ** 2 * dl * ds / dls:.1e}")


def main():
    out = []
    print("Candidates: ring radius, miss, miss/ring, axis ratio, angle (degrees from west to north), miss without linearizing")
    for k, P in group("image_positions.csv", "candidate").items():
        m, p, src = fit(P[:, 0], P[:, 1])
        ring = p[0]
        print(f"  {k:5s} {ring:.2f}  {m:.3f}  {100 * m / np.hypot(*P.T).mean():.1f}%  {p[1]:.2f}  {np.degrees(p[2]) % 180:.0f}   {exact_miss(P[:, 0], P[:, 1], p, src):.3f}")
        out.append(("N71" if k == "N71" else "N147, N55 and N45", k, ring, 100 * m / np.hypot(*P.T).mean()))
    f = []
    for k, P in group("proven_lenses_castles.csv", "lens").items():
        m, p, _ = fit(P[:, 0], P[:, 1])
        f.append(100 * m / np.hypot(*P.T).mean())
        out.append(("Proven lenses (Hubble)", k, p[0], f[-1]))
    print(f"Proven lenses: {len(f)}, miss/ring from {min(f):.1f}% to {max(f):.0f}%, median {np.median(f):.1f}%")
    masses()
    n = {}
    for r in rows("review_counts.csv"):
        a = n.setdefault(r["kind"], [0, 0])
        a[0] += int(r["pictures"])
        a[1] += int(r["graded_possible_or_strong"])
    for k, (a, b) in n.items():
        print(f"Review, {k}: {b} of {a} graded possible or strong")
    if "--write" in sys.argv:
        with open(HERE / "misses.csv", "w", newline="") as h:
            w = csv.writer(h)
            w.writerow(["group", "name", "ring_radius_arcsec", "miss_percent_of_ring"])
            w.writerows([(a, b, round(c, 3), round(d, 2)) for a, b, c, d in out])


if __name__ == "__main__":
    main()
