"""Fit a chain with the distance free from 0.5 to 300 au: transverse motion free, radial motion on a grid, the Sun's gravity
included, bound orbits only. Used on accepted chains, short arcs and planted asteroids.
usage: freedist.py <table.npz> <chains.json> <out.json>   (chains.json from run_search.py)"""
import json
import sys
from pathlib import Path

import numpy as np
from numba import njit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from link import ARC, DE0, GM, MJD0, OBS, RA0, UTC2TDB  # noqa: E402

GRID = np.exp(np.linspace(np.log(0.5), np.log(300), 1600))
VR = np.linspace(-0.9, 0.9, 25)  # radial velocity, fraction of the escape speed
a_, d_ = np.radians(RA0), np.radians(DE0)
EA = np.array([-np.sin(a_), np.cos(a_), 0]); ED = np.array([-np.sin(d_) * np.cos(a_), -np.sin(d_) * np.sin(a_), np.cos(d_)])
LOS = np.array([np.cos(d_) * np.cos(a_), np.cos(d_) * np.sin(a_), np.sin(d_)])
_o = None


def roman(t):
    global _o
    if _o is None:
        from scipy.interpolate import CubicSpline
        o = np.loadtxt(OBS, delimiter=",", skiprows=1); _o = CubicSpline(o[:, 0] - 2400000.5 - MJD0, o[:, 1:4])
    q = np.asarray(t) + UTC2TDB; assert q.min() > _o.x[0] and q.max() < _o.x[-1], "outside the table of Roman's positions"
    return _o(q)


@njit(cache=True)
def _curve(dt, w, X, Y, PO, OL, r0u, O0, G, VR, ea, ed, los):
    """PO = -(O - O0) in the axes (ea, ed), OL = the same along the line of sight"""
    best = np.full(len(G), np.inf); n = len(dt)
    for i in range(len(G)):
        D = G[i]; r = O0 + D * r0u; R = np.sqrt((r * r).sum()); acc = -GM / R ** 3 * r; ve = np.sqrt(2 * GM / R); ax, ay, az = (acc * ea).sum(), (acc * ed).sum(), (acc * los).sum()
        for fr in VR:
            S = St = Stt = Bx = Bxt = By = Byt = 0.0
            for q in range(n):
                h = 0.5 * dt[q] ** 2; z = D + h * az + OL[q] + fr * ve * dt[q]; bx = X[q] * z - h * ax - PO[q, 0]; by = Y[q] * z - h * ay - PO[q, 1]; ww = w[q] * (D / z) ** 2
                S += ww; St += ww * dt[q]; Stt += ww * dt[q] ** 2; Bx += ww * bx; Bxt += ww * bx * dt[q]; By += ww * by; Byt += ww * by * dt[q]
            den = S * Stt - St ** 2; vx = (S * Bxt - St * Bx) / den; vy = (S * Byt - St * By) / den; vt = np.sqrt(max(ve ** 2 * (1 - fr ** 2), 0)); v = np.hypot(vx, vy)
            if v > vt:
                vx *= vt / v; vy *= vt / v
            x0 = (Bx - vx * St) / S; y0 = (By - vy * St) / S; c = 0.0
            for q in range(n):
                h = 0.5 * dt[q] ** 2; z = D + h * az + OL[q] + fr * ve * dt[q]; bx = X[q] * z - h * ax - PO[q, 0]; by = Y[q] * z - h * ay - PO[q, 1]; c += w[q] * (D / z) ** 2 * ((bx - x0 - vx * dt[q]) ** 2 + (by - y0 - vy * dt[q]) ** 2)
            c *= (ARC / D) ** 2
            if c < best[i]: best[i] = c
    return best


def chi2_curve(t, x, y, s):
    """lowest chi2 at each distance of GRID; t in days as in the tables, x, y, s in arcsec (tangent plane at RA0, DE0)"""
    tr = t.mean(); O = roman(t); O0 = roman(tr); X, Y = x / ARC, y / ARC; P = -(O - O0)
    return _curve(np.asarray(t - tr, float), 1 / np.asarray(s, float) ** 2, np.asarray(X, float), np.asarray(Y, float), np.c_[P @ EA, P @ ED], P @ LOS, LOS + X.mean() * EA + Y.mean() * ED, O0, GRID, VR, EA, ED, LOS)


def distance_range(t, x, y, s, delta=9.0):
    """distances with chi2 within `delta` of the lowest, scaled up when the best fit has chi2/dof above 1 (about 3 sigma)"""
    c = chi2_curve(t, x, y, s); k = max(1.0, c.min() / max(2 * len(t) - 6, 1)); ok = c <= c.min() + delta * k
    return dict(best=round(float(GRID[c.argmin()]), 2), lo=round(float(GRID[ok].min()), 2), hi=round(float(GRID[ok].max()), 2), chi2=round(float(c.min()), 1),
                chi2_below_8=round(float(c[GRID < 8].min()), 1), chi2_above_8=round(float(c[GRID >= 8].min()), 1), scale=round(float(k), 2))


if __name__ == "__main__":
    Z = np.load(sys.argv[1]); t, x, y = Z["t"], Z["x"], Z["y"]; s = np.hypot(np.hypot(Z["ra_psf_err"], Z["dec_psf_err"]) / np.sqrt(2), 0.009)
    res = json.load(open(sys.argv[2])); sel = [r for r in res if len(r["epochs"]) >= 2 and r["n"] >= 5]
    for r in sel:
        i = np.array(r["rows"]); r["free"] = distance_range(t[i], x[i], y[i], s[i])
    json.dump(sel, open(sys.argv[3], "w"))
    A = [r for r in sel if r["n"] >= 6 and len(r["epochs"]) >= 3 and r["chi2"] / r["dof"] < 4.5]; B = [r for r in sel if len(r["epochs"]) == 2]
    print("accepted", len(A), "| best free distance below 8 au:", sum(r["free"]["best"] < 8 for r in A), "| range reaches below 8 au:", sum(r["free"]["lo"] < 8 for r in A), "| below 6 au:", sum(r["free"]["lo"] < 6 for r in A))
    for r in sorted(A, key=lambda r: r["free"]["lo"])[:12]: print("  n", r["n"], "epochs", r["epochs"], "linker D", r["dist"], "free", r["free"])
    print("2-epoch chains with 5+ detections", len(B), "| range reaches below 6 au:", sum(r["free"]["lo"] < 6 for r in B))
    for r in B[:20]: print("  n", r["n"], "rate", r["rate"], "D", r["dist"], "free", r["free"])
