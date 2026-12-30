"""Counts the numbers of this follow-up again from the tables beside it. Plain Python, no packages, about a second.
python3 check.py            prints every number and says at the end whether all agree with the text
python3 check.py --chart    also writes chart.csv, the points of the chart

How a number is made: for one star and one range of colors, a smooth curve over the colors (the logarithm of the light against the
logarithm of the color, second degree) is fitted to all visits, with one level for each visit. The ratio of two levels is divided by
the middle value of the same ratio of the 13 steady stars. Their scatter is part of the error."""
import csv
import math
import sys
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
PAGE = HERE.parents[3] / "code" / "gaia-dr3-5998117099570465152-recurrent-infrared-outbursts"
SHORT, MIDDLE, LONG = (3.0, 3.8, "45"), (3.82, 4.40, "45"), (4.42, 5.0, "6")        # micrometers from, to, and SPHEREx's detectors
wrong = []


def table(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def say(what, counted, text):
    ok = str(counted) == str(text)
    if not ok:
        wrong.append(what)
    print("%-6s%s: %s%s" % ("" if ok else "WRONG", what, counted, "" if ok else "  (the text says %s)" % text))


def pm(value, error):
    return "%.2f ± %.2f" % (value + 1e-9, error + 1e-9)


def near(what, z, value, error, low=None, high=None):
    """the text was written with the full numbers. The table is rounded to 0.01 millijansky, so the third digit may differ a little"""
    ok = abs(z[0] - value) < 0.0075 and abs(z[1] - error) < 0.0075 and (low is None or abs(z[2] - low) < 0.0075 and abs(z[3] - high) < 0.0075)
    if not ok:
        wrong.append(what)
    print("%-6s%s: %.3f ± %.3f%s   (text: %.2f ± %.2f%s)" % ("" if ok else "WRONG", what, z[0], z[1], "" if low is None else ", steady stars %.3f to %.3f" % (z[2], z[3]),
                                                             value, error, "" if low is None else ", %.2f to %.2f" % (low, high)))


# ---------------------------------------------------------------- the fit
def invert(m):
    n = len(m)
    a = [row[:] + [float(i == j) for j in range(n)] for i, row in enumerate(m)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(a[k][i]))
        a[i], a[p] = a[p], a[i]
        a[i] = [x / a[i][i] for x in a[i]]
        for k in range(n):
            if k != i:
                a[k] = [x - a[k][i] * y for x, y in zip(a[k], a[i])]
    return [row[n:] for row in a]


def levels(rows, band, visit, times=1.0):
    """rows: (day, color, light, error, detector). visit: day -> 0, 1, 2 or None. times: the light of visit 0 is multiplied by this (a test)"""
    rows = [r for r in rows if band[0] <= r[1] <= band[1] and r[4] in band[2] and visit(r[0]) is not None]
    v = [visit(r[0]) for r in rows]
    names = sorted(set(v))
    x = [math.log(r[1] / 4) for r in rows]
    y = [math.log(r[2] * (times if u == 0 else 1)) for r, u in zip(rows, v)]
    e = [math.hypot(r[3] / r[2], 0.03) for r in rows]
    base = [[float(u == n) for n in names] + [a, a * a] for u, a in zip(v, x)]
    use, n = [True] * len(rows), len(names) + 2
    for _ in range(3):                                   # pictures more than 5 errors off are left out, at most 1 in 10
        on = [i for i in range(len(rows)) if use[i]]
        inv = invert([[sum(base[i][j] * base[i][k] / e[i] ** 2 for i in on) for k in range(n)] for j in range(n)])
        right = [sum(base[i][j] * y[i] / e[i] ** 2 for i in on) for j in range(n)]
        co = [sum(a * b for a, b in zip(row, right)) for row in inv]
        off = [(b - sum(c * z for c, z in zip(co, row))) / s for b, row, s in zip(y, base, e)]
        limit = 5 * max(1.0, 1.4826 * median(abs(off[i]) for i in on))
        new = [abs(d) < limit for d in off]
        if sum(new) < 0.9 * len(rows):
            edge = sorted(abs(d) for d in off)[math.ceil(0.9 * len(rows)) - 1]
            new = [abs(d) <= edge for d in off]
        if new == use:
            break
        use = new
    stretch = max(1.0, sum(d * d for d, u in zip(off, use) if u) / max(sum(use) - n, 1))
    return dict(co=co, cov=[[z * stretch for z in row] for row in inv], names=names, count=[v.count(k) for k in names])


def ratio(q, up, down):
    """level of visit `up` over the mean of the visits `down`, and its error as a share"""
    w = [1.0 if k == up else -1 / len(down) if k in down else 0.0 for k in q["names"]] + [0.0, 0.0]
    n = range(len(w))
    return math.exp(sum(a * b for a, b in zip(w, q["co"]))), math.sqrt(sum(w[i] * q["cov"][i][j] * w[j] for i in n for j in n))


def light(q, visit, color):
    x = math.log(color / 4)
    return math.exp(q["co"][q["names"].index(visit)] + q["co"][-2] * x + q["co"][-1] * x * x)


def against(q, others, up, down):
    """-> factor, error, lowest and highest steady star"""
    o = [ratio(z, up, down)[0] for z in others]
    m = median(o)
    scatter = 1.4826 * median(abs(z / m - 1) for z in o)
    g, err = ratio(q, up, down)
    return g / m, g / m * math.hypot(err, scatter), min(o) / m, max(o) / m


def first_word(name, fits):
    """the first rule: is visit 2 (summer 2026) brighter than the mean of the two before?"""
    others = {k: z for k, z in fits.items() if k[0] == "C" and k != name}
    up, quiet, agree = [], [], []
    for b in (0, 1):
        o = [z[b] for z in others.values()]
        g, e, _, top = against(fits[name][b], o, 2, (0, 1))
        a, c = against(fits[name][b], o, 2, (0,)), against(fits[name][b], o, 2, (1,))
        up.append(g >= 1.2 and g - 1 >= 5 * e and g > top)
        quiet.append(g + 1.645 * e < 1.15)
        agree.append(abs(a[0] - c[0]) <= 3 * math.hypot(a[1], c[1]))
    return "can't tell" if not all(agree) else "has begun" if all(up) else "still quiet" if all(quiet) else "can't tell"


def second_word(q, others, share=None):
    """the second rule: brighter in early August 2025 (visit 0) than in February and March 2026 (visit 1)? The day-by-day condition is told in the README"""
    g, e, _, top = against(q, others, 0, (1,))
    c, ce, _, _ = against(q, others, 0, (2,))
    if g >= 1.25 and g - 1 >= 5 * e and g > top and c >= 1.10 and c - 1 >= 3 * ce and (share is None or share >= 0.75):
        return "yes"
    return "no" if g + 1.645 * e < 1.15 else "can't tell"


# ---------------------------------------------------------------- the numbers
def main():
    raw = table(HERE / "spherex_light.csv")
    D = {}
    for r in raw:
        if float(r["light_mjy"]) > 0 and float(r["good_share_of_middle"]) >= 0.7 and r["nonlinear_pixels"] == "0":
            D.setdefault(r["star"], []).append((float(r["day_mjd"]), float(r["wavelength_um"]), float(r["light_mjy"]), float(r["error_mjy"]), r["detector"]))
    steady = sorted(s for s in D if s[0] == "C")
    say("pictures of the star, steady stars", "%d, %d" % (len([r for r in raw if r["star"] == "target"]), len(steady)), "176, 13")
    days = sorted(r[0] for r in D["target"])
    say("first and last day (60886 is 30 July 2025, 61290 is 7 September 2026)", "%d, %d" % (days[0], days[-1]), "60886, 61290")
    theirs = [(float(r["day_mjd"]), r["detector"]) for r in raw if r["star"][0] == "C"]
    say("pictures of the star with at least one steady star in them", sum(any(abs(float(r["day_mjd"]) - t) < 0.0006 and r["detector"] == d for t, d in theirs) for r in raw if r["star"] == "target"), 172)

    print("\nThe fall, second rule: 4.42 to 5.00 micrometers, days up to 10 August 2025, February and March 2026, days up to 9 August 2026")
    early = lambda t: 0 if t < 60900 else 1 if 61041 <= t < 61200 else 2 if 61200 <= t < 61262 else None
    F = {s: levels(D[s], LONG, early) for s in D}
    others = [F[s] for s in steady]
    near("early August 2025 / February and March 2026", against(F["target"], others, 0, (1,)), 1.65, 0.08, 0.85, 1.06)
    near("early August 2025 / early August 2026", against(F["target"], others, 0, (2,)), 1.45, 0.06, 0.90, 1.02)
    near("early August 2026 / February and March 2026", against(F["target"], others, 2, (1,)), 1.14, 0.06, 0.94, 1.07)
    more = {s: light(F[s], 0, 4.7) - light(F[s], 1, 4.7) for s in ("target", "galaxy")}
    share = more["target"] / (more["target"] + more["galaxy"])
    say("share of the additional light that sits on the star", "%.2f" % share, "0.96")
    say("the word", second_word(F["target"], others, share), "yes")
    alone = {s: [F[z] for z in steady if z != s] for s in steady}
    count = lambda w: "%d yes, %d no" % (w.count("yes"), w.count("no"))
    say("test, 13 steady stars", count([second_word(F[s], alone[s]) for s in steady]), "0 yes, 13 no")
    say("test, their light of early August 2025 times 1.4", count([second_word(levels(D[s], LONG, early, 1.4), alone[s]) for s in steady]), "12 yes, 0 no")
    lowest = min(steady, key=lambda s: ratio(F[s], 0, (1,))[0])
    say("the steady star with the largest false change", lowest, "C09")

    print("\nThe same at 3.82 to 4.42 micrometers (looked at before the second rule was written)")
    F2 = {s: levels(D[s], (3.82, 4.42, "45"), early) for s in D}
    o2 = [F2[s] for s in steady]
    near("early August 2025 / February and March 2026", against(F2["target"], o2, 0, (1,)), 1.52, 0.04, 0.95, 1.03)
    near("early August 2026 / February and March 2026", against(F2["target"], o2, 2, (1,)), 1.16, 0.03, 0.97, 1.07)
    second = {(r["star"], r["grouping"], r["band_um"], int(float(r["first_day_mjd"]))): (float(r["light_over_quiet"]), float(r["error"])) for r in table(HERE / "second_measurement.csv")}
    say("second agent, 6 to 10 August 2025, 3.80 to 4.42", pm(*second["star", "weeks", "3.80-4.42", 60893]), "1.48 ± 0.03")
    say("second agent, 30 July 2025, 4.42 to 5.00", pm(*second["star", "weeks", "4.42-5.00", 60886]), "1.80 ± 0.09")
    say("second agent, 31 July to 9 August 2026, 3.80 to 4.42", pm(*second["star", "weeks", "3.80-4.42", 61252]), "1.15 ± 0.03")

    print("\nThe same color on 7 or 10 August and on 2 to 4 September 2025: later light / earlier light")
    pairs = {}
    for s in D:
        r = [z for z in D[s] if z[0] < 61041 and z[1] > 2.4]
        p = [(math.log(b[2] / a[2]), 1 / ((a[3] / a[2]) ** 2 + (b[3] / b[2]) ** 2)) for a in r for b in r if b[0] - a[0] > 10 and abs(a[1] - b[1]) < 0.006]
        total = sum(z[1] for z in p)
        pairs[s] = (math.exp(sum(a * b for a, b in p) / total), total ** -0.5, len(p))
        if s == "target":
            early_days = [int(a[0]) for a in r for b in r if b[0] - a[0] > 10 and abs(a[1] - b[1]) < 0.006]
            say("pairs from 7 August (60894), from 10 August (60897)", "%d, %d" % (early_days.count(60894), early_days.count(60897)), "4, 1")
    middle = median(pairs[s][0] for s in steady)
    scatter = 1.4826 * median(abs(pairs[s][0] / middle - 1) for s in steady)
    near("star, %d pairs, error with the scatter of the steady stars" % pairs["target"][2], (pairs["target"][0], pairs["target"][0] * math.hypot(pairs["target"][1], scatter)), 0.63, 0.04)
    say("steady stars", "%.2f to %.2f" % (min(pairs[s][0] for s in steady), max(pairs[s][0] for s in steady)), "0.97 to 1.09")

    print("\nSummer 2026, first rule: 31 July to 7 September 2026 against the two visits before")
    visit = lambda t: 0 if t < 61041 else 1 if t < 61200 else 2
    one = {s: (levels(D[s], SHORT, visit), levels(D[s], MIDDLE, visit)) for s in D}
    for b, name, text in ((0, "3.0 to 3.8", ((0.96, 0.03), (1.05, 0.03))), (1, "3.8 to 4.4", ((0.94, 0.03), (1.15, 0.04)))):
        o = [one[s][b] for s in steady]
        near(name + ", against the mean of both", against(one["target"][b], o, 2, (0, 1)), *text[0])
        near(name + ", against February and March 2026", against(one["target"][b], o, 2, (1,)), *text[1])
    say("the word", first_word("target", one), "can't tell")
    say("test, 13 steady stars still quiet", sum(first_word(s, one) == "still quiet" for s in steady), 13)

    print("\nDay by day (days.csv: light against the star's own quiet curve, not divided by the steady stars)")
    R = table(HERE / "days.csv")

    def mean(star, band, a, z):
        r = [(float(r["light_over_quiet"]), float(r["error"])) for r in R if r["star"] == star and r["band_um"] == band and a <= int(r["day_mjd"]) <= z]
        w = [1 / e ** 2 for _, e in r]
        return (sum(a * v for a, (v, _) in zip(w, r)) / sum(w), sum(w) ** -0.5) if r else None
    shift = []
    for band, a, z, day, text in (("4.42-5.00", 60886, 60886, "30 July 2025", "1.76 ± 0.04"), ("3.82-4.42", 60892, 60894, "5 to 7 August", "1.52 ± 0.03"), ("4.42-5.00", 60892, 60894, "5 to 7 August", "1.51 ± 0.04"),
                                  ("3.00-3.80", 60895, 60897, "8 to 10 August", "1.33 ± 0.03"), ("3.82-4.42", 60895, 60897, "8 to 10 August", "1.42 ± 0.03"), ("4.42-5.00", 60895, 60897, "8 to 10 August", "1.36 ± 0.06"),
                                  ("3.00-3.80", 60901, 60903, "14 to 16 August", "1.12 ± 0.03"), ("3.00-3.80", 60908, 60908, "21 August", "1.05 ± 0.06"), ("3.82-4.42", 60920, 60922, "2 to 4 September", "0.96 ± 0.04")):
        say(day + ", " + band, pm(*mean("star", band, a, z)), text)
        shift.append(abs(median(m[0] for m in (mean(s, band, a, z) for s in steady) if m) - 1))
    say("dividing by the steady stars would change these by at most, percent", "%.0f" % (100 * max(shift)), "3")
    say("2 to 4 September 2026, 3.82-4.42", pm(*mean("star", "3.82-4.42", 61285, 61287)), "1.03 ± 0.04")
    fall = {s: mean(s, "4.42-5.00", 60895, 60896)[0] / mean(s, "4.42-5.00", 60886, 60886)[0] for s in ["star"] + steady}
    say("8 and 9 August 2025 / 30 July, 4.42-5.00: the star falls further than every steady star", fall["star"] < min(fall[s] for s in steady), True)
    for band, text in (("3.00-3.80", "0.8"), ("3.82-4.42", "1.0"), ("4.42-5.00", "1.3")):
        z = [((float(r["light_over_quiet"]) - 1) / float(r["error"])) ** 2 for r in R if r["star"] in steady and r["band_um"] == band and int(r["day_mjd"]) < 60930]
        say("steady stars in summer 2025, %s: scatter over error" % band, "%.1f" % math.sqrt(sum(z) / len(z)), text)
    hot = lambda um: um ** -3 / (math.exp(14387.77 / um / 1680) - 1)           # light of 1,680 K, the page's color
    there = 0.76 * light(F["target"], 1, 4.7) * hot(3.4) / hot(4.7) / light(one["target"][0], 1, 3.4)
    say("30 July 2025 as it would look at 3.4 micrometers", "%.1f" % (1 + there), "1.6")
    say("share of the extra light left on 14 to 16 August", "%.1f" % ((mean("star", "3.00-3.80", 60901, 60903)[0] - 1) / there), "0.2")
    say("31 July to 9 August 2026, the three ranges", ", ".join("%.2f" % mean("star", b, 61252, 61261)[0] for b in ("3.00-3.80", "3.82-4.42", "4.42-5.00")), "1.08, 1.16, 1.19")

    print("\nOn WISE's scale at 4.6 micrometers")
    mag = lambda mjy: -2.5 * math.log10(mjy / 171787)
    quiet = mag(light(F["target"], 1, 4.6))
    known = {r["name"]: float(r["W2"]) for r in table(HERE / "controls.csv") if r["W2"]}
    offs = [mag(light(F[s], 1, 4.6)) - known[s] for s in steady]
    print("      steady stars, SPHEREx minus WISE: middle %.3f, %.3f to %.3f magnitudes" % (median(offs), min(offs), max(offs)))
    say("the star in February and March 2026", "%.1f" % quiet, "12.3")
    say("the star on 30 July 2025", "%.1f" % (quiet - 2.5 * math.log10(mean("star", "4.42-5.00", 60886, 60886)[0])), "11.7")
    if PAGE.exists():
        w2 = sorted((float(r["mjd"]), float(r["w2"])) for r in table(PAGE / "neowise_visits.csv") if r["star"] == "target")
        peak = [min(m for t, m in w2 if a < t < b) for a, b in ((57100, 57700), (58400, 59200), (59900, 60500))]
        say("the page's three quietest visits", "%.2f to %.2f" % tuple(sorted(m for _, m in w2)[-3::2]), "12.26 to 12.33")
        say("the tops of the bright phases of 2015, 2019 and 2023", ", ".join("%.2f" % m for m in peak), "11.27, 11.32, 11.26")
        visits = {}
        for r in table(PAGE / "neowise_visits.csv"):
            if r["w2"] and (59600 < float(r["mjd"]) < 59660 or 59760 < float(r["mjd"]) < 59820):
                visits.setdefault(r["star"], []).append((float(r["mjd"]), float(r["w2"]), float(r["e_w2"])))
        step = {s: 10 ** (0.4 * (min(v)[1] - max(v)[1])) for s, v in visits.items() if len(v) == 2}
        say("WISE at 4.6, August 2022 / February 2022", pm(step["target"], step["target"] * 0.921 * math.hypot(*(z[2] for z in visits["target"]))), "1.15 ± 0.04")
        others = [z for s, z in step.items() if s != "target"]
        say("the page's steady stars, same step", "%d, %.2f to %.2f" % (len(others), min(others), max(others)), "24, 0.93 to 1.02")
        seen = sorted(float(r["mjd"]) for r in table(PAGE / "spherex_photometry.csv") if r["star"] == "target")
        say("first SPHEREx picture in the page's table (60908 is 21 August 2025)", int(seen[0]), 60908)

    print("\nStar and galaxy side by side, in millijansky")
    say("the galaxy at 4.1 and 4.7", "%.1f, %.1f" % (light(F2["galaxy"], 1, 4.1), light(F["galaxy"], 1, 4.7)), "1.0, 0.7")
    say("the quiet star at 4.1 and 4.7", "%.1f, %.1f" % (light(F2["target"], 1, 4.1), light(F["target"], 1, 4.7)), "2.4, 2.0")
    say("the galaxy's share of both at 4.7, percent", "%.0f" % (100 * light(F["galaxy"], 1, 4.7) / (light(F["galaxy"], 1, 4.7) + light(F["target"], 1, 4.7))), "25")
    place = {r["name"]: (float(r["ra_2015"]), float(r["dec_2015"])) for r in table(HERE / "controls.csv")}
    (a, d), (g, h) = place["target"], place["galaxy"]
    say("distance of the galaxy, arcseconds", "%.0f" % (3600 * math.hypot((g - a) * math.cos(math.radians(d)), h - d)), "10")

    if "--chart" in sys.argv:
        names = {"3.00-3.80": "3.0 to 3.8 µm", "3.82-4.42": "3.8 to 4.4 µm", "4.42-5.00": "4.4 to 5.0 µm"}
        with open(HERE / "chart.csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["day_mjd", "light_over_quiet", "error", "color"])
            w.writerows([r["day_mjd"], r["light_over_quiet"], r["error"], names[r["band_um"]]] for r in R if r["star"] == "star")
    print("\n" + ("DON'T AGREE: " + "; ".join(wrong) if wrong else "All numbers agree."))


if __name__ == "__main__":
    main()
