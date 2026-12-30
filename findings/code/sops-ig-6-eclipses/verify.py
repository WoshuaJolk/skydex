"""Recomputes the numbers in sops-ig-6-eclipses.md from plates.csv and neighbours.csv and writes folded.csv.
Needs numpy and scipy. Takes under a minute."""
import csv, os
import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "plates.csv"))))
t = np.array([float(r["jd"]) for r in rows]); m = np.array([float(r["blue_mag"]) for r in rows])
T0 = 2431000.0


def model(p, t):
    """slow wave (one and two humps per orbit) plus a flat-bottomed eclipse"""
    P, tc, base, a2, a1, b1, depth, width, edge = p
    x = (t - T0 - tc + P / 2) % P - P / 2; ph = 2 * np.pi * x / P
    e = np.clip((width / 2 + edge / 2 - abs(x)) / edge, 0, 1)
    return base + a2 * np.cos(2 * ph) + a1 * np.cos(ph) + b1 * np.sin(ph) + depth * e


LO = [380, 150, 10, -.3, -.3, -.3, 0, 10, 1]; HI = [395, 380, 12, .3, .3, .3, 1, 110, 45]
fit = lambda t, m, p: least_squares(lambda q: (model(q, t) - m) / .11, p, loss="soft_l1", bounds=(LO, HI))
best = min((fit(t, m, [P, tc, 10.85, .05, 0, 0, .25, 38, 5]) for P in np.arange(385.5, 389.5, .4) for tc in (245, 265, 285)), key=lambda r: r.cost)
p = best.x; cyc = np.round((t - T0 - p[1]) / p[0]).astype(int); u = np.unique(cyc)
rng = np.random.default_rng(0); B = []
for _ in range(100):
    j = np.concatenate([np.where(cyc == c)[0] for c in rng.choice(u, len(u))]); B.append(fit(t[j], m[j], p).x)
B = np.array(B); s = B.std(0)
print(f"{len(t)} plates, JD {t.min():.0f} to {t.max():.0f}")
print(f"period {p[0]:.3f} +- {s[0]:.3f} d; eclipse depth {p[6]:.3f} +- {s[6]:.3f} mag; width {p[7]:.1f} +- {s[7]:.1f} d (half depth)")
for n in (76, 77, 78, 79, 80):
    c = T0 + p[1] + n * p[0]; e = (T0 + B[:, 1] + n * B[:, 0]).std(); print(f"mid-eclipse {n}: JD {c:.1f} +- {e:.1f}")
x = (t - T0 - p[1] + p[0] / 2) % p[0] - p[0] / 2
f = lambda lo, hi: [np.median(m[(cyc == c) & (x > lo) & (x < hi)]) for c in u if ((cyc == c) & (x > lo) & (x < hi)).any()]
for lab, lo, hi in (("in eclipse (within 15 d)", -15, 15), ("control, 30 to 60 d after", 30, 60), ("control, 60 to 30 d before", -60, -30)):
    v = np.array(f(lo, hi)); print(f"{lab}: {np.sum(v > 11.0)} of {len(v)} cycles fainter than 11.0")
N = [(r["star"], float(r["drop_mag"])) for r in csv.DictReader(open(os.path.join(HERE, "neighbours.csv")))]
N.sort(key=lambda r: -r[1]); o = [abs(d) for _, d in N[1:]]
print(f"drop in eclipse: {N[0][0]} {N[0][1]:.2f} mag; largest change among {len(o)} neighbours {max(o):.2f} mag")


def conj(P, tp, e, w, ref=2457936.875):
    """time the giant is in front (nu + omega = 270 deg), Gaia DR4 elements, reference epoch J2017.5"""
    nu = np.radians(270 - w); E = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(nu / 2), np.sqrt(1 + e) * np.cos(nu / 2))
    return ref + tp + P / 2 / np.pi * (E - e * np.sin(E))


g = conj(388.7862, -94.3395, .10697, 132.910); c = T0 + p[1] + np.round((g - T0 - p[1]) / p[0]) * p[0]
print(f"rougher Gaia DR4 velocity orbit, rvs_two_body_orbit (the main one agrees with our fit, see gaia_check.py): giant in front JD {g:.1f}; nearest plate mid-eclipse JD {c:.1f}")
o = np.argsort(x)
with open(os.path.join(HERE, "folded.csv"), "w", newline="") as h:
    w = csv.writer(h); w.writerow(["days", "plate", "median"])
    for i in o: w.writerow([f"{x[i]:.2f}", f"{m[i]:.3f}", ""])
    for a in range(-190, 190, 10):
        k = (x >= a) & (x < a + 10)
        if k.sum() > 5: w.writerow([a + 5, "", f"{np.median(m[k]):.3f}"])
