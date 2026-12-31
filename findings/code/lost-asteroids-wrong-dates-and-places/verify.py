"""Offline check: recounts the numbers of the entry from the attached tables. Standard library only."""
import csv, json, math, os, statistics as st
from collections import Counter

HERE = os.environ.get("OUT", os.path.dirname(os.path.abspath(__file__))); read = lambda n: list(csv.DictReader(open(os.path.join(HERE, n + ".csv"), newline="")))
O, Q, P, S, C, D, L = map(read, ("objects", "not_counted", "positions", "plates", "controls", "changes", "linked")); J = json.load(open(os.path.join(HERE, "counts.json"))); bad = []; rad = math.radians


def say(name, got, want):
    print(("ok    " if got == want else "WRONG ") + f"{name}: {got}" + ("" if got == want else f"   expected {want}")); bad.extend([name] if got != want else [])


def day(s):
    """Julian date of 'YYYY MM DD.ddddd'"""
    y, m, d = s.split(); y, m, d = int(y), int(m), float(d); a = (14 - m) // 12; y, m = y + 4800 - a, m + 12 * a - 3; return math.floor(d) + (153 * m + 2) // 5 + 365 * y + y // 4 - y // 100 + y // 400 - 32045.5 + d % 1


def angle(s): g = -1 if s[0] == "-" else 1; return g * sum(float(x.strip("+-")) / 60 ** k for k, x in enumerate(s.split()))


def apart(a, d, a2, d2):
    """arcsec between two places in degrees"""
    a, d, a2, d2 = map(rad, (a, d, a2, d2)); h = math.sin((d2 - d) / 2) ** 2 + math.cos(d) * math.cos(d2) * math.sin((a2 - a) / 2) ** 2; return math.degrees(2 * math.asin(math.sqrt(h))) * 3600


def precess(a, d, y0, y1):
    """IAU 1976: from the equinox of year y0 to that of year y1"""
    u, t = (y0 - 2000) / 100, (y1 - y0) / 100; w = 2306.2181 + 1.39656 * u; z = (w * t + .30188 * t * t + .017998 * t ** 3) / 3600; e = (w * t + 1.09468 * t * t + .018203 * t ** 3) / 3600; h = rad(((2004.3109 - .8533 * u) * t - .42665 * t * t - .041833 * t ** 3) / 3600)
    a, d = rad(a + z), rad(d); x, y, q = math.cos(h) * math.cos(d) * math.cos(a) - math.sin(h) * math.sin(d), math.cos(d) * math.sin(a), math.sin(h) * math.cos(d) * math.cos(a) + math.cos(h) * math.sin(d); return math.degrees(math.atan2(y, x)) + e, math.degrees(math.asin(q))


def fit(rows, deg, at):
    """least squares: a polynomial of the place on the plate through the errors of rows; its value at another place"""
    f = lambda r: [float(r["degrees_east"]) ** a * float(r["degrees_north"]) ** b for a in range(deg + 1) for b in range(deg + 1 - a)]; A = [f(r) for r in rows]; n = len(A[0]); out = []
    for k in ("arcsec_east", "arcsec_north"):
        M = [[sum(r[i] * r[j] for r in A) for j in range(n)] + [sum(r[i] * float(q[k]) for r, q in zip(A, rows))] for i in range(n)]
        for i in range(n):
            j = max(range(i, n), key=lambda j: abs(M[j][i])); M[i], M[j] = M[j], M[i]; M[i] = [v / M[i][i] for v in M[i]]
            for q in range(n):
                if q != i: M[q] = [v - M[q][i] * w for v, w in zip(M[q], M[i])]
        out.append(sum(c * M[i][n] for i, c in enumerate(f(at))))
    return out


kind = {o["lost_object"]: o for o in O}; mine = [p for p in P if p["counted"] == "1"]; num = lambda r, k: float(r[k]); med = lambda v: round(st.median(v), 1)

print("--- the search"); say("lost designations, with a finely printed place, positions, units", (J["lost"], J["designations"], J["positions"], J["units"]), (9144, 7786, 12525, 8482)); say("asteroids at the printed date, at other dates; dates looked at", (J["asteroids_printed_date"], J["asteroids_other_dates"]), (1319372, 562439))

print("--- lost asteroids that are known ones"); w = Counter(o["what_is_wrong"] for o in O); say("found, asteroids, positions, observatories", (len(O), len({o["asteroid"] for o in O}), len(mine), len({o["observatory"] for o in O})), (134, 133, 314, 30)); say("not counted: only some of the positions fit, other reasons", (sum("only some" in o["why_not_counted"] for o in Q), sum("only some" not in o["why_not_counted"] for o in Q)), (8, 4))
print("    what is wrong: objects, positions, median arcsec off as printed and corrected, by chance"); ctl = {r["what_is_wrong"]: float(r["mean_of_20_control_skies"]) for r in C}
for k, want in {"one day": (29, 61, 653.2, 1.7, .05), "one or two months": (19, 44, 23129.6, 1.4, 0), "ten or twenty days": (8, 14, 5725.4, 2.5, 0), "other date": (6, 7, 6943.9, 2.1, 0), "years": (1, 1, 14967.1, 1.5, 0), "half an exposure": (1, 4, 10.3, 1.1, None), "precession over 50 years": (17, 63, 2477.2, 1.1, .15),
                "precession over 25 years": (1, 2, 1252.6, 5.5, .1), "right ascension off (Palomar)": (26, 62, 74.9, 74.9, None), "distorted plate (Caussols)": (16, 40, 60.1, 60.1, None), "as printed": (10, 16, 2.4, 2.4, .2)}.items():
    q = [p for p in mine if kind[p["lost_object"]]["what_is_wrong"] == k]; say("  " + k, (w[k], len(q), med(num(p, "arcsec_off_as_printed") for p in q), med(num(p, "arcsec_off_corrected") for p in q), ctl.get(k)), want)
say("wrong dates: objects, moved to a later, to an earlier date; by exactly one day later, earlier", (sum(o["days_to_add"] != "" for o in O), *(sum(f(float(o["days_to_add"])) for o in O if o["days_to_add"]) for f in (lambda x: x > 0, lambda x: x < 0, lambda x: x == 1, lambda x: x == -1))), (63, 37, 26, 15, 14))
sky = [sum(int(r["sky_%d" % k]) for r in C) for k in range(1, 21)]; say("all rules without the bad plates: found (with the partly fitting ones and those linked since June), in each displaced sky, mean", (sum(int(r["found"]) for r in C), sorted(sky), st.mean(sky)), (114, [0] * 11 + [1] * 8 + [2], .5))

print("--- the arithmetic, done again")
say("corrected date minus printed date isn't the change", sum(abs(day(p["corrected_date"]) - day(p["printed_date"]) - float(kind[p["lost_object"]]["days_to_add"])) > 2e-5 for p in mine if p["corrected_date"] and kind[p["lost_object"]]["days_to_add"]), 0)


def distance(p):
    a, d = angle(p["printed_ra"]) * 15, angle(p["printed_dec"]); e = kind[p["lost_object"]]["precession_to_apply"]; return apart(*(precess(a, d, *map(float, e.split(" to "))) if e else (a, d)), num(p, "horizons_ra"), num(p, "horizons_dec"))


say("distances from the place of JPL Horizons that differ from the table by more than 0.2 arcsec", sum(abs(distance(p) - num(p, "arcsec_off_corrected")) > .2 for p in mine), 0)
q = [p for p in mine if kind[p["lost_object"]]["days_to_add"]]; say("wrong dates: median distance as printed and corrected", tuple(med(num(p, k) for p in q) for k in ("arcsec_off_as_printed", "arcsec_off_corrected")), (2368.7, 1.8))
q = sorted(num(p, "arcsec_off_corrected") for p in mine if "(" not in kind[p["lost_object"]]["what_is_wrong"]); say("dates, precession, as printed: median, nine in ten, largest distance", (round(st.median(q), 1), round(q[int(.9 * len(q))], 1), q[-1]), (1.4, 5.5, 10.3))

print("--- plates with wrong places"); r = [s for s in S if s["observatory"] == "675"]; far = lambda s: abs(num(s, "arcsec_east")) > 8; say("Palomar: known asteroids, more than 8 arcsec off in right ascension, more than 8 in declination", (sum(not s["lost_object"] for s in r), sum(not s["lost_object"] and far(s) for s in r), sum(not s["lost_object"] and abs(num(s, "arcsec_north")) > 8 for s in r)), (245, 144, 3))
say("  lost objects: largest error in declination", max(abs(num(s, "arcsec_north")) for s in r if s["lost_object"]), 3.8); say("  units found, by chance", (J["palomar_units"], round(J["palomar_units_by_chance"], 2)), (32, .1)); worst = 0
beyond = {o["lost_object"]: [] for o in O if "Palomar" in o["what_is_wrong"]}
for d in {s["date"] for s in r}:
    top = max(abs(num(s, "arcsec_east")) for s in r if s["date"] == d and not s["lost_object"]); [beyond[s["lost_object"]].append(abs(num(s, "arcsec_east")) > top) for s in r if s["date"] == d and s["lost_object"] in beyond]
say("  lost objects, of them farther off in right ascension than every known asteroid of the plate (of each plate)", (len(beyond), sum(all(x) for x in beyond.values())), (26, 15)); plates = {}
for d in sorted({s["date"] for s in S if s["observatory"] == "010"}):
    r = [s for s in S if s["observatory"] == "010" and s["date"] == d and (s["lost_object"] in kind or not s["lost_object"])]; n = len(r); plates[d] = sum(math.hypot(num(s, "arcsec_east"), num(s, "arcsec_north")) > 5 for s in r if not s["lost_object"])
    for s in r:
        if s["lost_object"]: e = fit([x for x in r if x is not s], 3 if n > 13 else 2 if n > 7 else 1, s); x = math.hypot(e[0] - num(s, "arcsec_east"), e[1] - num(s, "arcsec_north")); worst = max(worst, abs(x - num(kind[s["lost_object"]], "arcsec_from_where_the_others_put_it")))
say("Caussols: distance from the place that the other objects of the plate predict: largest difference from the table below 3 arcsec", worst < 3, True); v = sorted(num(o, "arcsec_from_where_the_others_put_it") for o in O if "Caussols" in o["what_is_wrong"]); say("  median, within 8 arcsec, farther", (round(st.median(v), 1), sum(x < 8 for x in v), [x for x in v if x >= 8]), (2.1, 15, [23.9]))
say("  plates with lost objects that are counted: known asteroids more than 5 arcsec off", [plates[d] for d in sorted({s["date"] for s in S if s["observatory"] == "010" and s["lost_object"] in kind})], [31, 10, 8, 6, 2, 4])
v = sorted(num(o, "arcsec_from_where_the_others_put_it") for o in O if o["what_is_wrong"] == "as printed" and o["known_asteroids_of_the_plate"]); say("as printed: objects with known asteroids on the plate, median and largest distance from where these put it", (len(v), round(st.median(v), 1), v[-1]), (10, 1.5, 5.5))

print("--- evidence"); has = lambda t: sum(t in o["evidence"] for o in O); say("place alone is enough, another night, same change for another lost object, first name, measured twice, plate", tuple(map(has, ("place", "another night", "another lost object", "first reported", "same measurement", "known asteroids"))), (79, 20, 32, 25, 15, 42))
say("other known asteroids stand right at exactly the corrected time: objects, on another of the dates tried by chance", (sum(o["known_asteroids_right_at_the_corrected_time"] != "" for o in O), J["witness_on_another_date_by_chance"]), (20, 0))
more = lambda o: bool(o["known_asteroids_right_at_the_corrected_time"] or o["plate_list_at_the_corrected_time"] or o["that_is_today"] == o["asteroid"] or any(t in o["evidence"] for t in ("another night", "another lost object", "same measurement")))
say("something else than place and motion speaks for the change: wrong dates, wrong conversions", tuple((sum(map(more, q)), len(q)) for q in ([o for o in O if o["days_to_add"]], [o for o in O if o["precession_to_apply"]])), ((53, 63), (18, 18)))
q = [o for o in O if o["days_to_add"] and (o["plate_list_at_the_printed_time"] or o["plate_list_at_the_corrected_time"])]; say("wrong dates and the observatory's own list of plates: objects with a plate at the corrected time, at the printed time; observatories with a list: objects, with a plate on another date by chance", (sum(o["plate_list_at_the_corrected_time"] != "" for o in q), sum(o["plate_list_at_the_printed_time"] != "" for o in q), J["redated_objects_with_a_plate_list"], round(J["with_a_plate_on_another_date_by_chance"], 2)), (9, 0, 20, .05)); say("  nights of these objects", len({(o["observatory"], o["corrected_date"][:10]) for o in q}), 6)
say("  plate times: objects for which the corrected time is the start, middle or end of the exposure within a minute", sum(num(o, "minutes_from_start_middle_or_end_of_the_exposure") < 1 for o in q if o["plate_list_at_the_corrected_time"]), 7)
say("right dates: objects with a plate at the printed time: Palomar, as printed", tuple(sum(o["plate_list_at_the_printed_time"] != "" and k in o["what_is_wrong"] for o in O) for k in ("Palomar", "as printed")), (26, 3)); q = [o for o in O if o["that_is_today"]]; say("first reported as an asteroid that has a number today: objects, it is the one found here, found without the help of the name", (len(q), sum(o["that_is_today"] == o["asteroid"] for o in q), sum(o["that_is_today"] == o["asteroid"] and (float(o["expected_by_chance"]) < 1e-4 or "place" in o["evidence"]) for o in q)), (28, 25, 19))
q = {(o["observatory"], o["printed_date"]): o for o in O if o["moon_height_printed"]}.values(); bright = lambda o, k: num(o, "moon_height_" + k) > 0 and num(o, "moon_percent_lit_" + k) > 60; say("dates moved by more than a day: plates, with a bright Moon in the sky at the printed date, at the corrected date", (len(q), sum(bright(o, "printed") for o in q), sum(bright(o, "corrected") for o in q)), (25, 5, 0))
say("  of these plates, moved by about one or two months, which hardly changes the Moon", sum(min(abs(abs(float(o["days_to_add"])) - 29.53 * k) for k in (1, 2)) < 2.5 for o in q), 14); say("magnitude: predicted minus noted, objects, median, more than 2 apart", (len(m := [num(o, "magnitude_minus_noted") for o in O if o["magnitude_minus_noted"]]), med(m), sum(abs(x) > 2 for x in m)), (75, -.4, 1)); say("positions with a star brighter than 18 within 3 arcsec", sum(p["star_brighter_than_18_within_3_arcsec"] == "1" for p in mine), 0)
say("linked by the Minor Planet Center since June: found here, to the same asteroid, to another", (len(L), sum(l["found_here"] == l["linked_by_the_minor_planet_center_to"] for l in L), sum(l["found_here"] not in ("", l["linked_by_the_minor_planet_center_to"]) for l in L)), (17, 15, 0))

print("--- what it gives"); q = sorted(((num(o, "years_before_it"), o["asteroid"]) for o in O if o["years_before_it"]), reverse=True); good = {o["asteroid"] for o in O if "(" not in o["what_is_wrong"] and num(o, "arcsec_off_corrected") < 5}; g = [x for x in q if x[1] in good]; say("older than any position that JPL uses: objects within 5 arcsec after the change (without the bad plates), by more than ten years, the most", (len(g), sum(x[0] > 10 for x in g), g[0]), (15, 13, (38.2, "2017 MC8"))); say("lines that aren't the same in the live database", sum(o["lines_unchanged_today"] != "1" for o in O), 0)

q = [o for o in O if o["days_to_add"] in ("1", "-1") and abs(num(o, "further_minutes_that_would_fit_best")) < 20]; w = [max(1.5, num(o, "error_of_these_minutes")) ** -2 for o in q]; x = [num(o, "further_minutes_that_would_fit_best") * float(o["days_to_add"]) for o in q]
say("one day: minutes by which the change differs from 24 hours (without 1992 TY1 and TZ1), error", (round(sum(a * b for a, b in zip(w, x)) / sum(w), 1), round(sum(w) ** -.5, 1)), (-.7, .4))
print("--- the chart"); v = {int(d["days_added"]): (int(d["lost_objects"]), num(d, "by_chance")) for d in D}; peak = (-31, -30, -20, -10, -1, 1, 10, 20, 30, 31); say("lost objects that fit when so many days are added", [v[k][0] for k in peak], [2, 4, 1, 1, 10, 13, 2, 1, 7, 0]); say("  all other days but 0: per day, by chance per day", (round(st.mean(v[k][0] for k in v if k and k not in peak), 2), round(st.mean(v[k][1] for k in v if k), 2)), (.04, .04))

print("\nall numbers agree" if not bad else f"\n{len(bad)} numbers differ: {bad}"); raise SystemExit(bool(bad))
