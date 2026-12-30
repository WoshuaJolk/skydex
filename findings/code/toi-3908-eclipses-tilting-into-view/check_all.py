"""Recomputes all numbers of the entry from the tables in this folder, with the fits of the dips and of the geometry. Needs numpy and scipy; takes some seconds.
The short version without other packages: verify.py."""
import math, os, sys, warnings
import numpy as np
warnings.filterwarnings("ignore"); sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eclipse_model as M, even_odd, fit_dips, forecast as F, second_survey as S, velocities as V, whose_dips as w

STAR, bad = "TOI-3908", []


def yes(what, ok):
    print("%-118s %s" % (what, "ok" if ok else "DIFFERS"))
    if not ok:
        bad.append(what)


def check(what, got, want, tol):
    yes("%-84s %9.3f  quoted %-8g" % (what, got, want), abs(float(got) - want) <= tol)


# 1. TESS
D, old = fit_dips.all_dips(), S.table("dips.csv")
yes("dips.csv comes out again from the TESS light", len(D) == len(old) == 6 and all(abs(a["depth_ppm"] - float(b["depth_ppm"])) <= 3 for a, b in zip(D, old)))
d = {int(r["sectors"]): (r["depth_ppm"] / 1e4, r["depth_error"] / 1e4) for r in D}


def mean(*secs):
    g = np.array([d[s][1] ** -2 for s in secs]); return sum(d[s][0] * k for s, k in zip(secs, g)) / g.sum(), g.sum() ** -.5


for lab, secs, a, b in (("2019", (16,), .23, .05), ("2020", (23,), .40, .06), ("2022", (49, 50), 1.88, .02), ("2024", (76, 77), 4.00, .02)):
    m, e = mean(*secs); check(f"TESS depth in {lab} (percent)", m, a, .0051); check("  its error", e, b, .0051)
check("growth in TESS, 2019 to 2024 (factor)", mean(76, 77)[0] / mean(16)[0], 18, .5)
L = {int(r["sectors"]): r["length_h"] for r in D}; check("length of the dips in 2019 (hours)", L[16], 1.1, .051); check("length in 2024 (hours)", L[77], 2.3, .051)
light = [float(r["light_in_aperture"]) for r in S.table("brightness.csv")]; check("largest change of the light in the measured TESS pixels (percent)", 100 * (max(light) / min(light) - 1), 25, .8)
yes("from 2022 on the light is lost within 0.15 TESS pixels of the star", max(math.hypot(float(r["dip_x"]), float(r["dip_y"])) for r in S.table("dip_positions.csv") if int(r["sector"]) > 40) < .15)
n = [(float(r["distance_arcsec"]), float(r["g_mag"])) for r in S.table("neighbours.csv")]; check("nearest Gaia neighbour (arcsec)", n[1][0], 32, .5); check("  fainter by (mag)", n[1][1] - n[0][1], 7, .05)

# 2. ATLAS and Gaia at the times that TESS predicts
yes("ATLAS images in the table: %d" % len(S.table("atlas_toi3908.csv")), len(S.table("atlas_toi3908.csv")) == 978)
Q = {}
for a, b, x, e in ((2016, 2022, .43, .22), (2022, 2024, 1.83, .40), (2024, 2027, 4.64, .48), (2016, 2020, .44, .34), (2020, 2022, .42, .32), (2022, 2023, 1.44, .32), (2023, 2024, 2.8, 1.0), (2024, 2025, 3.1, .5), (2025, 2027, 5.3, .6)):
    r = Q[a, b] = S.atlas(STAR, a, b); check(f"ATLAS depth {a} to {b - 1} (percent; {r['images']} images on {r['nights']} nights)", r["depth"], x, .051); check("  its error", r["error"], e, .051)
z = [Q[k] for k in ((2016, 2022), (2022, 2024), (2024, 2027))]; y, e = np.array([r["depth"] for r in z]), np.array([r["error"] for r in z]); m = (y / e ** 2).sum() / (e ** -2.).sum()
check("ATLAS alone: chi-square of a constant depth, 2 degrees of freedom", (((y - m) / e) ** 2).sum(), 65, 6)
g = S.gaia(STAR, "g", 1.5); check("Gaia G depth 2014 to 2018 (percent)", g["depth"], .2, .051); check("  its error", g["error"], .4, .051); yes(f"  points in the dips {g['points']}, years {np.round(g['years'], 1)}", g["points"] == 4 and g["years"].min() > 2014 and g["years"].max() < 2019)

# 3. what eclipses
r = w.star(STAR); check("mass of the companion (Sun = 1)", r["companion_mass"], 1.2, .05); check("  its share of Gaia's light (percent)", 100 * r["companion_light"], 11, .5); check("the bright star's own motion makes its light early or late by (minutes)", r["delay_star_min"], 4.6, .051)
t, v, e = V.load(STAR); P, T0 = V.ephemeris(STAR); o = [k for k in w.table("gaia_orbits.csv") if k["solution"] == "SB1"][0]; ec, om = float(o["eccentricity"]), math.radians(float(o["arg_periastron_deg"]))
an = w.anomaly(t, float(o["period_d"]), w.J20175 + float(o["periastron_days_from_J2017.5"]), ec); f = V.fit(t, v, e, [np.cos(an + om) + ec * math.cos(om), *V.swing(t, P, T0)]); yes(f"swing of the bright star at the period of the dips {math.hypot(*f[2][2:]):.1f} km/s, below 2 with twice its error", math.hypot(*f[2][2:]) + 2 * max(f[3][2:]) < 2)
q = [x for x in old if float(x["time_error_min"]) < 6 and float(x["depth_ppm"]) > 2.8 * float(x["depth_error"])]; t, n = np.array([float(x["dip_time_btjd"]) for x in q]), np.array([float(x["dip_number"]) for x in q]); W = 1440 / np.hypot([float(x["time_error_min"]) for x in q], .5); own = r["starcurve"](t) / 1440


def chi(late):
    X = np.c_[np.ones(len(t)), n] * W[:, None]; y = (t - late) * W; return ((y - X @ np.linalg.lstsq(X, y, rcond=None)[0]) ** 2).sum()


check("dip times if the bright star had the dips: chi-square, 4 degrees of freedom", chi(own), 33, .6); check("  if its companion has them", chi(-own * .95 / r["companion_mass"]), 5, .2)
h = [x for x in even_odd.run() if x[0] in (76, 77)]; k = np.array([x[4] ** -2 for x in h]); check("2024: every second dip is deeper by (percent of the light)", sum(x[3] * c for x, c in zip(h, k)) / k.sum(), .25, .0051); check("  its error", k.sum() ** -.5, .04, .0051)
check("true period if the two stars take turns (days)", 2 * S.clock(STAR)[0], 2.93616, 5e-6)

# 4. geometry and forecast
B = {}
for period, lab, want in ((F.PER, "2.94", .57), (M.DIP, "1.47", .71)):
    b = B[lab] = min((M.least_squares(lambda p: np.concatenate([(lambda x, y, e, c: (lambda m: (y - m - ((y - m) / e ** 2).sum() / (e ** -2.).sum()) / e / F.SC[s])(M.curve(x - p[4 + i], c, math.sin(math.radians(abs(p[2] + p[3] * (M.YEAR[s] - 2022)))), p[0], p[1], period, 1.18)))(*M.DATA[s]) for i, s in enumerate(M.SECS)]), [.57 if lab == "2.94" else .7, 16, 4.6 if lab == "2.94" else 9.5, -.8 if lab == "2.94" else -1.6] + [0] * 6, loss="soft_l1", f_scale=3, bounds=([.3, 2, 0, -4] + [-.4] * 6, [1.2, 60, 20, 0] + [.4] * 6), x_scale=[.05, 3, .3, .1] + [.05] * 6) for _ in (0,)), key=lambda r: r.cost)
    check(f"radius of each star for a period of {lab} days (Sun = 1)", b.x[0], want, .0151)
b = F.chain(1.18); p = b.x; u = np.sqrt(np.diag(np.linalg.pinv(b.jac.T @ b.jac)))
check("radius with the period of 2.94 days", p[0], .57, .0051); check("the pair's share of the TESS light (percent)", p[1], 17, .5); check("tilt from edge-on changes each year by (degrees)", p[3], -.79, .0051); check("  its error", u[3], .02, .0051)
check("tilt in 2019.7 (degrees)", p[2] + p[3] * (2019.73 - 2022), 6.6, .051); check("tilt in 2024.2 (degrees)", p[2] + p[3] * (2024.22 - 2022), 3.0, .051)
c = F.dates(p, 1.18); check("eclipses began (year)", c[1], 2019.1, .06); check("deepest (year)", c[0], 2028.1, .06); check("end for a steady tilt (year)", c[2], 2037, .1); check("greatest depth (percent)", F.depth(p, 1.18, c[0]), 8.4, .1); check("depth in the middle of 2027 (percent)", F.depth(p, 1.18, 2027.5), 7.9, .15)
j, turn, sweep = F.outer(1.18); check("largest tilt rate that the outer star can cause (degrees a year)", sweep.max(), 1.2, .051); check("least angle between the two orbits for the measured rate (degrees)", j[sweep >= -p[3]].min(), 21, .51)
X = [Q.get(k) or S.atlas(STAR, *k) for k in ((2016, 2020), (2020, 2022), (2022, 2023), (2023, 2024), (2024, 2025), (2025, 2026), (2026, 2027))]; y, e = np.array([r["depth"] for r in X]), np.array([max(r["error"], .3) for r in X]); m = F.depth(p, 1.18, [r["year"] for r in X]); k = (y * m / e ** 2).sum() / (m * m / e ** 2).sum()
check("ATLAS depth over the depth expected from TESS alone", k, .80, .0151); check("  its error", (m * m / e ** 2).sum() ** -.5, .07, .0051); check("  chi-square, 6 degrees of freedom", (((y - k * m) / e) ** 2).sum(), 3.2, .3)
a = (1.18 * (F.PER / 365.25) ** 2) ** (1 / 3); check("speed of each star of the pair (km/s)", math.pi * a * 1.495979e8 / (F.PER * 86400), 79, .6)
print("ALL QUOTED NUMBERS REPRODUCED" if not bad else "DIFFERENT: %s" % bad)
sys.exit(bool(bad))
