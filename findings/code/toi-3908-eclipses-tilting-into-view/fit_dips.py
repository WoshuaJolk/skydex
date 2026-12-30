"""Depth, length and time of the dips in every TESS sector, from dips_toi3908.csv.
A trapezoid, blurred by the exposure time, is fitted to all dips of a sector together. Writes dips.csv; needs numpy and scipy."""
import csv, os, warnings
import numpy as np
from scipy.optimize import least_squares

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
BJD0 = 2457000.0


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def trapezoid(x, depth, length, slope):
    return depth * np.clip((length / 2 - abs(x)) / np.maximum(slope, .02), 0, 1)


def fit(x, y, s, texp, L, d0):
    blur = np.array([-.4, -.2, 0, .2, .4])[:, None] * texp[None, :]
    def model(p):
        return -np.mean(trapezoid(x[None, :] + blur - p[3], p[0], p[1], min(p[2], p[1] / 2)), 0) + p[4]
    best = None
    for a in (.7 * L, L, 1.2 * L):
        for b in (.2, .45):
            r = least_squares(lambda p: (y - model(p)) / s, [d0, a, b * a, 0, 0], loss="soft_l1", f_scale=3,
                              bounds=([-1e5, .3 * L, .02, -.7 * L, -5e3], [2e5, 2.2 * L, 1.2 * L, .7 * L, 5e3]),
                              x_scale=[max(d0, 500) / 10, .1, .1, .1, 100])
            if best is None or r.cost < best.cost:
                best = r
    p = best.x
    chi2 = np.sum(((y - model(p)) / s) ** 2) / max(1, len(y) - 5)
    return p, np.sqrt(np.diag(np.linalg.pinv(best.jac.T @ best.jac))) * max(1, np.sqrt(chi2))


def all_dips():
    out = []
    for r in table("stars.csv"):
        k, P, T0, L = r["star"][4:], float(r["period_d"]), float(r["dip_time_btjd"]), float(r["length_h"])
        A = np.array([[float(v) for v in q.values()] for q in table(f"dips_toi{k}.csv")])
        secs = sorted({int(v) for v in A[:, 0]})
        for group in [(s,) for s in secs]:
            q = A[np.isin(A[:, 0], group)]
            if len(q) < 20:
                continue
            q = q[(q[:, 5] < 2.5e4) & (abs(q[:, 4]) < 1.2e5)]
            x, y, s, texp = q[:, 3], q[:, 4], q[:, 5], q[:, 6] / 60
            dt = 0.0
            for _ in range(3):  # centre on the dip as found, then fit again
                near = abs(x - dt) < 3.2 * L / 2
                d0 = max(300, -np.mean(y[abs(x - dt) < .25 * L]))
                p, e = fit(x[near] - dt, y[near], s[near], texp[near], L, d0)
                dt += p[3]
            n = np.unique(q[:, 1])
            m = round((np.median(q[:, 2]) - T0) / P)
            t = T0 + m * P + dt / 24
            alt = []
            for odd in (0, 1):
                j = (q[:, 1] % 2 == odd) & (abs(x - dt) < .22 * p[1])
                alt += [-np.mean(y[j]) if j.sum() else np.nan, np.std(y[j]) / np.sqrt(max(1, j.sum() - 1)) if j.sum() > 1 else np.nan]
            out.append(dict(star=r["star"], sectors="+".join(map(str, group)), year=round(2018 + (np.median(q[:, 2]) + BJD0 - 2458119.5) / 365.25, 2),
                            dips=len(n), depth_ppm=round(p[0]), depth_error=round(e[0]), length_h=round(p[1], 2), length_error=round(e[1], 2),
                            dip_number=m, dip_time_btjd=round(t, 5), time_error_min=round(e[3] * 60, 2),
                            even_ppm=round(alt[0]), even_error=round(alt[1]), odd_ppm=round(alt[2]), odd_error=round(alt[3])))
    return out


if __name__ == "__main__":
    D = all_dips()
    with open(os.path.join(HERE, "dips.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, D[0].keys()); w.writeheader(); w.writerows(D)
    for r in D:
        print(*r.values())
