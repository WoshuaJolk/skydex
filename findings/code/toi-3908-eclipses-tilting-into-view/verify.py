"""Recomputes the main numbers of the entry from the tables in this folder. Python alone, no other packages; takes some seconds.
The full fit of the geometry and all other numbers: check_all.py (numpy, scipy)."""
import csv, math, os, random, sys

HERE, bad = os.path.dirname(os.path.abspath(__file__)), []


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return [{k: (float(v) if v.replace(".", "", 1).replace("-", "", 1).isdigit() else v) for k, v in r.items()} for r in csv.DictReader(f)]


def check(what, got, want, tol):
    ok = abs(got - want) <= tol; print("%-92s %9.3f  quoted %-8g %s" % (what, got, want, "ok" if ok else "DIFFERS"))
    if not ok:
        bad.append(what)


def solve(X, y, w):
    """Weighted least squares; returns values, errors, chi-square."""
    n = len(X[0]); M = [[sum(a[i] * a[j] * k for a, k in zip(X, w)) for j in range(n)] + [sum(a[i] * b * k for a, b, k in zip(X, y, w))] + [float(i == j) for j in range(n)] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]; M[i] = [v / M[i][i] for v in M[i]]
        for r in range(n):
            if r != i:
                M[r] = [a - M[r][i] * b for a, b in zip(M[r], M[i])]
    v = [M[i][n] for i in range(n)]; return v, [math.sqrt(M[i][n + 1 + i]) for i in range(n)], sum(k * (b - sum(p * q for p, q in zip(a, v))) ** 2 for a, b, k in zip(X, y, w))


def mean(v, e):
    w = [x ** -2 for x in e]; return sum(a * b for a, b in zip(v, w)) / sum(w), sum(w) ** -.5


def median(v):
    v = sorted(v); n = len(v); return (v[n // 2] + v[(n - 1) // 2]) / 2


def spread(v):
    m = median(v); return 1.4826 * median([abs(x - m) for x in v])


def dip(x, length, slope):
    return min(max((length / 2 - abs(x)) / slope, 0), 1)


# 1. TESS: depth by year (dips.csv), and the depth straight from the light with the length of the table
D = table("dips.csv"); star = table("stars.csv")[0]; P, T0 = star["period_d"], star["dip_time_btjd"]; light = table("dips_toi3908.csv")
for lab, secs, a, b in (("2019", (16,), .23, .05), ("2020", (23,), .40, .06), ("2022", (49, 50), 1.88, .02), ("2024", (76, 77), 4.00, .02)):
    q = [r for r in D if r["sectors"] in secs]; m, e = mean([r["depth_ppm"] / 1e4 for r in q], [r["depth_error"] / 1e4 for r in q]); check(f"TESS depth in {lab} (percent)", m, a, .0051); check("  its error", e, b, .0051)
    own = []
    for r in q:
        late = (r["dip_time_btjd"] - r["dip_number"] * P - T0) * 24; k = [x for x in light if x["sector"] == r["sectors"] and x["error_ppm"] < 2.5e4 and abs(x["hours_from_expected_dip"] - late) < 3.3]
        shape = [sum(dip(x["hours_from_expected_dip"] - late + z * x["cadence_min"] / 60, r["length_h"], .42 * r["length_h"]) for z in (-.4, -.2, 0, .2, .4)) / 5 for x in k]
        v, u, _ = solve([(1, -s) for s in shape], [x["change_ppm"] / 1e4 for x in k], [(x["error_ppm"] / 1e4) ** -2 for x in k]); own.append((v[1], u[1]))
    check("  the same straight from the light", mean(*zip(*own))[0], m, max(.06, .05 * m))
check("length of the dips in 2019 (hours)", D[0]["length_h"], 1.1, .051); check("length in 2024 (hours)", D[-1]["length_h"], 2.3, .051)
H = [r["light_lost_percent"] for r in table("halfway.csv") if r["sector"] > 70]; m = sum(H) / len(H); check("light lost halfway between the dips in 2024 (percent)", m, -.01, .0051); check("  its error", (sum((x - m) ** 2 for x in H) / (len(H) - 1) / len(H)) ** .5, .02, .0051)

# 2. ATLAS and Gaia at the times that a straight line through the TESS dip times gives
q = [r for r in D if r["depth_ppm"] > 2.8 * r["depth_error"]]; (t0, p), _, _ = solve([(1, r["dip_number"]) for r in q], [r["dip_time_btjd"] for r in q], [1440 ** 2 / (r["time_error_min"] ** 2 + 1) for r in q])
check("true period if the two stars take turns (days)", 2 * p, 2.93616, 5e-6)
hours = lambda t: ((t - t0 + p / 2) % p - p / 2) * 24


def length(year):
    a = [(r["year"], r["length_h"]) for r in D]
    if year <= a[0][0] or year >= a[-1][0]:
        return a[0][1] if year <= a[0][0] else a[-1][1]
    for (y0, l0), (y1, l1) in zip(a, a[1:]):
        if y0 <= year <= y1:
            return l0 + (l1 - l0) * (year - y0) / (y1 - y0)


O = [r for r in table("atlas_toi3908.csv") if r["filter"] == "o"]; groups = {}
check("ATLAS images in the table", len(table("atlas_toi3908.csv")), 978, 0); check("share of the orange images with the star at or above the saturation level (percent)", 100 * sum(r["peak_over_saturation"] >= 1 for r in O) / len(O), 42, .6)
for r in O:
    r["year"] = 2000 + (r["btjd"] + 5455) / 365.25; r["h"] = hours(r["btjd"]); r["group"] = r["image"][:2] + str(int(r["year"])); groups.setdefault(r["group"], []).append(r)
for g in groups.values():
    out = [r["light"] for r in g if abs(r["h"]) > 1.6]
    for r in g:
        r["y"] = 100 * r["light"] / median(out) if len(out) >= 6 else None
O = [r for r in O if r["y"] is not None]; sd = 1.4826 * median([abs(r["y"] - 100) for r in O if abs(r["h"]) > 1.6]); O = [r for r in O if abs(r["y"] - 100) < 6 * sd + 3]


def depth(rows):
    """One level per telescope and year, one dip for all: (group, shape, light, weight)."""
    s = {}
    for g, x, y, w in rows:
        a = s.setdefault(g, [0.] * 5); a[0] += w; a[1] += w * x; a[2] += w * y; a[3] += w * x * x; a[4] += w * x * y
    d = sum(a[3] - a[1] ** 2 / a[0] for a in s.values()); return -sum(a[4] - a[1] * a[2] / a[0] for a in s.values()) / d if d > 1e-9 else 0.


def atlas(first, last, peak=9., resamples=400):
    q = [r for r in O if first <= r["year"] < last and r["peak_over_saturation"] < peak]; L = max(length(sum(r["year"] for r in q) / len(q)), 1.5); nights, inside = {}, []
    for r in q:
        x = dip(r["h"], L, .3 * L); nights.setdefault(math.floor(r["btjd"] + .5), []).append((r["group"], x, r["y"], 1 / ((100 * r["error_of_field_stars"]) ** 2 + .64)))
        if x > .5:
            inside.append(r["year"])
    N, rng = list(nights.values()), random.Random(1); v = [depth([x for n in rng.choices(N, k=len(N)) for x in n]) for _ in range(resamples)]; m = sum(v) / len(v)
    return depth([x for n in N for x in n]), (sum((x - m) ** 2 for x in v) / len(v)) ** .5, sum(inside) / len(inside)


Q = {}
for a, b, x, e in ((2016, 2022, .43, .22), (2022, 2024, 1.83, .40), (2024, 2027, 4.64, .48), (2016, 2020, .44, .34), (2020, 2022, .42, .32), (2022, 2023, 1.44, .32), (2023, 2024, 2.8, 1.0), (2024, 2025, 3.1, .5), (2025, 2027, 5.3, .6)):
    Q[a, b] = atlas(a, b); check(f"ATLAS depth {a} to {b - 1} (percent)", Q[a, b][0], x, .051); check("  its error", Q[a, b][1], e, .06 if e < .9 else .15)
z = [Q[k][:2] for k in ((2016, 2022), (2022, 2024), (2024, 2027))]; m = mean(*zip(*z))[0]; check("ATLAS alone: chi-square of a constant depth, 2 degrees of freedom", sum(((v - m) / e) ** 2 for v, e in z), 65, 8)
for (a, b), x in (((2016, 2022), .2), ((2022, 2024), 1.8), ((2024, 2027), 4.6)):
    check(f"  {a} to {b - 1} without the images at or above the saturation level", atlas(a, b, 1., 2)[0], x, .051)
g = [r for r in table("gaia_photometry.csv") if r["band"] == "g"]; f = [r["light_percent"] for r in g]; sd = spread(f); u = max(sd ** 2 - median([r["error_percent"] for r in g]) ** 2, .0009) ** .5
g = [r for r in g if abs(r["light_percent"] - 100) < 6 * max(math.hypot(r["error_percent"], u), sd)]; v, e, _ = solve([(1, -dip(hours(r["btjd"]), 1.5, .45)) for r in g], [r["light_percent"] for r in g], [1 / (r["error_percent"] ** 2 + u * u) for r in g])
check("Gaia G depth 2014 to 2018 (percent)", v[1], .2, .051); check("  its error", e[1], .4, .051); check("the star's own scatter in Gaia G (percent)", sd, .7, .051)

# 3. what eclipses
A, V = table("gaia_orbits.csv"); J = 2457936.875 - 2457000; rad = math.radians


def anomaly(t, o):
    """True anomaly at time t on one of Gaia's orbits."""
    e, M = o["eccentricity"], 2 * math.pi * (((t - J - o["periastron_days_from_J2017.5"]) / o["period_d"]) % 1); E = M
    for _ in range(80):
        E = M + e * math.sin(E)
    return 2 * math.atan2(math.sqrt(1 + e) * math.sin(E / 2), math.sqrt(1 - e) * math.cos(E / 2))


e2, si = A["eccentricity"], math.sin(rad(A["inclination_deg"])); a1 = V["velocity_km_s"] * A["period_d"] * 86400 * math.sqrt(1 - e2 ** 2) / 2 / math.pi / 1.495978707e8 / si; m1 = .95; m2 = 1.
for _ in range(300):
    m2 = (a1 ** 3 / (A["period_d"] / 365.25) ** 2 * (m1 + m2) ** 2) ** (1 / 3)
check("mass of the companion (Sun = 1)", m2, 1.2, .05); check("  its share of Gaia's light (percent)", 100 * m2 / (m1 + m2) * (1 - A["photocentre_mas"] / A["parallax_mas"] / a1), 11, .5)
W = table("velocities.csv"); w0 = rad(V["arg_periastron_deg"]); best = None
for k in range(21):
    X = [(1, math.cos(anomaly(r["time_btjd"], V) + w0) + V["eccentricity"] * math.cos(w0), math.sin(2 * math.pi * (r["time_btjd"] - T0) / P), math.cos(2 * math.pi * (r["time_btjd"] - T0) / P)) for r in W]
    s2 = [r["error_km_s"] ** 2 + (k / 2) ** 2 for r in W]; v, e, c = solve(X, [r["velocity_km_s"] for r in W], [1 / s for s in s2]); lik = c + sum(map(math.log, s2)); best = min(best or (lik, v, e), (lik, v, e))
check("swing of the bright star with the dips plus twice its error (km/s), quoted as below 2", math.hypot(*best[1][2:]) + 2 * max(best[2][2:]), 1.8, .2)
q = [r for r in D if r["time_error_min"] < 6]; own = []
for r in q:
    n = anomaly(r["dip_time_btjd"], A); own.append(a1 * si * 8.31675 * (1 - e2 ** 2) / (1 + e2 * math.cos(n)) * math.sin(n + w0) / 1440)
for lab, k, want, tol in (("a steady clock", 0, 4, .3), ("the bright star's orbit", 1, 33, .6), ("the companion's orbit", -m1 / m2, 5, .3)):
    check(f"dip times against {lab}, light travel alone: chi-square for 4", solve([(1, r["dip_number"]) for r in q], [r["dip_time_btjd"] - k * o for r, o in zip(q, own)], [1440 ** 2 / (r["time_error_min"] ** 2 + .25) for r in q])[2], want, tol)
check("shift of the dips by the pull of the third star, usual size (minutes)", (2 * p) ** 2 / A["period_d"] / 2 / math.pi * m1 / (1.18 + m1) * (1 - e2 ** 2) ** -1.5 * 1440, 4, .1)
odd = {}
for r in D[2:]:
    late = (r["dip_time_btjd"] - r["dip_number"] * P - T0) * 24; L = r["length_h"]; one = ([], [])
    for n in sorted({x["dip_number"] for x in light if x["sector"] == r["sectors"]}):
        k = [x for x in light if x["sector"] == r["sectors"] and x["dip_number"] == n and x["error_ppm"] < 2.5e4 and abs(x["hours_from_expected_dip"] - late) < 1.7 * L]
        s = [sum(dip(x["hours_from_expected_dip"] - late + z * x["cadence_min"] / 60, L, .35 * L) for z in (-.4, -.2, 0, .2, .4)) / 5 for x in k]
        if sum(s) >= 1.2 and sum(x < .05 for x in s) >= 2:
            one[int(n) % 2].append(solve([(1, -x) for x in s], [x["change_ppm"] / 1e4 for x in k], [1.] * len(k))[0][1])
    m = [sum(v) / len(v) for v in one]; s = (sum((x - a) ** 2 for v, a in zip(one, m) for x in v) / (len(one[0]) + len(one[1]) - 2)) ** .5; odd[r["sectors"]] = (m[0] - m[1], s * (1 / len(one[0]) + 1 / len(one[1])) ** .5)
for lab, secs, x, e in (("2022", (49, 50), .03, .02), ("2024", (76, 77), .25, .04)):
    v = mean(*zip(*[odd[s] for s in secs])); check(f"{lab}: every second dip is deeper by (percent of the light)", v[0], x, .0051); check("  its error", v[1], e, .0051)

# 4. what the fitted geometry gives (radius, share of the light, tilt in 2022, yearly change: from check_all.py)
R, share, tilt, rate, mass, full = .567, 16.7, 4.81, -.794, 1.18, 2 * p; a = (mass * (full / 365.25) ** 2) ** (1 / 3) / 4.6491e-3 / R


def covered(d):
    """Share of a limb-darkened star behind an equal star at centre distance d (in stellar radii)."""
    top = low = 0.
    for i in range(60):
        r = (i + .5) / 60; mu = math.sqrt(1 - r * r); w = (1 - .25 * (1 - mu) - .30 * (1 - mu) ** 2) * r; low += w; top += w * math.acos(min(1, max(-1, (d * d + r * r - 1) / (2 * max(d, 1e-6) * r)))) / math.pi
    return top / low


model = lambda year: share / 2 * covered(a * math.sin(rad(abs(tilt + rate * (year - 2022)))))
for year, x, tol in ((2019.73, .23, .10), (2020.25, .40, .06), (2022.22, 1.88, .06), (2024.22, 4.0, .08)):
    check(f"depth in the model in {year:.1f} against TESS (percent)", model(year), x, tol)
edge = math.degrees(math.asin(2 / a)); top = 2022 - tilt / rate; check("tilt in 2019.7 (degrees)", tilt + rate * (2019.73 - 2022), 6.6, .051); check("tilt in 2024.2 (degrees)", tilt + rate * (2024.22 - 2022), 3.0, .051)
check("eclipses began (year)", top + edge / rate, 2019.1, .1); check("deepest (year)", top, 2028.1, .1); check("end for a steady tilt (year)", top - edge / rate, 2037, .15); check("greatest depth (percent)", model(top), 8.4, .1); check("depth in the middle of 2027 (percent)", model(2027.5), 7.9, .15)
g1, g2 = mass / 4 * math.sqrt(mass * (mass * (full / 365.25) ** 2) ** (1 / 3)), mass * m1 / (mass + m1) * math.sqrt((mass + m1) * ((mass + m1) * (A["period_d"] / 365.25) ** 2) ** (1 / 3) * (1 - e2 ** 2))
base = .75 * m1 / (mass + m1) * 2 * math.pi * full / A["period_d"] ** 2 * (1 - e2 ** 2) ** -1.5 * 365.25 * 180 / math.pi; sweep = {j / 2: base * math.cos(rad(j / 2)) * math.sin(rad(j / 2)) for j in range(1, 180)}; able = [j for j, s in sweep.items() if s >= -rate]
check("largest tilt rate that the third star can cause (degrees a year)", max(sweep.values()), 1.2, .051); check("the measured rate needs an angle between the orbits of at least (degrees)", min(able), 20, 1.6); check("  and at most", max(able), 70, 1.6)
X = [Q.get(k) or atlas(*k) for k in ((2016, 2020), (2020, 2022), (2022, 2023), (2023, 2024), (2024, 2025), (2025, 2026), (2026, 2027))]; X = [(d, max(e, .3), model(y)) for d, e, y in X]; k = sum(d * m / e ** 2 for d, e, m in X) / sum((m / e) ** 2 for d, e, m in X)
check("ATLAS depth over the depth expected from TESS alone", k, .80, .025); check("  its error", sum((m / e) ** 2 for d, e, m in X) ** -.5, .07, .01); check("  chi-square, 6 degrees of freedom", sum(((d - k * m) / e) ** 2 for d, e, m in X), 3.2, .8)
print("ALL QUOTED NUMBERS REPRODUCED" if not bad else "DIFFERENT: %s" % bad)
sys.exit(bool(bad))
