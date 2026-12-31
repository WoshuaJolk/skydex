#!/usr/bin/env python3
"""Lens or no lens? Fits the whole picture of each candidate (arcs_<name>.csv: the Roman image with the smooth galaxy light subtracted).

    python3 picture_fit.py              all four
    python3 picture_fit.py N71 10       one candidate, plus 10 scrambled controls

Lens: singular isothermal ellipse plus weak outside shear (prior 0.05), with the hidden source as free pixels on a 17 x 17 grid.
No lens: the same free pixels spread over the picture itself. Turned: the best lens turned by 90 degrees.
Both use a smoothness penalty set by the Bayesian evidence (Warren & Dye 2003; Suyu et al. 2006). ln E below is that evidence.
The noise is raised until the no-lens fit has chi-square 1 per pixel, which makes the comparison cautious.
The evidence does not charge the lens for its 7 tuned numbers; the scrambled controls show what that is worth.
Scrambled control: the picture is cut into 4 sectors, one per image, and each sector is moved to a random angle.
Every second pixel is used (0.11 arcsec, the camera's own pixel). Needs numpy and scipy."""
import csv, sys
from pathlib import Path
import numpy as np
import scipy.linalg as sl
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.optimize import minimize
import verify as V

HERE, PX, G = Path(__file__).resolve().parent, 0.055, 17
FWHM = {"N45": 0.19}  # F146; the others are F158, 0.16 arcsec
E = np.eye(G)
D1 = np.diff(E, axis=0)
RR = np.kron(E, D1.T @ D1) + np.kron(D1.T @ D1, E) + 1e-2 * np.eye(G * G)
LR = np.linalg.slogdet(RR)[1]


def load(name):
    a = np.array([[float(v) for v in r] for r in list(csv.reader(open(HERE / f"arcs_{name}.csv")))[1:]])
    n = int(round(len(a) ** 0.5))
    return [a[:, i].reshape(n, n) for i in range(5)]


class Fit:
    def __init__(s, name, x, y, d, sig, used):
        s.x, s.y, s.d, s.sig, s.n = x, y, d, sig, len(x)
        s.w = used > 0
        W = np.zeros_like(s.w)
        W[::2, ::2] = True
        s.W, s.ps = W & s.w, FWHM.get(name, 0.16) / 2.355 / PX
        s.lam, s.rmax = None, np.abs(np.r_[x[s.w], y[s.w]]).max()

    def grid(s, bx, by, r):
        n, step, A = s.n, 2 * r / (G - 1), np.zeros((s.n * s.n, G * G))
        fx, fy = (bx + r) / step, (by + r) / step
        ix, iy = np.floor(fx).astype(int), np.floor(fy).astype(int)
        tx, ty = fx - ix, fy - iy
        for a, b, c in ((0, 0, (1 - tx) * (1 - ty)), (1, 0, tx * (1 - ty)), (0, 1, (1 - tx) * ty), (1, 1, tx * ty)):
            i, j = ix + a, iy + b
            ok = ((i >= 0) & (i < G) & (j >= 0) & (j < G)).ravel()
            A[np.flatnonzero(ok), (j * G + i).ravel()[ok]] += c.ravel()[ok]
        return gaussian_filter(A.reshape(n, n, G * G), (s.ps, s.ps, 0), truncate=3)

    def design(s, v):
        if v is None:
            return s.grid(s.x, s.y, s.rmax)
        ax, ay = V.deflect(s.x, s.y, v[0], np.clip(v[1], 0.3, 0.99), v[2])
        ax, ay = ax + v[3] * s.x + v[4] * s.y, ay + v[4] * s.x - v[3] * s.y
        return s.grid(s.x - ax - v[5], s.y - ay - v[6], 0.45 * s.b0)

    def ev(s, v, scan=False):
        A = s.design(v)
        F, D = (A / s.sig[..., None])[s.W], (s.d / s.sig)[s.W]
        H, b, best = F.T @ F, F.T @ D, None
        for l in np.logspace(-3, 4, 8) if scan or s.lam is None else [s.lam]:
            c = sl.cho_factor(H + l * RR)
            k = sl.cho_solve(c, b)
            r = D - F @ k
            e = -0.5 * (r @ r + l * k @ RR @ k) - np.log(np.diag(c[0])).sum() + 0.5 * (G * G * np.log(l) + LR)
            if best is None or e > best[0]:
                best = (e, l, r @ r / D.size, A @ k)
        return best

    def run(s, P, maxfev=110):
        pri = lambda v: -0.5 * (((v[1] - 0.8) / 0.2) ** 2 + (v[3] / 0.05) ** 2 + (v[4] / 0.05) ** 2)
        s.b0 = np.hypot(*P.T).mean()
        c = s.ev(None, True)[2]
        s.sig = s.sig * np.sqrt(max(c, 1))
        _, p, src = V.fit(P[:, 0], P[:, 1])
        v0 = np.r_[p[0], np.clip(p[1], 0.35, 0.95), p[2], 0, 0, src]
        s.lam = s.ev(v0, True)[1]
        st = np.vstack([v0] + [v0 + np.eye(7)[i] * h for i, h in enumerate((0.05, 0.08, 0.15, 0.03, 0.03, 0.04, 0.04))])
        v = minimize(lambda v: -(s.ev(v)[0] + pri(v)), v0, method="Nelder-Mead", options=dict(maxfev=maxfev, initial_simplex=st)).x
        L, N = s.ev(v, True), s.ev(None, True)
        u = v.copy()
        u[2] += np.pi / 2
        T = s.ev(u, True)
        return v, L, N, L[0] + pri(v) - N[0], T[0] + pri(u) - N[0]


def scramble(P, x, y, d, sig, used, rng):
    """Move the sector around each image to a random new angle, keeping its radius and its pixels."""
    t = np.degrees(np.arctan2(P[:, 1], P[:, 0]))
    while True:
        new = np.sort(rng.uniform(0, 360, 4))
        gap = np.diff(np.r_[new, new[0] + 360])
        if gap.min() > 25 and gap.max() < 200:
            break
    new = rng.permutation(new)
    an, r = np.degrees(np.arctan2(y, x)), np.hypot(x, y)
    near = np.argmin([np.abs((an - a + 180) % 360 - 180) for a in new], axis=0)
    src = np.radians(an - new[near] + t[near])
    c = (len(x) - 1) / 2
    x0, y0 = x[0, 0], y[0, 0]
    at = [(r * np.sin(src) - y0) / PX, (r * np.cos(src) - x0) / PX]
    R, a = np.hypot(*P.T), np.radians(new)
    return np.stack([R * np.cos(a), R * np.sin(a)], 1), map_coordinates(d, at, order=1, mode="nearest"), map_coordinates(sig, at, order=1, mode="nearest")


def main():
    pos = V.group("image_positions.csv", "candidate")
    names = [a for a in sys.argv[1:] if a in pos] or list(pos)
    nc = next((int(a) for a in sys.argv[1:] if a.isdigit()), 0)
    for k in names:
        x, y, d, sig, used = load(k)
        v, L, N, dl, dt = Fit(k, x, y, d, sig, used).run(pos[k])
        print(f"{k}: ln E lens - no lens {dl:+.0f}, turned lens - no lens {dt:+.0f}; ring {v[0]:.2f}, mass axis ratio {np.clip(v[1], 0.3, 0.99):.2f}, angle {np.degrees(v[2]) % 180:.0f}, shear {np.hypot(v[3], v[4]):.2f}, chi2/pixel {L[2]:.2f} (no lens {N[2]:.2f})", flush=True)
        rng, S = np.random.default_rng(5), []
        for _ in range(nc):
            P, d2, s2 = scramble(pos[k], x, y, d, sig, used, rng)
            S.append(Fit(k, x, y, d2, s2, used).run(P, 80)[3])
        if S:
            print(f"{k}: scrambled controls {' '.join(f'{a:+.0f}' for a in sorted(S))}; {sum(a >= dl for a in S)} of {len(S)} as good", flush=True)


if __name__ == "__main__":
    main()
