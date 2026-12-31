#!/usr/bin/env python3
"""One orbit for HD 141937 from published velocities and Gaia DR4 positions.

The velocities give the period, shape, timing and the star's speed K. The Gaia positions give
the size of the star's orbit on the sky. Together they give the tilt, because
size = K * P * sqrt(1-e^2) / (2 pi sin(tilt)), and so the companion's mass.
Needs numpy and scipy. Takes under a minute.
"""
import csv
import math
import os
import sys

import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
AU_KM, DAY, MJ = 1.495978707e8, 86400.0, 1047.57
A = list(csv.DictReader(open(os.path.join(HERE, "gaia_visits.csv"))))
V = list(csv.DictReader(open(os.path.join(HERE, "velocities.csv"))))
t, y, ea, q, pf = [np.array([float(r[k]) for r in A]) for k in ("days_from_j2017_5", "position_mas", "error_mas", "scan_angle_rad", "parallax_factor")]
tv, v, ev = [np.array([float(r[k]) for r in V]) for k in ("days_from_j2017_5", "velocity_m_s", "error_m_s")]
cor = np.array([r["instrument"] == "CORALIE" for r in V])
sn, cs = np.sin(q), np.cos(q)
BASE = np.c_[sn, cs, t / 365.25 * sn, t / 365.25 * cs, pf]


def kepler(x, P, e, T0):
    M = 2 * np.pi * (((x - T0) / P + 0.5) % 1 - 0.5)
    E = M + e * np.sin(M)
    for _ in range(30):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E), 1 - e * np.cos(E)


def velocity(p, x):
    P, e, T0, w, K = p[:5]
    X, Y, d = kepler(x, P, e, T0)
    return K * (math.cos(w) * X / d - math.sin(w) * Y / d + e * math.cos(w))


def shape(p, ci, O):
    P, e, T0, w = p[:4]
    X, Y, _ = kepler(t, P, e, T0)
    cO, sO, cw, sw = math.cos(O), math.sin(O), math.cos(w), math.sin(w)
    a, b = cw * cO - sw * sO * ci, cw * sO + sw * cO * ci
    f, g = -sw * cO - cw * sO * ci, -sw * sO + cw * cO * ci
    return (a * X + f * Y) * cs + (b * X + g * Y) * sn


def size_au(p, ci):  # the star's orbit from K and the tilt
    return p[4] / 1000 * p[0] * DAY * math.sqrt(1 - p[1] ** 2) / (2 * math.pi * math.sqrt(1 - ci * ci)) / AU_KM


class Fit:
    """mode: 'joint' (size tied to K), 'loose' (size free), 'velocities', 'positions'."""

    def __init__(self, sa, sv, mode, tilt=None, mask=None, vmask=None):
        self.sa, self.sv, self.mode, self.tilt = sa, sv, mode, tilt
        self.m = np.ones(len(t), bool) if mask is None else mask
        self.vm = np.ones(len(tv), bool) if vmask is None else vmask

    def res(self, p, full=False):
        out, th = [], None
        if self.mode != "positions":
            r = (v - velocity(p, tv)) / self.sv
            for k in (cor & self.vm, ~cor & self.vm):
                if k.any():
                    w = self.sv[k] ** -2.0
                    out.append(r[k] - ((r[k] * self.sv[k]) * w).sum() / w.sum() / self.sv[k])
        if self.mode != "velocities":
            ci = math.cos(math.radians(self.tilt)) if self.tilt is not None else p[5]
            s = shape(p, ci, p[6])
            D = np.c_[BASE[:, :4], BASE[:, 4] + s * size_au(p, ci)] if self.mode == "joint" else np.c_[BASE, s]
            D, b = D[self.m] / self.sa[self.m, None], y[self.m] / self.sa[self.m]
            th = np.linalg.lstsq(D, b, rcond=None)[0]
            out.append(b - D @ th)
        return (np.concatenate(out), th) if full else np.concatenate(out)

    def run(self, starts=None):
        lo, hi = [600, 0, -500, -10, 50, -0.99999, -10], [720, 0.9, 500, 10, 3000, 0.99999, 10]
        if starts is None:
            starts = [[658, 0.42, T, w, 250, c, O] for T in (-110, 200) for w in (0.2, 3.3) for c in (0.95, -0.95) for O in (0.4, 2.0, 3.5, 5.1)]
        scale = [1, 0.01, 3, 0.03, 5, 0.01, 0.05]
        best = min((least_squares(self.res, x, bounds=(lo, hi), x_scale=scale, max_nfev=150) for x in starts), key=lambda r: r.cost)
        return 2 * best.cost, best.x


def mass(P, a_au, m1):
    f, m = a_au ** 3 / (P / 365.25) ** 2, 0.03
    for _ in range(100):
        m = (f * (m1 + m) ** 2) ** (1 / 3)
    return m * MJ


def settings():
    """Extra scatter for each spectrograph, set beforehand so that the velocity orbit alone fits as well as expected."""
    jit = {True: 9.6, False: 7.5}
    sv = np.where(cor, np.hypot(ev, jit[True]), np.hypot(ev, jit[False]))
    return np.hypot(ea, 0.05), sv


X0 = [662.4, 0.461, -112, 3.356, 279.6]
STARTS = [[*X0, c, O] for c in (0.97, -0.97, 0.6, -0.6) for O in np.arange(0, 6.2, 0.8)]


def job(a):
    kind, arg = a
    sa, sv = settings()
    odd = np.arange(len(t)) % 2 == 1
    if kind == "held":
        c, x = Fit(sa, sv, "joint", tilt=arg).run([[*X0, 0, O] for O in np.arange(0, 6.2, 0.6)])
        return kind, arg, c, None, None, None
    k = dict(sa=sa, sv=sv, mode="joint")
    if arg == "visit errors doubled": k["sa"] = 2 * sa
    if arg == "velocity errors doubled": k["sv"] = 2 * sv
    if arg == "odd visits": k["mask"] = odd
    if arg == "even visits": k["mask"] = ~odd
    if arg == "first 40 visits": k["mask"] = np.arange(len(t)) < 40  # the first 35 cover 202 of 662 days and cannot fix the tilt
    if arg == "last 35 visits": k["mask"] = np.arange(len(t)) >= 35
    if arg == "CORALIE velocities only": k["vmask"] = cor
    if arg == "HIRES velocities only": k["vmask"] = ~cor
    if arg in ("size free",): k["mode"] = "loose"
    if arg in ("velocities", "positions"): k["mode"] = arg
    global y
    keep = y
    if kind == "copy":  # a made-up star with a known tilt at the same dates
        rng = np.random.default_rng(arg)
        F = Fit(**k)
        true = 15.3
        p = [*X0, math.cos(math.radians(true)), rng.uniform(0, 6.28)]
        y = 29.66 * (pf + shape(p, p[5], p[6]) * size_au(p, p[5])) + rng.normal(size=len(t)) * sa
        c, x = F.run([[*X0, z, p[6] + d] for z in (0.97, 0.9) for d in (0, 0.4)])
        y = keep
        return kind, arg, c, math.degrees(math.acos(x[5])), mass(x[0], size_au(x, x[5]), 1.04), None
    F = Fit(**k)
    c, x = F.run(STARTS)
    i, m = None, None
    if arg != "velocities":
        i = math.degrees(math.acos(x[5]))
        th = F.res(x, True)[1]
        m = mass(x[0], size_au(x, x[5]) if k["mode"] == "joint" else abs(th[5]) / th[4], 1.04)
    return kind, arg, c, i, m, [round(float(z), 4) for z in x]


if __name__ == "__main__":
    from multiprocessing import Pool
    tests = ["all", "size free", "velocities", "positions", "visit errors doubled", "velocity errors doubled", "odd visits", "even visits",
             "first 40 visits", "last 35 visits", "CORALIE velocities only", "HIRES velocities only"]
    grid = sorted({*np.arange(13.5, 17.6, 0.25), 20.5, 24.8, 27.0, 40.0, 60.0, 90.0, 120.0, 153.0, 164.7})
    copies = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    jobs = [("test", a) for a in tests] + [("held", float(g)) for g in grid] + [("copy", s) for s in range(copies)]
    with Pool(4) as p:
        R = p.map(job, jobs, chunksize=1)
    best = R[0][2]
    for k, a, c, i, m, x in R:
        if k == "test": print(f"{a}: chi2 {c:.1f}" + (f" tilt {i:.2f} mass {m:.1f} MJ" if i else "") + f" {x}")
    held = [(a, c - best) for k, a, c, *_ in R if k == "held"]
    for a, d in held:
        aa = size_au(R[0][5], math.cos(math.radians(a)))
        print(f"tilt {a:6.2f}: chi-square rise {d:9.1f}  mass for a 1.04-sun star {mass(R[0][5][0], aa, 1.04):.1f} MJ")
    z = np.array([[i, m] for k, a, c, i, m, x in R if k == "copy"])
    if len(z): print(f"{len(z)} made-up stars with tilt 15.3: mean {z[:,0].mean():.2f} scatter {z[:,0].std():.2f}; mass mean {z[:,1].mean():.1f} scatter {z[:,1].std():.2f}")
    for m1 in (0.95, 1.04, 1.11): print("star of", m1, "suns:", round(mass(R[0][5][0], size_au(R[0][5], R[0][5][5]), m1), 1), "MJ")

    # chart: size of the star's orbit that the velocities require at each tilt, and what was measured or published
    par = Fit(*settings(), "joint").res(R[0][5], True)[1][4]
    need = lambda i: size_au(R[0][5], math.cos(math.radians(i))) * par
    rows = [[i, round(need(i), 4), "", ""] for i in (10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 22, 25, 28, 32, 37, 43, 50, 58, 67, 78, 90)]
    rows += [[round(R[0][3], 2), "", round(need(R[0][3]), 3), ""], [22.0, "", "", 1.724], [24.8, "", "", 1.734], [90.0, "", "", round(need(90), 3)]]
    with open(os.path.join(HERE, "size_and_tilt.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["tilt_deg", "size_required_mas", "joint_fit_mas", "listed_or_published_mas"])
        w.writerows(rows)
    print("parallax", round(par, 3))
