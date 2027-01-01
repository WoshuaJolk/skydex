# Copyright (c) 2026 Mars Projects LLC. MIT License.
"""Counts the main numbers of the page, of its table and of README.md again from the files in this folder, and looks for
the sentences there.

    python count_again.py

Needs nothing but Python and the page itself, two folders up, and takes a few seconds. Each line: ok or DIFFERENT, the words on the page, and where the number
comes from. At the end: the numbers that these files cannot show.
"""
import csv
import math
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "..", "..", os.path.basename(HERE) + ".md")
if not os.path.exists(PAGE):
    sys.exit("The page is missing: %s\nThis program needs the folders as they are in https://github.com/dexes-org/skydex" % os.path.normpath(PAGE))


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if line[0] != "#"))


def positions(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader((line for line in f if line[0] not in "#!"), delimiter="|"))


def cell(text):
    """A cell of the table as a number and half a unit of its last digit."""
    text = text.strip("°")
    return float(text), 0.5 * 10 ** -len(text.partition(".")[2])


def table_check(lines, columns):
    """Every row of the table against the files. Where the file has more digits, a cell may differ by half a unit of its own last
    digit and half a unit of the last digit in the file, because the cells were rounded from values with more digits still."""
    bad, seen = [], 0
    for line in lines:
        cells = [c.strip() for c in line.strip("|").split("|")]
        name = re.match(r"EMv\d+", cells[0])[0]
        for (title, find), text in zip(columns, cells[1:]):
            want = find(name)
            if want is None:
                continue
            seen += 1
            if isinstance(want, str) and not re.fullmatch(r"-?[\d.]+", want):
                ok = want == text
            else:
                (have, half), (value, rest) = cell(text), cell(want)
                ok = abs(have - value) <= (half + rest if rest < half else 0) + 1e-9
            if not ok:
                bad.append("%s %s: %s on the page, %s in the files" % (name, title, text, want))
    return seen, bad


def chance(misfit, free):
    """How often chance gives a misfit this large or larger (free is even here)."""
    x, term, total = misfit / 2, 1.0, 1.0
    for k in range(1, free // 2):
        term *= x / k
        total += term
    return total * math.exp(-x)


def span(values, form="%.0f"):
    return form % min(values) + " to " + form % max(values)


page = re.sub(r"\]\([^)]*\)", "]", open(PAGE, encoding="utf-8").read().split("viewer_data:")[0] + open(PAGE, encoding="utf-8").read().split("\n---\n", 1)[1])
page = re.sub(r"[*†\[\]`]", "", page)
readme = re.sub(r"[*\[\]`]", "", open(os.path.join(HERE, "README.md"), encoding="utf-8").read())
orbits, mean = table("orbits.csv"), table("mean_orbits.csv")
mine = {code: positions("positions_%s.psv" % name) for code, name in (("W84", "blanco"), ("T14", "cfht"), ("T09", "subaru"))}
every = [r for rows in mine.values() for r in rows]
own = {r["name"]: r for r in mean if r["kind"].startswith("Cand")}
known = {r["name"]: r for r in mean if r["kind"].startswith("Known")}
others, tracklets = table("tracklet_positions.csv"), table("tracklets.csv")
distance = lambda r: math.hypot(float(r["east_arcsec"]), float(r["north_arcsec"]))
later = [r for r in others if float(r["years_after"]) > 1]
near = [r for r in later if distance(r) < 3]
miss = [r for r in later if distance(r) >= 3]
again = {r["object"] for r in near}
helped = {r["object"] for r in tracklets if "came with it" in r["used_for"] and "not needed" not in r["used_for"]}
unused, horizons, outside = table("unused_nights.csv"), table("horizons.csv"), table("outside_positions.csv")
left_out, places = table("nights_left_out.csv"), table("ephemeris_2027.csv")
january = {r["object"]: round(float(r["error_long_arcsec"]), 1) for r in places if r["date_utc"] == "2027-01-15"}
images = [r for r in table("images.csv") if r["position_is_given_for_this_exposure"] == "yes"]
sheppard = sum(r["program"] in ("2017A-0367", "2018A-0393", "2022A-246202") for r in images)
years = [int(r["last_year"]) - int(r["first_year"]) for r in orbits]
km = [float(r["width_km"]) for r in orbits]
groups = Counter(r["group"] for r in own.values())
backward = sum(float(r["mean_i_deg"]) > 90 for r in own.values())
turn = [2 * math.pi * math.sqrt((float(r["mean_a_million_km"]) * 1e6) ** 3 / 126712764.1) / 86400 / 365.25 for r in own.values()]
forward = sorted((-float(r["mean_a_million_km"]), n) for n, r in known.items() if float(r["mean_i_deg"]) < 90)
summed = defaultdict(lambda: [0, 0])
for r in unused:
    summed[r["object"]][0] += float(r["signal_found"]) * float(r["signal_expected"])
    summed[r["object"]][1] += float(r["signal_expected"]) ** 2
signal = [a / math.sqrt(b) for a, b in summed.values()]
made_up = 0
for r in orbits:
    period = float(r["period_days"])
    made_up += sum(min(30 * k % period, period - 30 * k % period) >= 10 for k in range(1, 21))
use = defaultdict(list)
for r in tracklets:
    use[r["object"]].append(r["used_for"])
began = {n for n in again if any("my first orbit over several years came with it" in u for u in use[n])}
then = {n for n in again - began if any("then used to look for further nights" in u for u in use[n])}
blind = table("left_out_seasons.csv")
tested = [r for r in blind if r["result"] in ("found", "not found")]
found = [r for r in tested if r["result"] == "found"]
clean = [r for r in tested if r["as_strong_of_20000"] == "0"]
could_fail = [r for r in tested if float(r["farthest_path_arcsec"]) >= 1]
passed = [r for r in could_fail if r["result"] == "found"]
good_ones = [r for r in table("known_objects.csv") if r["used"] == "yes"]
failed = [r["object"] + " " + r["first_night_utc"][:4] for r in tested if r["result"] == "not found"]
never = sorted({r["object"] for r in orbits} - {r["object"] for r in tested}, key=lambda n: int(n[3:]))
luck = sum(float(r["random_path_passes"]) for r in could_fail)
alone = sorted(again - began - then, key=lambda n: int(n[3:]))
theirs = [r for r in near if r["object"] in alone]
emv55 = [r for r in theirs if r["object"] == "EMv55"]
survey = {(r["object"], r["tracklet"]) for r in tracklets if (r["station"], r["program_code"]) in (("T09", "5"), ("269", "7"), ("568", "5"), ("807", "."))}
by_sheppard = {(r["object"], r["tracklet"]) for r in tracklets if (r["station"], r["program_code"]) in (("T09", "5"), ("269", "7"), ("807", "."))}
covered = {r["object"] for r in could_fail}
sure = sorted({r["object"] for r in tested} - covered, key=lambda n: int(n[3:]))
my_days = {(re.match(r"EMv\d+", r["trkSub"])[0], r["obsTime"][:10]) for r in every}
shared = [r for r in tracklets if int(r["positions_from_exposures_in_this_entry"]) > 0]
sigma = {n: a / math.sqrt(b) for n, (a, b) in summed.items()}
off = [float(r["distance_arcsec"]) for r in outside]
wide26 = [float(r["distance_arcsec"]) for r in outside if float(r["distance_arcsec"]) > 0.5]
carme = [r for r in known.values() if r["group"] == "Carme"]
inside = lambda r: all(min(float(k[c]) for k in carme) <= float(r[c]) <= max(float(k[c]) for k in carme) for c in ("mean_a_million_km", "mean_e", "mean_i_deg"))
edge = [n for n, r in own.items() if r["group"] == "Carme" and not inside(r)]
test = [(float(r["r_from"]), float(r["r_to"]), int(r["artificial_moons"]), int(r["found"])) for r in table("search_test.csv")]
asteroids = [float(r["distance_arcsec"]) for r in table("known_objects.csv") if r["used"] == "yes"]
paths = [math.hypot(float(r["east_arcsec"]), float(r["north_arcsec"])) for r in table("horizons_distances.csv")]
subaru = min((r for r in others if r["tracklet"] == "j1c017a"), key=lambda r: r["time_utc"])
place = re.search(r"at ([\d.]+), ([+-][\d.]+) degrees on", page)      # what JPL's Horizons answers, as the page gives it
dot = [float("%.5f" % float(subaru[k])) for k in ("ra_deg", "dec_deg")]      # the recorded dot, with the digits of the page
from_jpl = math.hypot((float(place[1]) - dot[0]) * math.cos(math.radians(dot[1])), float(place[2]) - dot[1]) * 3600
faint = [10 ** float(r["logSNR"]) for r in every]
elsewhere = [r for r in unused if int(r["days_to_orbit_night"]) > 120 and r["helped_to_find"] != "yes"]
days_of = defaultdict(set)
for r in every:
    days_of[re.match(r"EMv\d+", r["trkSub"])[0]].add(date.fromisoformat(r["obsTime"][:10]))
gaps = all(int(r["days_to_orbit_night"]) == min(abs((date.fromisoformat(r["night_utc"]) - d).days) for d in days_of[r["object"]]) for r in unused)
alone_there = all(abs((date.fromisoformat(r["night_utc"]) - date.fromisoformat(q["time_utc"][:10])).days) > 120 for r in elsewhere for q in others if q["object"] == r["object"])
due = {n: math.sqrt(sum(float(r["signal_expected"]) ** 2 for r in elsewhere if r["object"] == n)) for n in sorted({r["object"] for r in elsewhere}, key=lambda n: int(n[3:]))}
light = {n: sum(float(r["signal_found"]) * float(r["signal_expected"]) for r in elsewhere if r["object"] == n) / due[n] for n in due}
shown = [n for n in due if light[n] >= 3] if gaps and alone_there else []
share = 100 * sum(light[n] * due[n] for n in due) / sum(x * x for x in due.values())
fails = sum(int(r["as_strong_of_20000"]) for r in could_fail) / 20000
searched = lambda r: int(r["nights"]) - bool(r["night_not_searched_utc"])
expected = {n: math.sqrt(sum(float(r["signal_expected"]) ** 2 for r in unused if r["object"] == n)) for n in sigma}
least = min(sigma, key=lambda n: sigma[n] / expected[n])
clean_nights = [r for r in unused if r["helped_to_find"] != "yes"]
def clean_light(n):
    due_ = math.sqrt(sum(float(r["signal_expected"]) ** 2 for r in clean_nights if r["object"] == n))
    return sum(float(r["signal_found"]) * float(r["signal_expected"]) for r in clean_nights if r["object"] == n) / due_, due_
half_up = lambda x: "%.1f" % (math.floor(x * 10 + 0.5) / 10)
rivals = sorted((int(r["as_strong_of_20000"]), r["object"], r["first_night_utc"][:4]) for r in tested if r["as_strong_of_20000"] != "0")
weak = [r for r in left_out if "below 3" in r["reason"] or "weaker than every position" in r["reason"]]
beside = [re.search(r"([\d.]+) arcsec from the orbit, ([\d.]+) times", r["reason"]) for r in left_out if "from the orbit," in r["reason"]]
both = {(r["object"], r["night_utc"]) for r in unused} & {(r["object"], r["night_utc"]) for r in left_out}
other_orbits = re.search(r"others would also fit for ([^.]+)\.", readme)[1].replace(" and ", ", ").split(", ")
word = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten")
year = lambda code: span([int(r["obsTime"][:4]) for r in mine[code]])
far = [distance(r) for r in others if r["tracklet"] == "jcc8sep" and r["time_utc"][:10] == "2021-09-03"]
bad = {r["object"]: 100 * chance(float(r["misfit"]), int(r["free"])) for r in orbits}
wide = sorted(v for v in january.values() if v > 1)

checks = [
    ("%d possible new moons of Jupiter" % len(orbits), "orbits.csv: rows"),
    ("about %s to %s miles wide" % tuple(word[round(x / 1.609)] for x in (min(km), max(km))), "orbits.csv: width_km, %s" % span(km, "%.1f")),
    ("followed for up to %d years" % max(years), "orbits.csv: first_year, last_year"),
    ("(r = %s)" % span([float(r["mag_r"]) for r in orbits], "%.1f"), "orbits.csv: mag_r"),
    ("each with one orbit over %s years" % span(years), "orbits.csv: first_year, last_year"),
    ("(%d positions, rms %s arcsec)" % (len(every), span([float(r["rms_arcsec"]) for r in orbits], "%.2f")), "positions_*.psv, orbits.csv"),
    ("Others had recorded all %d before; %d orbits were found or extended with such sightings" % (len({r["object"] for r in tracklets}), len(orbits) - len(alone)) if len({r["object"] for r in tracklets}) == len(orbits) else "?", "tracklets.csv: object, used_for"),
    ("In seasons that their orbits don't use, %d of %d show at the calculated place, at %.1f to %.1f times the noise" % (len(shown), len(due), min(light[n] for n in shown), max(light[n] for n in shown)), "unused_nights.csv: days_to_orbit_night over 120"),
    ("%d of the %d: EMv10, EMv30, EMv49, EMv55, EMv57" % (len(re.findall(r"(?m)^\|EMv\d+\*?†", open(PAGE, encoding="utf-8").read())), len(orbits)), "the daggers in the table"),
    ("from images of September 8, 2010 that I measured, too" if {"EMv10", "EMv30", "EMv49", "EMv55", "EMv57"} <= {r["label"][:-1] for r in table("images.csv") if r["mid_exposure_utc"].startswith("2010-09-08")} else "?", "images.csv: label, mid_exposure_utc"),
    ("about 1.5 to 3 km (1 to 2 miles) wide" if 1.45 <= min(km) < 1.75 and 2.75 <= max(km) < 3.25 else "?", "orbits.csv: width_km, %s" % span(km, "%.1f")),
    ("nine months to two years per orbit" if 0.7 < min(turn) < 0.8 and 1.9 < max(turn) < 2.2 else "?", "mean_orbits.csv: %s years" % span(turn, "%.2f")),
    ("%d Carme, %d Pasiphae, %d Ananke, %d Himalia, %d none" % tuple(groups[g] for g in ("Carme", "Pasiphae", "Ananke", "Himalia", "none")), "mean_orbits.csv: group"),
    ("%d of the %d move backward" % (backward, len(orbits)), "mean_orbits.csv: mean_i_deg over 90"),
    ("%s of the %d lie outside the range of the known Carme moons, EMv35 by %.1f million km" % (word[len(edge)], groups["Carme"], float(own["EMv35"]["mean_a_million_km"]) - max(float(r["mean_a_million_km"]) for r in carme)), "mean_orbits.csv: " + ", ".join(edge)),
    ("%d of %d, at %.1f to %.1f times the noise" % (len(shown), len(due), min(light[n] for n in shown), max(light[n] for n in shown)), "unused_nights.csv: days_to_orbit_night over 120"),
    ("%d nights, counted per object, none of which had helped to find it; EMv16 is too faint there, EMv17, EMv27 and EMv45 have only one or two poor nights" % len(elsewhere) if {n: sum(r["object"] == n for r in elsewhere) for n in due if n not in shown} == {"EMv16": 4, "EMv17": 1, "EMv27": 2, "EMv45": 1} else "?", "unused_nights.csv: days_to_orbit_night over 120"),
    ("all %d, and %d of them also %s years after the last image I used; only %s of these %d orbits were made without them" % (len(orbits), len(again), span([float(r["years_after"]) for r in later], "%.1f"), word[len(again - began - then)], len(again)), "tracklet_positions.csv, tracklets.csv: used_for"),
    ("nearly all of the %d seem to come from Scott Sheppard's surveys; median distance %.2f arcsec; none of %d false orbits" % (len(again), median(map(distance, near)), made_up) if 0.9 * len(near) < sum((r["object"], r["tracklet"]) in survey for r in near) else "?", "tracklet_positions.csv, tracklets.csv, orbits.csv (20 shifts of each orbit, without whole turns)"),
    (", ".join(sorted({r["object"] for r in outside}, key=lambda n: int(n[3:]))), "outside_positions.csv: objects"),
    ("%s, %s, %s and EMv55" % tuple(never) if len(never) == 3 else "?", "left_out_seasons.csv: objects without a tested season"),
    ("EMv27 is known only to %.0f arcsec in January 2027" % january["EMv27"], "ephemeris_2027.csv"),
    ("%d of %d known to about 1 arcsec in mid-January 2027" % (len(january) - len(wide), len(january)), "ephemeris_2027.csv: January 15"),
    ("January 5 to May 30, 2027" if (min(r["date_utc"] for r in places), max(r["date_utc"] for r in places)) == ("2027-01-05", "2027-05-30") else "?", "ephemeris_2027.csv: dates"),
    ("which has %d known ones" % (len(known) + 8), "known_moons.csv: %d outer ones, and 8 inner ones" % len(known)),
    ("%d of them orbit backward" % backward, "mean_orbits.csv"),
    ("followed each one through %s years of images" % span(years), "orbits.csv"),
    ("which took the images behind more than half of my positions" if sheppard > len(images) / 2 else "?", "images.csv: %d of %d in Sheppard's programs" % (sheppard, len(images))),
    ("For %d of the %d, dots from two or more years fit one orbit; the other %d orbits began with a sighting by others" % (len(orbits) - len(helped), len(orbits), len(helped)), "tracklets.csv: used_for"),
    ("two positions per night" if set(Counter(r["trkSub"] for r in every).values()) == {2} else "?", "positions_*.psv: every label twice"),
    ("telescopes (%s)" % span([int(r["obsTime"][:4]) for c in ("W84", "T14") for r in mine[c]]), "positions_blanco.psv, positions_cfht.psv"),
    ("For %d of the %d, I have images from seasons" % (len(due), len(orbits)), "unused_nights.csv: days_to_orbit_night over 120"),
    ("%d of the %d show, at %.1f to %.1f times the noise. EMv16 is weaker there (%.1f where %.1f is expected)" % (len(shown), len(due), min(light[n] for n in shown), max(light[n] for n in shown), light["EMv16"], due["EMv16"]), "unused_nights.csv: days_to_orbit_night over 120"),
    ("In all %d tests that could fail, for %d objects, the strongest light lay within 1 arcsec of my positions" % (len(could_fail), len(covered)) if len(passed) == len(could_fail) else "?", "left_out_seasons.csv"),
    ("in %d of the %d, none of 20,000" % (sum(r["as_strong_of_20000"] == "0" for r in could_fail), len(could_fail)), "left_out_seasons.csv"),
    ("Sightings by others from later years also lie on %d of the orbits. Nearly all seem to come from Scott Sheppard's surveys, from %s to January %s" % (len(again), min(r["time_utc"] for r in later)[:4], max(r["time_utc"] for r in later)[:4]) if 0.9 * len(near) < sum((r["object"], r["tracklet"]) in survey for r in near) and max(r["time_utc"] for r in later)[5:7] == "01" else "?", "tracklet_positions.csv, tracklets.csv: program_code"),
    ("I found or extended %d of the %d orbits with such sightings, so they test only %s: %s, %s, %s, %s and %s (found both with and without). Of the %d positions for these %s" % (len(began) + len(then), len(again), word[len(alone)], *alone, len(theirs), word[len(alone)]) if len(alone) == 5 and any("by one of my two searches" in r["used_for"] for r in tracklets if r["object"] == alone[-1]) else "?", "tracklets.csv: used_for"),
    ("the %s of EMv55 lie %.1f arcsec off" % (word[len(emv55)], max(map(distance, emv55))), "tracklet_positions.csv: j3c024b"),
    ("Of the %d positions from that search, all on nights I had not used, %d lie within 0.5 arcsec" % (len(off), sum(x <= 0.5 for x in off)) if not {(r["object"], r["time_utc"][:10]) for r in outside} & my_days else "?", "outside_positions.csv, positions_*.psv"),
    ("The other %s, all of EMv26, lie %.0f to %.0f off, within the error of my orbit there" % (word[len(wide26)], min(wide26), max(wide26)) if all(float(r["distance_arcsec"]) <= float(r["orbit_error_arcsec"]) for r in outside if float(r["distance_arcsec"]) > 0.5) else "?", "outside_positions.csv"),
    ("recorded a dot at %.5f, %+.5f (%s in the Minor Planet Center's public file), %.1f arcsec away" % (float(subaru["ra_deg"]), float(subaru["dec_deg"]), subaru["tracklet"], from_jpl), "tracklet_positions.csv: %s, and the place on the page: %.2f arcsec" % (subaru["time_utc"][:16], from_jpl)),
    ("%s of the %d come at least partly from images that I measured, too" % (word[len(shared)], len(tracklets)), "tracklets.csv: positions_from_exposures_in_this_entry"),
    ("orbit forward at %.1f and %.1f million km" % tuple(float(own[n]["mean_a_million_km"]) for n in ("EMv29", "EMv44")), "mean_orbits.csv"),
    ("only %s (%.1f)" % (forward[0][1], -forward[0][0]), "mean_orbits.csv: farthest known forward moon; the next is at %.1f" % -forward[1][0]),
    ("EMv50 has the most elongated orbit: eccentricity %.2f, against at most %.2f" % (float(own["EMv50"]["mean_e"]), max(float(r["mean_e"]) for r in known.values())) if max(own, key=lambda n: float(own[n]["mean_e"])) == "EMv50" else "?", "mean_orbits.csv"),
    ("for %d objects, another orbit would also fit" % len(other_orbits), "README.md: the list"),
    ("added up on %d, %d and %d unused nights that had not helped to find them, they show at %.0f, %.0f and %.0f times the noise" % (*(sum(r["object"] == n for r in clean_nights) for n in never), *(clean_light(n)[0] for n in never)), "unused_nights.csv: " + ", ".join(never)),
    ("the orbit of EMv55 misses a sighting of 2024 by %.1f arcsec" % max(map(distance, emv55)), "tracklet_positions.csv: j3c024b"),
    ("%s and %s are followed only from 2017 to 2019" % tuple(r["object"] for r in orbits if (r["first_year"], r["last_year"]) == ("2017", "2019")) if sum(int(r["last_year"]) - int(r["first_year"]) < 5 for r in orbits) == 2 else "?", "orbits.csv: first_year, last_year"),
    ("%d of my %d positions are less than 3.5 times as strong as the noise" % (sum(x < 3.5 for x in faint), len(faint)), "positions_*.psv: logSNR"),
    ("I rejected %d more nights, %d as too faint and %s that lay %.0f to %.0f times their error from the orbit" % (len(left_out), len(weak), word[len(beside)], min(float(x[2]) for x in beside), max(float(x[2]) for x in beside)), "nights_left_out.csv"),
    ("by their program codes, %d of them seem to come from Scott Sheppard's surveys" % len(survey), "tracklets.csv: program_code"),
    ("most of them apparently from Scott Sheppard's surveys" if 2 * len(by_sheppard) > len(tracklets) else "?", "tracklets.csv: program_code"),
    ("All but %s of the %d positions lie within %.1f arcsec; those %s fit another candidate" % (word[len(miss)], len(later), max(map(distance, near)), word[len(miss)]), "tracklet_positions.csv: jcc8sep"),
    ("%d of the %d orbits began with a sighting by others (), and %d more were extended with them" % (len(helped), len(orbits), len(orbits) - len(helped) - len(alone)), "tracklets.csv: used_for"),
    ("%d of my orbits began with them" % len(helped), "tracklets.csv: used_for"),
    ("by chance %.1f%% and %.1f%% of the time" % (bad["EMv17"], bad["EMv36"]), "orbits.csv: misfit, free"),
    ("of %d artificial moons that I planted in the processed images, I find %.0f%% at r = 23.4, half at r = 24.0 and none fainter than 24.8" % (sum(t[2] for t in test), 100 * test[0][3] / test[0][2]) if test[1][3] / test[1][2] > 0.5 > test[2][3] / test[2][2] and test[4][3] == 0 else "?", "search_test.csv: %s" % ", ".join("%d/%d" % (t[3], t[2]) for t in test)),
    ("The %d tracklets" % len(tracklets), "tracklets.csv: rows"),
    ("%d tracklets with %d positions" % (len(tracklets), len(others)), "tracklets.csv, tracklet_positions.csv"),
]
more = [
    ("within 1 arcsec of %d of the %d positions" % (sum(x <= 1 for x in paths), len(paths)), "horizons_distances.csv: largest %.2f" % max(paths)),
    ("my %d, %d and %d positions" % tuple(len(mine[c]) for c in ("W84", "T14", "T09")), "positions_*.psv"),
    ("the %d exposures" % len({(r["image_in_the_archive"]) for r in table("images.csv")}), "images.csv: different images"),
    ("%d sightings by other observers on the paths, and their %d positions" % (len(tracklets), len(others)), "tracklets.csv"),
    ("%d come from several exposures added up along the motion of the object (note K), %d from one" % (sum(r["notes"] == "K" for r in every), sum(r["notes"] != "K" for r in every)), "positions_*.psv"),
    ("matched %d tracklets of %d objects" % (len({(r["object"], r["tracklet"]) for r in near} - {("EMv17", "jcc8sep")}), len(again)), "tracklet_positions.csv, without jcc8sep"),
    ("Half of the %d positions are less than %.1f times as strong as the noise" % (len(faint), math.ceil(median(faint) * 10) / 10), "positions_*.psv: median %.2f" % median(faint)),
    ("%s objects had no test that could fail: %s and %s are known too well, %s, %s and %s not well enough" % (word[len(orbits) - len(covered)].capitalize(), ", ".join(sure[:-1]), sure[-1], *never) if len(never) == 3 else "?", "left_out_seasons.csv"),
    ("has all %d seasons. %d could be tested. In %d of them" % (len(blind), len(tested), len(could_fail)), "left_out_seasons.csv"),
    ("so the test could fail; all %d passed. If the strongest path were at a random place among those searched, about %.0f would have" % (len(passed), luck), "left_out_seasons.csv"),
    ("would make only %.2f of the %d tests fail" % (fails, len(could_fail)), "left_out_seasons.csv: as_strong_of_20000"),
    ("%d of the %d cases in unused_nights.csv, of %d objects on %d nights, lie more than 120 days" % (len(elsewhere), len(unused), len(due), len({r["night_utc"] for r in elsewhere})) if gaps else "?", "unused_nights.csv: days_to_orbit_night over 120; gaps counted from positions_*.psv"),
    ("%d of the %d show at %.1f to %.1f times the noise. EMv16 shows at %.1f where %.1f is expected (four nights), EMv17 at %.1f of %.1f and EMv45 at %.1f of %.1f (one night each), EMv27 at %.1f of %.1f (two nights). All together show %.0f%% of the expected light" % (len(shown), len(due), min(light[n] for n in shown), max(light[n] for n in shown), light["EMv16"], due["EMv16"], light["EMv17"], due["EMv17"], light["EMv45"], due["EMv45"], light["EMv27"], due["EMv27"], share), "unused_nights.csv: days_to_orbit_night over 120"),
    ("%s and %s have no such night" % (", ".join(sorted({r["object"] for r in orbits} - set(due), key=lambda n: int(n[3:]))[:-1]), sorted({r["object"] for r in orbits} - set(due), key=lambda n: int(n[3:]))[-1]), "unused_nights.csv: days_to_orbit_night over 120"),
    ("No sighting by others falls into these seasons either" if alone_there else "?", "tracklet_positions.csv"),
    ("in %d of these %d tests, none of 20,000 was as strong" % (sum(r["as_strong_of_20000"] == "0" for r in could_fail), len(could_fail)), "left_out_seasons.csv"),
    ("In the other %d the place was known so well" % (len(tested) - len(could_fail)), "left_out_seasons.csv"),
    ("with any limit from 0.8 to 2 arcsec, all tests that could fail pass" if all(float(r["path_distance_arcsec"]) < k / 10 for k in range(8, 21) for r in tested if float(r["farthest_path_arcsec"]) >= k / 10) else "?", "left_out_seasons.csv"),
    ("for a season of a single night (%d of the %d without an equal)" % (sum(searched(r) == 1 for r in clean), len(clean)), "left_out_seasons.csv"),
    ("In the other %d tests, %d to %s of the 20,000 were as strong, most for %s in %s" % (len(rivals), rivals[0][0], format(rivals[-1][0], ","), *rivals[-1][1:]), "left_out_seasons.csv: as_strong_of_20000"),
    ("In %d other seasons the rest does not give the place to 15 arcsec" % sum("15 arcsec" in r["result"] for r in blind), "left_out_seasons.csv"),
    ("On %d of the %d, I had first seen the object (column helped_to_find). Without these, %s, %s and %s show at %.1f, %.1f and %.1f times the noise on %d, %d and %d nights, where %.1f, %.1f and %.1f are expected" % (len(unused) - len(clean_nights), len(unused), *never, *(clean_light(n)[0] for n in never), *(sum(r["object"] == n for r in clean_nights) for n in never), *(clean_light(n)[1] for n in never)), "unused_nights.csv: " + ", ".join(never)),
    ("each object shows there, at %.1f to %.1f times the noise" % (min(sigma.values()), max(sigma.values())) if len(sigma) == len(orbits) else "?", "unused_nights.csv"),
    ("All %d together show %.0f%% of the light that their brightness would give, %s the least, %.0f%%" % (len(orbits), 100 * sum(sigma[n] * expected[n] for n in sigma) / sum(x * x for x in expected.values()), least, 100 * sigma[least] / expected[least]), "unused_nights.csv"),
    ("On %s of these nights, an object should have shown at 3 times the noise or more and stayed below 1" % word[sum(float(r["signal_expected"]) >= 3 and float(r["signal_found"]) < 1 for r in unused)], "unused_nights.csv"),
    ("On %s of them, the object lay %.1f to %.1f arcsec, %.0f to %.0f times the error, from an orbit through all sightings" % (word[len(beside)], min(float(x[1]) for x in beside), max(float(x[1]) for x in beside), min(float(x[2]) for x in beside), max(float(x[2]) for x in beside)), "nights_left_out.csv"),
    ("one night each of EMv12, EMv26, EMv54 and EMv57, and two of EMv55 (August 4, 2011 and March 26, 2017)" if sorted((r["object"], r["night_utc"] if r["object"] == "EMv55" else "") for r in left_out if "from the orbit," in r["reason"]) == [("EMv12", ""), ("EMv26", ""), ("EMv54", ""), ("EMv55", "2011-08-04"), ("EMv55", "2017-03-26"), ("EMv57", "")] else "?", "nights_left_out.csv"),
    ("By their program codes, %d of the %d, on %d of the paths, seem to come from Scott Sheppard's surveys" % (len(survey), len(tracklets), len({n for n, t in survey})), "tracklets.csv: program_code"),
    ("Of the %d later positions, %d lie within %.1f arcsec" % (len(later), len(near), max(map(distance, near))), "tracklet_positions.csv"),
    ("%d good positions of %d asteroids (r = %s," % (len(good_ones), len({r["asteroid"] for r in good_ones}), span([float(r["mag_r"]) for r in good_ones if r["mag_r"]], "%.1f")), "known_objects.csv"),
    ("%d good positions of %d asteroids (r = %s," % (len(good_ones), len({r["asteroid"] for r in good_ones}), span([float(r["mag_r"]) for r in good_ones if r["mag_r"]], "%.1f")), "known_objects.csv"),
    ("The %s from the Subaru Telescope lie %.2f arcsec too far east on average" % (word[sum(r["station"] == "T09" for r in good_ones)], sum(float(r["east_arcsec"]) for r in good_ones if r["station"] == "T09") / sum(r["station"] == "T09" for r in good_ones)), "known_objects.csv"),
    ("in %s a stationary source covers it" % word[sum("covers" in r["result"] for r in blind)], "left_out_seasons.csv"),
    ("%d cases, %d different nights. %d of them are also among the rejected nights, %d of these because they were too faint" % (len(unused), len({r["night_utc"] for r in unused}), len(both), len(both & {(r["object"], r["night_utc"]) for r in weak})), "unused_nights.csv, nights_left_out.csv"),
    ("%d of %d at r = 23.2 to 23.6, %d of %d to 24.0, %d of %d to 24.4, %d of %d to 24.8 and none of %d fainter ones" % (test[0][3], test[0][2], test[1][3], test[1][2], test[2][3], test[2][2], test[3][3], test[3][2], test[4][2]) if test[4][3] == 0 else "?", "search_test.csv"),
    ("the %d nights that I measured and did not use" % len(left_out), "nights_left_out.csv"),
]
wrong = 0
by_name = {r["object"]: r for r in orbits}
columns = [("years", lambda n: "%s to %s (%s)" % tuple(by_name[n][k] for k in ("first_year", "last_year", "nights"))), ("group", lambda n: own[n]["group"]), ("axis", lambda n: own[n]["mean_a_million_km"]),
           ("inclination", lambda n: own[n]["mean_i_deg"]), ("eccentricity", lambda n: own[n]["mean_e"]), ("rms", lambda n: by_name[n]["rms_arcsec"]),
           ("error 2027", lambda n: next(r["error_long_arcsec"] for r in places if r["object"] == n and r["date_utc"] == "2027-01-15")), ("others", lambda n: str(sum(r["object"] == n for r in tracklets)))]
rows = [line for line in open(PAGE, encoding="utf-8").read().split("\n") if re.match(r"\|EMv\d+", line)]
seen, bad_cells = table_check(rows, columns)
wrong += len(bad_cells)
print("The table: %d rows, %d cells compared with the files, %d different" % (len(rows), seen, len(bad_cells)))
for line in bad_cells:
    print("  " + line)
for title, text, part in (("The page", page, checks), ("README.md", readme, more)):
    print(title)
    for words, source in part:
        ok = words in text
        wrong += not ok
        print("  %-9s  %-88s  %s" % ("ok" if ok else "DIFFERENT", words, source))
print("\n%d of %d agree." % (len(checks) + len(more) - wrong, len(checks) + len(more)))
print("""Not in these files: that Jupiter has 8 known inner moons (JPL); the estimate of 600 moons and the list of 2020 (Ashton et al.
2020); that none of the false orbits matched anything and that other orbits would fit; what is expected for the later positions, and
the weak point of EMv55; that two tests failed at first (all in README.md); what Horizons answers for EMv52
(open the link; the distance is counted from the two places on the page); what the Jovian Moon Hunt fitted; which images belong to Scott Sheppard's programs (archive).""")
sys.exit(1 if wrong else 0)
