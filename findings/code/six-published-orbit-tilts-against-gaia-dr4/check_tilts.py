#!/usr/bin/env python3
"""Compare published orbit tilts with the Gaia DR4 positions of each visit.

For each star: fit position, straight motion, parallax and one orbit with everything
free, then hold the tilt at other values with everything else free. The tension is the
smallest value of sqrt(rise in chi-square + ((tilt - published) / published error)^2).
Needs numpy and scipy. Takes about a minute. Writes tilts.csv.
"""
import csv, math, os
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
# name, published tilt, minus, plus, published period (d), eccentricity, source
STARS = [
    ("HD 87899", 89.32, 0.41, 0.39, 1513.0, 0.6714, "2303.12409"),
    ("HD 154697", 141.53, 0.32, 0.31, 1843.3, 0.1625, "2303.12409"),
    ("HD 103459", 110.3, 2.9, 2.6, 1831.3, 0.7112, "2303.12409"),
    ("HIP 39064", 57.2, 1.1, 1.2, 3521.4, 0.3778, "2508.08374"),
    ("HD 225155", 77.7, 3.9, 5.0, 2276.2, 0.3200, "2303.16717"),
    ("HD 11131", 58.2, 1.1, 1.1, 3358.8, 0.6756, "2303.16717"),
    ("HD 17155", 66.2, 1.3, 1.3, 1426.0, 0.7751, "2303.16717"),
]


def visits(name):
    rows = [r for r in csv.DictReader(open(os.path.join(HERE, "gaia_visits.csv"))) if r["star"] == name]
    return [np.array([float(r[k]) for r in rows]) for k in ("days_from_j2017_5", "position_mas", "error_mas", "scan_angle_rad", "parallax_factor")]


def kepler(t, P, e, f):
    M = 2 * np.pi * (t / P - f)
    M = (M + np.pi) % (2 * np.pi) - np.pi
    E = M + e * np.sin(M)
    for _ in range(25):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)


def run(star):
    name, pub, minus, plus, P0, e0, ref = star
    t, y, s, q, pf = visits(name)
    sn, cs = np.sin(q), np.cos(q)
    base = np.c_[sn, cs, t / 365.25 * sn, t / 365.25 * cs, pf]

    def solve(D):
        th = np.linalg.lstsq(D / s[:, None], y / s, rcond=None)[0]
        return (y - D @ th) / s, th

    def free(p):
        X, Y = kepler(t, math.exp(p[0]), p[1], p[2])
        return solve(np.c_[base, X * cs, X * sn, Y * cs, Y * sn])

    def held(p, ci):
        X, Y = kepler(t, math.exp(p[0]), p[1], p[2])
        cO, sO, cw, sw = math.cos(p[3]), math.sin(p[3]), math.cos(p[4]), math.sin(p[4])
        A, B = cw * cO - sw * sO * ci, cw * sO + sw * cO * ci
        F, G = -sw * cO - cw * sO * ci, -sw * sO + cw * cO * ci
        return solve(np.c_[base, (A * X + F * Y) * cs + (B * X + G * Y) * sn])[0]

    lo, hi = [math.log(150), 0, -3], [math.log(20000), 0.95, 4]

    def best():
        grid = sorted((float((free((math.log(P), e, f))[0] ** 2).sum()), math.log(P), e, f)
                      for P in P0 * np.linspace(0.7, 1.4, 29) for e in (0.05, e0, 0.5) for f in np.arange(0, 1, 0.05))
        fits = [least_squares(lambda p: free(p)[0], g[1:], bounds=(lo, hi), x_scale=[0.05, 0.1, 0.05]) for g in grid[:5]]
        return min(fits, key=lambda r: r.cost)

    R = best()
    dof, extra = len(t) - 12, 0.0
    if 2 * R.cost > dof:  # enlarge the errors until chi-square equals its expected value
        r, a, b = R.fun * s, 0.0, 5.0
        for _ in range(60):
            m = (a + b) / 2
            a, b = (m, b) if (r ** 2 / (s * s + m * m)).sum() > dof else (a, m)
        extra = b
        s = np.hypot(s, extra)
        R = best()
    c0 = 2 * R.cost
    A, B, F, G = free(R.x)[1][5:]
    u, v = (A * A + B * B + F * F + G * G) / 2, A * G - B * F
    size = math.sqrt(u + math.sqrt(max(u * u - v * v, 0)))
    tilt = math.degrees(math.acos(max(-1, min(1, v / size ** 2))))
    w1, w2 = math.atan2(B - F, A + G), math.atan2(-(B + F), A - G)
    x0 = [*R.x, (w1 - w2) / 2, (w1 + w2) / 2]
    LO, HI = lo + [-20, -20], hi + [20, 20]

    def rise(i, starts):
        fits = [least_squares(held, x, args=(math.cos(math.radians(i)),), bounds=(LO, HI),
                              x_scale=[0.05, 0.1, 0.05, 0.3, 0.3], max_nfev=120) for x in starts]
        z = min(fits, key=lambda r: r.cost)
        return 2 * z.cost - c0, list(z.x)

    def edge(sign):  # where chi-square has risen by 9
        a, x, b = 0.0, x0, None
        step = 0.25
        while b is None:
            c, xx = rise(tilt + sign * (a + step), [x, x0])
            if c > 9: b = a + step
            else: a, x = a + step, xx
        for _ in range(8):
            m = (a + b) / 2
            c, xx = rise(tilt + sign * m, [x, x0])
            if c > 9: b = m
            else: a, x = m, xx
        return tilt + sign * (a + b) / 2

    def tension(p, mi, pl):
        err = pl if tilt > p else mi
        out, x = [], x0
        for k in (0, .003, .01, .02, .03, .05, .1, .2, .4, .7, 1):  # from our tilt towards the published one
            i = tilt + (p - tilt) * k
            c, x = rise(i, [x, x0])
            out.append(math.sqrt(max(c, 0) + ((i - p) / err) ** 2))
        return min(out)

    mirror = tension(180 - pub, plus, minus)
    return dict(star=name, visits=len(t), chi2=round(c0, 1), dof=dof, extra_error_mas=round(extra, 3),
                period_d=round(math.exp(R.x[0]), 1), eccentricity=round(R.x[1], 3), size_mas=round(size, 2),
                published_tilt=pub, published_minus=minus, published_plus=plus,
                gaia_tilt=round(tilt, 2), low_3sigma=round(edge(-1), 2), high_3sigma=round(edge(1), 2),
                tension_sigma=round(tension(pub, minus, plus), 1), tension_mirror_sigma=round(mirror, 1), equal_tilts=pub, source="arXiv:" + ref)


if __name__ == "__main__":
    with Pool(4) as p:
        rows = p.map(run, STARS, chunksize=1)
    for r in rows:
        print(r)
    rows.sort(key=lambda r: r["published_tilt"])
    with open(os.path.join(HERE, "tilts.csv"), "w", newline="\n") as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
