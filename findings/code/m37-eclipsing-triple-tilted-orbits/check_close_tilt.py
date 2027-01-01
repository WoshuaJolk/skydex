#!/usr/bin/env python3
"""Tilt of the close (2.398 d) orbit of Gaia DR4 3451181560082149376 (M37), from its eclipses.

Needs numpy; reads folded_eclipses.csv next to it (ZTF g and r, Gaia G; phase, magnitude, error).
Two round, limb-darkened stars on a circular orbit. For each trial tilt the two radii and the phase
zero are fitted; the light of each star and of a third one follows from a linear fit per band. About 20 s.
"""
import csv, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DARK = {"zg": (0.55, 0.75), "zr": (0.42, 0.62), "G": (0.45, 0.65)}   # limb darkening: bright star, small star
rows = list(csv.DictReader(open(os.path.join(HERE, "folded_eclipses.csv"), encoding="utf-8")))
DATA = {}
for b in DARK:
    ph, m, e = np.array([[float(r[k]) for k in ("phase", "mag", "err")] for r in rows if r["band"] == b]).T
    f = 10 ** (-0.4 * (m - np.median(m)))
    DATA[b] = ph, f, f * e / 1.0857
N = sum(len(v[0]) for v in DATA.values())
EDGE = np.linspace(0, 1, 41); R = (EDGE[1:] + EDGE[:-1]) / 2; DR = EDGE[1] - EDGE[0]; MU = np.sqrt(1 - R * R)


def hidden(z, p, u):
    """part of a star's light hidden by a dark disk of radius p at distance z (star radius = 1)"""
    out = np.zeros_like(z); k = z < 1 + p
    if k.any():
        x = np.maximum(z[k], 1e-9)[:, None]
        half = np.arccos(np.clip((R * R + x * x - p * p) / (2 * R * x), -1, 1))
        out[k] = (2 * half * R * DR * (1 - u * (1 - MU))).sum(1) / (math.pi * (1 - u / 3))
    return out


def chi2(p, tilt):
    r1, ratio, zero = p
    if not (0.05 < r1 < 0.4 and 0.15 < ratio < 0.95 and abs(zero) < 0.02):
        return 1e18
    tot, ci = 0.0, math.cos(math.radians(tilt))
    for b, (ph, f, s) in DATA.items():
        a = 2 * np.pi * (ph - zero); d = np.sqrt(np.sin(a) ** 2 + (np.cos(a) * ci) ** 2); front = np.cos(a) > 0
        h1 = np.where(front, hidden(d / r1, ratio, DARK[b][0]), 0)
        h2 = np.where(front, 0, hidden(d / (r1 * ratio), 1 / ratio, DARK[b][1]))
        D = np.column_stack([np.ones_like(f), -h1, -h2]) / s[:, None]
        q = np.linalg.lstsq(D, f / s, rcond=None)[0]
        if q[1] + q[2] > q[0]:                      # no negative light from a third star
            D = np.column_stack([1 - h2, h2 - h1]) / s[:, None]
            q = np.linalg.lstsq(D, f / s, rcond=None)[0]
        tot += float(((f / s - D @ q) ** 2).sum())
    return tot


def simplex(f, x0, step, it=250):
    S = [np.array(x0, float)] + [np.array(x0, float) + np.eye(len(x0))[k] * step[k] for k in range(len(x0))]
    V = [f(x) for x in S]
    for _ in range(it):
        o = np.argsort(V); S = [S[k] for k in o]; V = [V[k] for k in o]
        if V[-1] - V[0] < 1e-3:
            break
        m = np.mean(S[:-1], axis=0); r = 2 * m - S[-1]; fr = f(r)
        if fr < V[0]:
            x = 3 * m - 2 * S[-1]; fx = f(x)
            S[-1], V[-1] = (x, fx) if fx < fr else (r, fr)
        elif fr < V[-2]:
            S[-1], V[-1] = r, fr
        else:
            x = (m + S[-1]) / 2; fx = f(x)
            if fx < V[-1]:
                S[-1], V[-1] = x, fx
            else:
                S = [S[0]] + [(a + S[0]) / 2 for a in S[1:]]; V = [V[0]] + [f(a) for a in S[1:]]
    k = int(np.argmin(V)); return S[k], V[k]


def limit(verbose=False):
    grid = (90, 89, 88, 87, 86.5, 86, 85.5, 85, 84.5, 84, 83, 82, 80)
    res = [min((simplex(lambda p: chi2(p, i), s, (0.01, 0.04, 0.001)) for s in ((0.18, 0.43, 0), (0.19, 0.6, 0))), key=lambda z: z[1]) for i in grid]
    j = int(np.argmin([v for _, v in res])); best = res[j][1]; scale = best / (N - 13)
    rise = [(v - best) / scale for _, v in res]
    if verbose:
        print(f"{N} points; best tilt {grid[j]} deg, bright star radius {res[j][0][0]:.4f} of the separation, radius ratio {res[j][0][1]:.3f}, chi2 {best:.0f}")
        print("tilt, scaled chi2 above best:", ", ".join(f"{i}: {x:.1f}" for i, x in zip(grid, rise)))
    for k in range(j, len(grid) - 1):
        if rise[k] <= 9 < rise[k + 1]:
            return grid[k] + (9 - rise[k]) * (grid[k + 1] - grid[k]) / (rise[k + 1] - rise[k])


if __name__ == "__main__":
    print(f"3-sigma lower limit on the close tilt: {limit(True):.2f} deg")
    free = simplex(lambda p: chi2(p, 88), (0.18, 0.43, 0), (0.01, 0.04, 0.001))[1]
    gaia = min(simplex(lambda p: chi2(p, 75.75), (r, k, 0), (0.02, 0.05, 0.001))[1] for r in (0.18, 0.25, 0.3) for k in (0.3, 0.6, 0.9))
    print(f"at 75.75 deg, the tilt in Gaia DR4's automatic eclipse table, scaled chi2 is {(gaia - free) / (free / (N - 13)):.0f} above the best")
