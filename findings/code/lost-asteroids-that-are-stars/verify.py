"""Offline check: recounts the numbers of the entry from the attached tables. Standard library only."""
import csv, json, math, os, statistics as st

HERE = os.environ.get("OUT", os.path.dirname(os.path.abspath(__file__))); read = lambda n: list(csv.DictReader(open(os.path.join(HERE, n + ".csv"), newline="")))
S, R, C, M, T, O, D, G, W, F = map(read, ("stars", "rings", "classes", "magnitudes", "trails", "observatories", "decades", "groups", "motion", "filed_under")); I = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "left_out.csv"), newline=""))); J = json.load(open(os.path.join(HERE, "counts.json"))); bad = []; num = lambda r, k: float(r[k])


def say(name, got, want):
    print(("ok    " if got == want else "WRONG ") + f"{name}: {got}" + ("" if got == want else f"   expected {want}")); bad.extend([name] if got != want else [])


def angle(s): g = -1 if s[0] == "-" else 1; return g * sum(float(x.strip("+-")) / 60 ** k for k, x in enumerate(s.split()))


def apart(a, d, a2, d2):
    """arcsec between two places in degrees"""
    a, d, a2, d2 = map(math.radians, (a, d, a2, d2)); h = math.sin((d2 - d) / 2) ** 2 + math.cos(d) * math.cos(d2) * math.sin((a2 - a) / 2) ** 2; return math.degrees(2 * math.asin(math.sqrt(h))) * 3600


print("--- the objects"); say("lost, left out, looked at, positions, marks, trails, seen in one night since 1930", tuple(J[k] for k in ("lost", "left_out", "objects", "positions", "marks", "trails", "of_one_night")), (9144, 175, 7614, 12052, 8656, 2646, 6718)); say("  rows of left_out.csv, without an asteroid", (len(I), sum(not i["asteroid"] for i in I)), (175, 12)); say("  lost objects without a precise position", J["lost"] - J["left_out"] - J["objects"], 1355)
N = [s for s in S if num(s, "probability") >= .9]; say("named, all rows", (len(N), len(S)), (1539, 2238)); say("wrong ones expected among the named, mean probability", (round(sum(1 - num(s, "probability") for s in N)), round(st.mean(num(s, "probability") for s in N), 2)), (71, .95)); say("  the same in counts.json", (J["objects_above_09"], J["wrong_ones_expected"]), (1539, 71))
say("  named: marks of the object, marks on a star", {k: sum((t["marks"], t["marks_on_a_star"]) == k for t in N) for k in sorted({(s["marks"], s["marks_on_a_star"]) for s in N})}, {("1", "1"): 1494, ("2", "1"): 36, ("2", "2"): 8, ("3", "1"): 1})
say("  observatories, first and last", (len({s["observatory"] for s in N}), min((s["date"], s["lost_object"]) for s in N)[1], max((s["date"], s["lost_object"]) for s in N)[1]), (69, "1930 VC", "1992 WC10")); say("  most distant star; most distant fainter than G = 17", (max(num(s, "arcsec_from_the_mark") for s in S), max(num(s, "arcsec_from_the_mark") for s in S if num(s, "star_g") > 17.05)), (10., 3.)); say("  stars named twice", len(S) - len({s["gaia_dr3_star"] for s in S}), 0); one = [s for s in S if s["positions_in_the_mark"] == "1"]
say("distance of the star from the printed place differs from the table by more than 0.15 arcsec (marks with one position)", sum(abs(apart(angle(s["ra"]) * 15, angle(s["dec"]), num(s, "star_ra"), num(s, "star_dec")) - num(s, "arcsec_from_the_mark")) > .15 for s in one), 0)
b = [s for s in N if num(s, "star_g") < 9.5]; say("stars brighter than G = 9.5: objects, brightest", (len(b), min((num(s, "star_g"), s["lost_object"], num(s, "arcsec_from_the_mark")) for s in b)), (8, (6.4, "1988 RM14", .2))); b = [s for s in b if s["observatory"] == "010" and s["date"][:7] in ("1978 10", "1978 11")]; say("  of them on two nights at Caussols in 1978, brightest, faintest, largest distance", (len(b), min(num(s, "star_g") for s in b), max(num(s, "star_g") for s in b), max(num(s, "arcsec_from_the_mark") for s in b)), (6, 6.9, 9.3, 1.5))
q = [f for f in F if num(f, "arcmin_from_that_asteroid") < 60]; say("named objects once filed under an asteroid that has a number today; nearer than one degree to it", (len(F), len(q)), (217, 156)); say("  of the latter: star within one magnitude of the asteroid, by chance", (sum(abs(num(f, "star_g") - num(f, "its_magnitude_v")) < 1.05 for f in q), round(sum(num(f, "by_chance") for f in q))), (112, 83)); say("  not named", len({f["lost_object"] for f in F} - {s["lost_object"] for s in N}), 0)
say("  example: (222) Lucia, 1965 DF", next((f["that_is_today"], f["arcmin_from_that_asteroid"], f["its_magnitude_v"], f["star_g"]) for f in F if f["lost_object"] == "1965 DF"), ("222", "2.7", "14.8", "15.2"))

print("--- controls"); say("control places taken as the measured one: objects at 0.9 or more", J["same_at_control_places"], [0] * 12); say("  mean sum of the probabilities there; for the real places; difference", (round(st.mean(J["sum_at_control_places"])), J["sum_of_probabilities"], round(J["sum_of_probabilities"] - st.mean(J["sum_at_control_places"]), -2)), (34, 2044, 2000.))
say("classes of the real places used for the control places: objects at 0.9 or more, mean, largest", (round(st.mean(J["control_places_with_the_real_classes"])), max(J["control_places_with_the_real_classes"])), (68, 82)); say("classes of one half used for the other: marks at 0.9 or more, wrong ones expected, at control places", J["one_half_against_the_other"], [1478, 71, 67])
say("  the same classes used for the positions of numbered asteroids: named, percent of the positions", (J["numbered_asteroids_that_would_be_named"], round(100 * J["numbered_asteroids_that_would_be_named"] / 12379, 1)), (95, .8))
g = {r["group"]: r for r in G}; f = lambda t, *k: tuple(round(num(g[t], x), 1) for x in k); [say("  " + t, f(t, "objects", "marks", "marks_with_a_star", "by_chance"), w) for t, w in (("lost, one night, since 1930", (6718, 7000, 1877, 171.8)), ("lost, two nights, since 1930", (527, 1061, 164, 27.1)), ("lost, three or more nights, since 1930", (32, 225, 6, 5.6)), ("lost, before 1930", (337, 370, 11, 8.3)), ("lost, but found among the known asteroids (left_out.csv)", (162, 300, 4, 7.4)), ("first row, only objects with a noted daily motion", (218, 223, 62, 6.6)))]
say("stars of G 13 to 18 within 3 arcsec: lost, positions, stars, by chance", tuple(round(sum(num(r, k) for t, r in g.items() if t.startswith("lost") and "known" not in t)) for k in ("positions", "stars_within_3_arcsec", "stars_by_chance")), (12052, 1202, 95)); say("  numbered asteroids", f("numbered asteroids", "positions", "stars_within_3_arcsec", "stars_by_chance"), (12379, 88, 70.2))
w = {num(r, "share_of_the_motion_since_the_photograph"): num(r, "ln_likelihood") for r in W}; say("motion of the stars: number of stars; ln likelihood, year of the photograph against 2016; best share", (J["stars_that_moved"], w[1.], max(w, key=w.get)), (984, 17.6, .75))
say("probabilities of the classes, computed again", sum(abs(max(0, 1 - (num(c, "marks_at_control_places") + .15) / (num(c, "marks") + .15)) - num(c, "probability")) > .005 for c in C), 0)
f = lambda t: (lambda q: (sum(int(c["marks"]) for c in q), round(sum(num(c, "marks_at_control_places") for c in q))))([c for c in C if c["noted_magnitude"] == t and num(c, "to") <= .01]); say("star close by with the noted brightness: marks, by chance; without it", (f("fits"), f("doesn't fit")), ((1203, 62), (93, 50))); say("  G minus noted magnitude of the stars that chance doesn't explain: median, quartiles", J["star_minus_noted_median_quartiles"], [-.6, -1.2, 0.])

print("--- the chart"); f = lambda k, a, b: round(sum(num(r, k) for r in R if a < num(r, "arcsec") < b)); say("per 10,000 positions within 3 arcsec, between 25 and 40 arcsec: lost, chance, numbered", [tuple(f(k, a, b) for k in ("lost_objects", "by_chance", "numbered_asteroids")) for a, b in ((0, 3), (25, 40))], [(997, 79, 71), (8659, 8275, 6140)])
say("  times chance in the first arcsec, at 20 to 25 arcsec (mean): lost, numbered", [(num(R[0], k), round(st.mean(num(r, k) for r in R[20:25]), 2)) for k in ("lost_times_chance", "numbered_times_chance")], [(21.44, 1.01), (1.92, 1.03)])
say("stars brighter than G = 19 in excess of chance within 3, 10, 20 arcsec; percent of the positions", (J["excess_within_3_10_20_arcsec"], round(100 * J["excess_within_3_10_20_arcsec"][2] / J["positions"])), ([1352, 3513, 4509], 37))

print("--- what the marks look like"); q = {num(t, "position"): t for t in T if t["where"].startswith("across the trail")}; say("across the trail, within 1.5 arcsec of it: stars, by chance", (int(q[0]["stars"]), round(num(q[0], "by_chance"))), (465, 46)); q = {int(num(t, "position")): int(t["stars"]) for t in T if t["where"].startswith("another")}
say("trails with a star at one end (G below 18.5); with another star at the other end; the same with the trail turned, mean", (J["trails_with_a_star_at_an_end"], q[0], round(st.mean(n for t, n in q.items() if t))), (307, 34, 4)); q = {t["position"]: (int(t["stars"]), round(num(t, "by_chance"))) for t in T if t["where"].startswith("5 to 10")}; say("star 5 to 10 arcsec from a single position: along the ecliptic, across it (found, by chance)", (q["along"], q["across"]), ((910, 237), (380, 241)))

print("--- observatories"); x = {o["observatory"]: (int(o["marks"]), int(o["with_a_star"]), num(o, "by_chance")) for o in O}; [say("  " + c, x[c], w) for c, w in {"095": (2290, 738, 48.9), "046": (654, 196, 15.8), "805": (56, 38, 1.6), "381": (87, 43, 1.2)}.items()]

print("\nall numbers agree" if not bad else f"\n{len(bad)} numbers differ: {bad}"); raise SystemExit(bool(bad))
