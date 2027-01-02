#!/usr/bin/env python3
"""Recompute the numbers of the entry from the data files. Needs numpy, offline, under a minute. Writes chart.csv.
Colours are in mmag. Every value is the median residual at G 18.75-19.25 minus that at G 16-17, in one colour group,
after a robust fit of the Gaia colour on survey colours with the G 16-17 stars only."""
import csv, pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent
GROUPS = {"hot": (-500, -300), "middle": (-300, -200), "A-type": (-200, 100), "cool": (100, 400), "all": (-500, 400)}


def load(*names):
    rows = [r for n in names for r in csv.DictReader(open(HERE / n))]
    return {k: np.array([float(r[k]) for r in rows]) for k in rows[0] if k != "source_id"}


def fit(X, y):
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    for _ in range(30):
        r = y - X @ b
        k = 1.345 * 1.4826 * np.median(abs(r - np.median(r)))
        w = np.sqrt(np.minimum(1, k / np.maximum(abs(r), 1e-6)))
        b = np.linalg.lstsq(X * w[:, None], y * w, rcond=None)[0]
    return b


def measure(d, y, groups):
    g = d["gr"] / 1000
    X = np.column_stack([np.ones(len(g)), g, g**2, g**3] + [d[c] / 1000 for c in ("ri", "iz", "rz") if c in d])
    bright, faint = (d["G"] >= 16) & (d["G"] < 17), (d["G"] >= 18.75) & (d["G"] < 19.25)
    r = y - X @ fit(X[bright], y[bright])
    o = []
    for a, b in groups:
        m = (d["gr"] >= a) & (d["gr"] < b)
        o.append(np.median(r[faint & m]) - np.median(r[bright & m]) if (bright & m).any() and (faint & m).any() else np.nan)
    return np.array(o)


def both(d, y, groups, n=200):
    rng = np.random.default_rng(5)
    boot = []
    for _ in range(n):
        j = rng.integers(0, len(y), len(y))
        boot.append(measure({k: v[j] for k, v in d.items()}, y[j], groups))
    return measure(d, y, groups), np.nanstd(boot, axis=0), np.nanstd(np.array(boot)[:, 2] - np.array(boot)[:, 0]) if len(groups) == 5 else 0


def count(d, a, b, lo, hi):
    return int(((d["gr"] >= a) & (d["gr"] < b) & (d["G"] >= lo) & (d["G"] < hi)).sum())


def expect(what, got, want, tol):
    ok = abs(got - want) <= tol
    print("%-62s %7.1f  text %6.1f  %s" % (what, got, want, "ok" if ok else "DIFFERS"))
    if not ok:
        raise SystemExit(1)


table = list(csv.DictReader(open(HERE / "published_correction.csv")))
pub = {c: lambda G, c=c: np.interp(G, [float(r["G_mag"]) for r in table], [float(r[c]) for r in table])
       for c in ("delta_BP_minus_RP_mmag", "delta_G_minus_GRP_mmag", "delta_BP_minus_G_mmag")}
S = list(GROUPS.values())
wd, blue, north = load("white_dwarfs_delve_1.csv", "white_dwarfs_delve_2.csv"), load("blue_stars_delve.csv"), load("white_dwarfs_legacy.csv")
total = lambda d: d["bp_g_dr4"] + d["g_rp_dr4"]
F, B = (wd["G"] >= 18.75) & (wd["G"] < 19.25), (wd["G"] >= 16) & (wd["G"] < 17)
P = {c: -(f(wd["G"][F]).mean() - f(wd["G"][B]).mean()) for c, f in pub.items()}
expect("published correction predicts, BP-RP", P["delta_BP_minus_RP_mmag"], 13.6, 0.1)
expect("published correction predicts, G-RP", P["delta_G_minus_GRP_mmag"], 5.0, 0.1)
expect("published correction predicts, BP-G", P["delta_BP_minus_G_mmag"], 8.6, 0.1)
expect("white dwarfs at G 18.75-19.25", F.sum(), 9564, 0)
expect("white dwarfs at G 16-17", B.sum(), 977, 0)

# the correction table, made from the DELVE stars, applied to the Pan-STARRS stars
ps = load("white_dwarfs_panstarrs.csv")
T = {k: np.array([float(r[k]) for r in csv.DictReader(open(HERE / "correction_table.csv"))]) for k in ("G_from", "gr_from", "gr_to", "bp_rp")}
ours = np.zeros(len(ps["G"]))
for a in np.unique(T["gr_from"]):
    z = T["gr_from"] == a
    m = (ps["gr"] >= 1000 * a) & (ps["gr"] < 1000 * T["gr_to"][z][0])
    ours[m] = np.interp(ps["G"][m], [16.5, *(T["G_from"][z] + .25)], [0, *T["bp_rp"][z]])
expect("Pan-STARRS white dwarfs at G 18.75-19.25, hot", count(ps, -500, -300, 18.75, 19.25), 663, 2)
expect("Pan-STARRS white dwarfs at G 18.75-19.25, A-type", count(ps, -200, 100, 18.75, 19.25), 2491, 2)

TEXT = [("white dwarfs DELVE, DR4 BP-RP", wd, total(wd), [5.0, 14.9, 30.4, 21.2, 19.3]),
        ("white dwarfs DELVE, DR4 BP-G", wd, wd["bp_g_dr4"], [9.0, 11.0, 9.4, 8.1, 9.6]),
        ("white dwarfs DELVE, DR4 G-RP", wd, wd["g_rp_dr4"], [-3.5, 6.2, 19.3, 12.0, 10.2]),
        ("white dwarfs DELVE, DR3 BP-RP", wd, wd["bp_rp_dr3"], [-1.1, 1.0, 1.6, 0.7, 0.1]),
        ("white dwarfs DELVE, DR4 BP-RP after the published correction", wd, total(wd) + pub["delta_BP_minus_RP_mmag"](wd["G"]),
         [-8.5, 1.1, 16.3, 7.2, 5.8]),
        ("white dwarfs Pan-STARRS, DR4 BP-RP", ps, total(ps), [11.5, 14.7, 27.5, 20.5, 18.0]),
        ("white dwarfs Pan-STARRS, DR4 BP-G", ps, ps["bp_g_dr4"], [19.1, 11.4, 13.3, 7.7, 11.4]),
        ("white dwarfs Pan-STARRS, DR4 G-RP", ps, ps["g_rp_dr4"], [-3.5, 3.3, 14.9, 11.5, 9.6]),
        ("white dwarfs Pan-STARRS, DR3 G-RP", ps, ps["g_rp_dr3"], [-22.1, -22.2, -25.7, -19.1, -24.3]),
        ("white dwarfs Pan-STARRS, DR4 BP-RP after our table", ps, total(ps) - ours, [7.0, 1.0, -0.5, 0.5, -3.6]),
        ("white dwarfs Pan-STARRS, DR4 BP-RP after the published correction", ps, total(ps) + pub["delta_BP_minus_RP_mmag"](ps["G"]),
         [-2.3, 0.6, 14.0, 7.0, 4.2]),
        ("white dwarfs Legacy north, DR4 BP-RP", north, total(north), [11.1, 12.9, 31.8, 27.4, 23.2]),
        ("white dwarfs Legacy north, DR4 BP-G", north, north["bp_g_dr4"], [12.6, 13.5, 12.7, 13.3, 13.2]),
        ("white dwarfs Legacy north, DR4 G-RP", north, north["g_rp_dr4"], [0.6, 0.7, 21.2, 15.2, 11.1])]
for name, d, y, want in TEXT:
    v, e, s = both(d, y, S)
    print(name, " A-type minus hot %.1f +- %.1f" % (v[2] - v[0], s))
    for g, a, b, t in zip(GROUPS, v, e, want):
        expect("   %s (+- %.1f)" % (g, b), a, t, 0.6)
for name, y, t in (("BP-RP", total(blue), 28.3), ("BP-G", blue["bp_g_dr4"], 11.2), ("G-RP", blue["g_rp_dr4"], 17.6),
                   ("DR3 BP-RP", blue["bp_rp_dr3"], -5.2)):
    v, e, _ = both(blue, y, [(-200, 100)])
    expect("ordinary blue stars, A-type, %s (+- %.1f)" % (name, e[0]), v[0], t, 0.6)
expect("ordinary blue stars, A-type, faint", count(blue, -200, 100, 18.75, 19.25), 433, 3)
expect("Legacy white dwarfs, faint", count(north, -500, 400, 18.75, 19.25), 3446, 5)

edges = [-500, -400, -300, -250, -200, -150, -100, -50, 0, 100, 200, 400]
fine = list(zip(edges[:-1], edges[1:]))
rp, bp = measure(wd, wd["g_rp_dr4"], fine), measure(wd, wd["bp_g_dr4"], fine)
with open(HERE / "chart.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["g_r", "rp_part", "bp_part", "rp_expected", "bp_expected"])
    for (a, b), x, y in zip(fine, rp, bp):
        m = F & (wd["gr"] >= a) & (wd["gr"] < b)
        w.writerow(["%.3f" % (np.median(wd["gr"][m]) / 1000), "%.1f" % x, "%.1f" % y, "%.1f" % P["delta_G_minus_GRP_mmag"],
                    "%.1f" % P["delta_BP_minus_G_mmag"]])
step = {float(r["G_from"]): float(r["delve_third_group"]) for r in csv.DictReader(open(HERE / "step.csv"))}
step2 = {float(r["G_from"]): float(r["panstarrs_third_group"]) for r in csv.DictReader(open(HERE / "step.csv"))}
print("G-RP of the A-type group in steps of G, DELVE and Pan-STARRS:", [(g, step[g], step2[g]) for g in step])
print("all numbers agree; chart.csv written")
