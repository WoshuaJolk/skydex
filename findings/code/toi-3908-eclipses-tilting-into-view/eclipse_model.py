"""TOI-3908: which geometry gives the TESS dips? Two alike small stars eclipse each other; only their tilt changes from season to season.
Fits the TESS light of all seasons together, for a true period of one or two dip intervals, and carries the tilt forward. Needs numpy, scipy."""
import math, os, sys
import numpy as np
from scipy.optimize import least_squares
from fit_dips import table

DIP, SUN = 1.4680789, 4.6491e-3                          # days between dips; radius of the Sun in au
rr = (np.arange(60) + .5) / 60; mu = np.sqrt(1 - rr ** 2); W = (1 - .25 * (1 - mu) - .30 * (1 - mu) ** 2) * rr; W /= W.sum()


def lost(d):
    """Share of a limb-darkened star that an equal star covers at centre distance d (in stellar radii)."""
    d = np.maximum(np.abs(np.asarray(d, float)), 1e-6)[..., None]
    return (W * np.arccos(np.clip((d * d + rr * rr - 1) / (2 * d * rr), -1, 1)) / np.pi).sum(-1)


GRID = np.linspace(0, 2.05, 800); LOST = lost(GRID)


def load():
    D = {int(r["sectors"]): r for r in table("dips.csv") if r["star"] == "TOI-3908"}; S = [r for r in table("stars.csv") if r["star"] == "TOI-3908"][0]; P, T0 = float(S["period_d"]), float(S["dip_time_btjd"]); out = {}
    for s, r in D.items():
        q = np.array([[float(v) for v in x.values()] for x in table("dips_toi3908.csv") if int(x["sector"]) == s]); mid = (float(r["dip_time_btjd"]) - int(r["dip_number"]) * P - T0) * 24
        x, y, e, c = q[:, 3] - mid, q[:, 4] / 1e4, q[:, 5] / 1e4, q[:, 6] / 60; k = (abs(x) < 3) & (e < 2.5) & (abs(y) < 12); out[s] = [v[k] for v in (x, y, e, c)]
    return out


DATA = load(); SECS = sorted(DATA); YEAR = {int(r["sectors"]): float(r["year"]) for r in table("dips.csv") if r["star"] == "TOI-3908"}


def curve(x, cad, low, radius, share, period, mass):
    """Light change (percent) at x hours from mid-eclipse; low = height of the eclipse chord (cos of the tilt)."""
    a = (mass * (period / 365.25) ** 2) ** (1 / 3) / SUN / radius                  # separation in stellar radii
    out = 0
    for b in (-.4, -.2, 0, .2, .4):
        g = 2 * np.pi * (x + b * cad) / 24 / period; out = out - np.interp(a * np.sqrt(np.sin(g) ** 2 + (low * np.cos(g)) ** 2), GRID, LOST, right=0)
    return out / 5 * share / 2


def run(period, mass=1.18, prior=(.57, .04), scale=None):
    groups = [(16,), (23,), (49, 50), (76, 77)]
    def res(p, parts=False):
        r = []
        for i, g in enumerate(groups):
            for s in g:
                x, y, e, c = DATA[s]; m = curve(x - p[6 + SECS.index(s)], c, p[2 + i], p[0], p[1], period, mass); w = 1 / e ** 2; m = m + ((y - m) * w).sum() / w.sum(); r.append((y - m) / e / (scale[s] if scale else 1))
        return r if parts else np.r_[np.concatenate(r), (p[0] - prior[0]) / prior[1]]
    best = None; edge = 2 * prior[0] / ((mass * (period / 365.25) ** 2) ** (1 / 3) / SUN)
    for f in (8., 12., 18.):
        for z in (.35, .6):
            r = least_squares(res, [prior[0], f, .97 * edge, .93 * edge, .8 * edge, z * edge] + [0] * 6, bounds=([.3, 2] + [0] * 4 + [-.4] * 6, [.9, 60] + [1.6 * edge] * 4 + [.4] * 6), loss="soft_l1", f_scale=3, x_scale=[.05, 3] + [edge / 20] * 4 + [.05] * 6)
            if best is None or r.cost < best.cost:
                best = r
    return best, res(best.x, True), groups


if __name__ == "__main__":
    for period, lab in ((2 * DIP, "two alike stars, 2.936 d"), (DIP, "1.468 d, only one of two eclipses seen")):
        b, r, g = run(period); sc = {s: max(1.4826 * np.median(abs(v - np.median(v))), 1) for s, v in zip([s for q in g for s in q], r)}; b, r, g = run(period, scale=sc); p = b.x; J = b.jac; C = np.linalg.pinv(J.T @ J); u = np.sqrt(np.diag(C))
        print(lab, "| cost", round(b.cost, 1), "points", sum(map(len, r)), "| robust scatter", {s: round(v, 2) for s, v in sc.items()})
        print("   radius %.3f+-%.3f  pair's share of TESS light %.1f+-%.1f percent" % (p[0], u[0], p[1], u[1])); print("   tilt from edge-on (deg) in 2019.7, 2020.3, 2022.2, 2024.2:", np.round(np.degrees(np.arcsin(p[2:6])), 2), "+-", np.round(np.degrees(u[2:6]), 2))
