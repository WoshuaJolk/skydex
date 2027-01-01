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
from decimal import ROUND_HALF_UP, Decimal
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
by_name = {r["object"]: r for r in orbits}
mine = {code: positions("positions_%s.psv" % name) for code, name in (("W84", "blanco"), ("T14", "cfht"), ("T09", "subaru"))}
every = [r for rows in mine.values() for r in rows]
own = {r["name"]: r for r in mean if r["kind"].startswith("Cand")}
others, tracklets, published = table("tracklet_positions.csv"), table("tracklets.csv"), table("published.csv")
distance = lambda r: math.hypot(float(r["east_arcsec"]), float(r["north_arcsec"]))
later = [r for r in others if float(r["years_after"]) > 1]
again = {r["object"] for r in later if distance(r) < 3}
use = defaultdict(list)
for r in tracklets:
    use[r["object"]].append(r["used_for"])
first = {n for n in use if any("my first orbit over several years came with it" in u for u in use[n])}
extended = {n for n in set(use) - first if any("then used to look for further nights" in u for u in use[n])}
free = sorted(again - first - extended, key=lambda n: int(n[3:]))
left_out, places, unused = table("nights_left_out.csv"), table("ephemeris_2027.csv"), table("unused_nights.csv")
january = {r["object"]: round(float(r["error_long_arcsec"]), 1) for r in places if r["date_utc"] == "2027-01-15"}
years = [int(r["last_year"]) - int(r["first_year"]) for r in orbits]
km = [float(r["width_km"]) for r in orbits]
groups = Counter(r["group"] for r in own.values())
backward = sum(float(r["mean_i_deg"]) > 90 for r in own.values())
turn = [2 * math.pi * math.sqrt((float(r["mean_a_million_km"]) * 1e6) ** 3 / 126712764.1) / 86400 / 365.25 for r in own.values()]
made_up = 0
for r in orbits:
    period = float(r["period_days"])
    made_up += sum(min(30 * k % period, period - 30 * k % period) >= 10 for k in range(1, 21))
blind = table("left_out_seasons.csv")
tested = [r for r in blind if r["result"] in ("found", "not found")]
could_fail = [r for r in tested if float(r["farthest_path_arcsec"]) >= 1]
passed = [r for r in could_fail if r["result"] == "found"]
failed = [r for r in tested if r["result"] == "not found"]
clean = [r for r in tested if r["as_strong_of_20000"] == "0"]
paths = [math.hypot(float(r["east_arcsec"]), float(r["north_arcsec"])) for r in table("horizons_distances.csv")]
subaru = min((r for r in others if r["tracklet"] == "j1c137c"), key=lambda r: r["time_utc"])
place = re.search(r"at ([\d.]+), ([+-][\d.]+) degrees on", page)      # what JPL's Horizons answers, as the page gives it
dot = [float("%.5f" % float(subaru[k])) for k in ("ra_deg", "dec_deg")]      # the recorded dot, with the digits of the page
from_jpl = math.hypot((float(place[1]) - dot[0]) * math.cos(math.radians(dot[1])), float(place[2]) - dot[1]) * 3600
luck = sum(float(r["random_path_passes"]) for r in could_fail)
sure = sorted({r["object"] for r in tested} - {r["object"] for r in could_fail}, key=lambda n: int(n[3:]))
clean_test = [r for r in later if r["object"] in free]
survey = {(r["object"], r["tracklet"]) for r in tracklets if (r["station"], r["program_code"]) in (("T09", "5"), ("269", "7"), ("568", "5"), ("807", "."))}
sheppard = {(r["object"], r["tracklet"]) for r in tracklets if (r["station"], r["program_code"]) in (("T09", "5"), ("269", "7"), ("807", "."))}
shared = [r for r in tracklets if int(r["positions_from_exposures_in_this_entry"]) > 0]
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
expected = {n: math.sqrt(sum(float(r["signal_expected"]) ** 2 for r in unused if r["object"] == n)) for n in by_name}
sigma = {n: sum(float(r["signal_found"]) * float(r["signal_expected"]) for r in unused if r["object"] == n) / expected[n] for n in by_name}
dim = sorted(sigma, key=lambda n: sigma[n] / expected[n])[:3]
rivals = sorted((int(r["as_strong_of_20000"]), r["object"], r["first_night_utc"][:4]) for r in tested if r["as_strong_of_20000"] != "0")
simple = re.search(r"(\d+) of (\d+) seasons tested\. The smallest chance is ([\d.]+) \((EMv\d+) in (\d+)\)", open(os.path.join(HERE, "output.txt"), encoding="utf-8").read())
weak = [r for r in left_out if "below 3" in r["reason"] or "weaker than every position" in r["reason"]]
bad = {r["object"]: 100 * chance(float(r["misfit"]), int(r["free"])) for r in orbits}
good_ones = [r for r in table("known_objects.csv") if r["used"] == "yes"]
word = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten")
half_up = lambda text: str(Decimal(text).quantize(Decimal("0.1"), ROUND_HALF_UP))
after = "%s to %s years after the last image I used" % tuple(half_up(f((r["years_after"] for r in later), key=float)) for f in (min, max))
pub = {r["public_name"]: r for r in published}
length = lambda name: int(pub[name]["years"].split()[-1]) - int(pub[name]["years"].split()[0])
nights = defaultdict(lambda: ([], []))
for r in every:
    nights[re.match(r"EMv\d+", r["trkSub"])[0]][0].append(r["obsTime"][:10])
    if r["stn"] != "T09":
        nights[re.match(r"EMv\d+", r["trkSub"])[0]][1].append(r["obsTime"][:10])
covers = lambda days: (date.fromisoformat(max(days)) - date.fromisoformat(min(days))).days / 365.25
short = {n: covers(b) for n, (a, b) in nights.items() if covers(b) < 10}
middle = lambda n: median(distance(r) for r in later if r["object"] == n)

checks = [
    ("Twelve candidate moons of Jupiter" if len(orbits) == 12 else "?", "orbits.csv: rows"),
    ("followed through %s years of public images" % span(years), "orbits.csv: first_year, last_year"),
    ("(r = %s)" % span([float(r["mag_r"]) for r in orbits], "%.1f"), "orbits.csv: mag_r, %s" % span([float(r["mag_r"]) for r in orbits], "%.2f")),
    ("one orbit each over %s years (%d positions, rms %s arcsec)" % (span(years), len(every), span([float(r["rms_arcsec"]) for r in orbits], "%.2f")), "positions_*.psv, orbits.csv"),
    ("%s orbits pass within %.1f arcsec of later sightings by others; %s were found or extended with such help" % (word[len(again)].capitalize(), max(map(distance, later)), word[len(again) - len(free)]), "tracklet_positions.csv, tracklets.csv: used_for"),
    ("about 2 to 3 km (1 to 2 miles) wide" if 1.75 <= min(km) < 2.25 and 2.75 <= max(km) < 3.25 else "?", "orbits.csv: width_km, %s" % span(km, "%.1f")),
    ("about two years per orbit" if 1.6 < min(turn) and max(turn) < 2.4 else "?", "mean_orbits.csv: %s years" % span(turn, "%.2f")),
    ("%d Carme, %d Pasiphae, %d Ananke" % tuple(groups[g] for g in ("Carme", "Pasiphae", "Ananke")), "mean_orbits.csv: group"),
    ("all twelve move backward" if backward == 12 else "?", "mean_orbits.csv: mean_i_deg over 90"),
    ("%d of %d within 1 arcsec of my orbits" % (sum(int(r["positions"]) - int(r["more_than_3_arcsec_off"]) for r in published), sum(int(r["positions"]) for r in published)) if all(float(r["largest_distance_arcsec"]) <= 1 for r in published if r["more_than_3_arcsec_off"] == "0") else "?", "published.csv"),
    ("all twelve, at %.1f to %.1f times the noise" % (min(light.values()), max(light.values())) if len(shown) == len(orbits) else "?", "unused_nights.csv: days_to_orbit_night over 120"),
    ("%d nights, counted per object, none of which had helped to find it" % len(elsewhere), "unused_nights.csv: days_to_orbit_night over 120"),
    ("%d of %d, but only %s of these orbits were made without them" % (len(again), len(orbits), word[len(free)]), "tracklet_positions.csv, tracklets.csv: used_for"),
    ("%s; %d positions, median distance %.2f arcsec; none of %d false orbits" % (after, len(later), median(map(distance, later)), made_up), "tracklet_positions.csv, tracklets.csv, orbits.csv"),
    ("a misfit this large happens by chance in %.1f of 100 cases" % bad["EMv64"], "orbits.csv: misfit, free"),
    ("all twelve known to 1 arcsec in mid-January 2027" if len(january) == 12 and max(january.values()) <= 1 else "?", "ephemeris_2027.csv: January 15, largest %.1f" % max(january.values())),
    ("January 5 to May 30, 2027" if (min(r["date_utc"] for r in places), max(r["date_utc"] for r in places)) == ("2027-01-05", "2027-05-30") else "?", "ephemeris_2027.csv: dates"),
    ("I followed each one through %s years of images" % span(years), "orbits.csv"),
    ("2 to 3 kilometers (1 to 2 miles) wide, and orbit backward" if backward == 12 else "?", "orbits.csv, mean_orbits.csv"),
    ("These two came with orbits over %d and %d years" % (length("JUL0005"), length("jw8120c")), "published.csv: years"),
    ("the one of JUL0005 is longer than mine" if length("JUL0005") > int(by_name["EMv15"]["last_year"]) - int(by_name["EMv15"]["first_year"]) else "?", "published.csv, orbits.csv"),
    ("two positions per night" if set(Counter(r["trkSub"] for r in every).values()) == {2} else "?", "positions_*.psv: every label twice"),
    ("Of the %d published in December 2026, %d are within 1 arcsec. The other %s" % (sum(int(r["positions"]) for r in published), sum(int(r["positions"]) - int(r["more_than_3_arcsec_off"]) for r in published), word[sum(int(r["more_than_3_arcsec_off"]) for r in published)]), "published.csv"),
    ("(%s of JMRD231, %s of JMRD243)" % (word[int(pub["JMRD231"]["more_than_3_arcsec_off"])], word[int(pub["JMRD243"]["more_than_3_arcsec_off"])]), "published.csv"),
    ("Each object shows, at %.1f to %.1f times the noise" % (min(light.values()), max(light.values())) if len(shown) == len(orbits) else "?", "unused_nights.csv: days_to_orbit_night over 120"),
    ("In %d of %d tests that could fail, for %s of the twelve, the strongest light lay within 1 arcsec of my positions" % (len(passed), len(could_fail), word[len({r["object"] for r in passed})]), "left_out_seasons.csv"),
    ("in %d of the %d, none of 20,000" % (sum(r["as_strong_of_20000"] == "0" for r in could_fail), len(could_fail)), "left_out_seasons.csv"),
    ("EMv40 failed in 2017, where the path lay %s arcsec away" % half_up(failed[0]["path_distance_arcsec"]), "left_out_seasons.csv: path_distance_arcsec"),
    ("Sightings by others from later years also lie on %s of the orbits. All %s seem to come from Scott Sheppard's surveys in 2021, 2024 and January 2026" % (word[len(again)], word[len(again)]) if {r["time_utc"][:4] for r in later} == {"2021", "2024", "2026"} and {r["time_utc"][5:7] for r in later if r["time_utc"][:4] == "2026"} == {"01"} and all((r["object"], r["tracklet"]) in survey for r in later) else "?", "tracklet_positions.csv, tracklets.csv: program_code"),
    ("I found or extended %s of the %s orbits with such sightings, so they test only %s: %s (found both with and without) and %s. The %s positions for these %s lie within %.1f arcsec, all %d within %.1f" % (word[len(again) - len(free)], word[len(again)], word[len(free)], *free, word[len(clean_test)], word[len(free)], max(map(distance, clean_test)), len(later), max(map(distance, later))) if len(free) == 2 and any("by one of my two searches" in u for u in use[free[0]]) and not any("by one of my two searches" in u for u in use[free[1]]) else "?", "tracklets.csv: used_for, tracklet_positions.csv"),
    ("recorded a dot at %.5f, %+.5f (%s in the Minor Planet Center's public file), %.1f arcsec away. By my own calculation, which also counts Jupiter's flattening and its large moons, it is %.1f" % (float(subaru["ra_deg"]), float(subaru["dec_deg"]), subaru["tracklet"], from_jpl, distance(subaru)), "tracklet_positions.csv: %s, and the place on the page: %.2f and %.2f arcsec" % (subaru["time_utc"][:16], from_jpl, distance(subaru))),
    ("for %s behind sightings in the public file" % word[len(shared)], "tracklets.csv: positions_from_exposures_in_this_entry"),
    ("without these, %s cover only %.0f to %.0f years" % (re.sub(r", (?=\w+$)", " and ", ", ".join(sorted(short, key=lambda n: int(n[3:])))), min(short.values()), max(short.values())), "positions_*.psv without T09"),
    ("for %s, my first orbit began with sightings" % re.sub(r", (?=\w+$)", " and ", ", ".join(sorted(first, key=lambda n: int(n[3:])))), "tracklets.csv: used_for"),
    ("%s others were extended with them" % word[len(extended)], "tracklets.csv: used_for"),
    ("The %s positions of JMRD201 are %s to %s arcsec from the orbit of EMv41" % (word[int(pub["JMRD201"]["positions"])], half_up(pub["JMRD201"]["median_distance_arcsec"]), half_up(pub["JMRD201"]["largest_distance_arcsec"])), "published.csv: median and largest"),
    ("%d of my %d positions are less than 3.5 times as strong as the noise" % (sum(x < 3.5 for x in faint), len(faint)), "positions_*.psv"),
    ("I rejected %d more nights, %d of them as too faint" % (len(left_out), len(weak)), "nights_left_out.csv"),
    ("The %d sightings on the paths" % len(tracklets), "tracklets.csv: rows"),
    ("by their program codes, %d of them seem to come from Scott Sheppard's surveys" % len(survey), "tracklets.csv: program_code"),
    ("all nine seem to come from Scott Sheppard's surveys" if len({r["object"] for r in later}) == 9 and all((r["object"], r["tracklet"]) in survey for r in later) else "?", "tracklet_positions.csv, tracklets.csv: program_code"),
]
more = [
    ("within 1 arcsec of all %d positions" % len(paths) if max(paths) <= 1 else "?", "horizons_distances.csv: largest %.2f" % max(paths)),
    ("my %d, %d and %d positions" % tuple(len(mine[c]) for c in ("W84", "T14", "T09")), "positions_*.psv"),
    ("the %d exposures" % len({(r["image_in_the_archive"]) for r in table("images.csv")}), "images.csv: different images"),
    ("the %d positions that others had published" % sum(int(r["positions"]) for r in published), "published.csv"),
    ("%d sightings by other observers in the Minor Planet Center's public file, and their %d positions" % (len(tracklets), len(others)), "tracklets.csv"),
    ("%d come from several exposures added up along the motion of the object (note K), %d from one" % (sum(r["notes"] == "K" for r in every), sum(r["notes"] != "K" for r in every)), "positions_*.psv"),
    ("matched %s tracklets of %s objects" % (word[len({(r["object"], r["tracklet"]) for r in later})], word[len(again)]), "tracklet_positions.csv"),
    ("%s objects had no test that could fail, because they are known too well: %s and %s" % (word[len(sure)].capitalize(), ", ".join(sure[:-1]), sure[-1]), "left_out_seasons.csv"),
    ("has all %d seasons. %d could be tested. In %d of them" % (len(blind), len(tested), len(could_fail)), "left_out_seasons.csv"),
    ("so the test could fail; %d passed. If the strongest path were at a random place among those searched, about %.0f would have." % (len(passed), luck), "left_out_seasons.csv"),
    ("in %d of these %d tests, none of 20,000 was as strong" % (sum(r["as_strong_of_20000"] == "0" for r in could_fail), len(could_fail)), "left_out_seasons.csv"),
    ("would make only %.2f of the %d tests fail" % (fails, len(could_fail)), "left_out_seasons.csv: as_strong_of_20000"),
    ("%d of the %d cases in unused_nights.csv, of all twelve objects on %d nights, lie more than 120 days" % (len(elsewhere), len(unused), len({r["night_utc"] for r in elsewhere})) if gaps and len(due) == 12 else "?", "unused_nights.csv: days_to_orbit_night over 120; gaps counted from positions_*.psv"),
    ("all twelve show at %.1f to %.1f times the noise, together with %.0f%% of the expected light" % (min(light.values()), max(light.values()), share) if len(shown) == 12 else "?", "unused_nights.csv: days_to_orbit_night over 120"),
    ("No sighting by others falls into these seasons either" if alone_there else "?", "tracklet_positions.csv"),
    ("EMv40 in 2017 fails with any limit up to 1.1 arcsec and passes from 1.2 on" if 1.1 <= float(failed[0]["path_distance_arcsec"]) < 1.2 else "?", "left_out_seasons.csv"),
    ("In the other %d the place was known so well" % (len(tested) - len(could_fail)), "left_out_seasons.csv"),
    ("for a season of a single night (%d of the %d without an equal)" % (sum(searched(r) == 1 for r in clean), len(clean)), "left_out_seasons.csv"),
    ("In the other %s tests, %d to %d of the 20,000 were as strong, most for %s in %s, which failed" % (word[len(rivals)], rivals[0][0], rivals[-1][0], *rivals[-1][1:]), "left_out_seasons.csv: as_strong_of_20000"),
    ("Half of the %d positions are less than %.1f times as strong as the noise" % (len(faint), math.ceil(median(faint) * 10) / 10), "positions_*.psv: median %.2f" % median(faint)),
    ("in all %s seasons, my positions lie where the other seasons put them, within the errors; least well EMv64 in 2005, where a miss that large happens by chance in %.0f of 100 cases" % (simple[1], 100 * float(simple[3])) if simple[1] == simple[2] and (simple[4], simple[5]) == ("EMv64", "2005") else "?", "output.txt"),
    ("By their program codes, %d of the %d seem to come from Scott Sheppard's surveys" % (len(survey), len(tracklets)), "tracklets.csv: program_code"),
    ("%s of the %d sightings listed there" % (word[len(shared)].capitalize(), len(tracklets)), "tracklets.csv: positions_from_exposures_in_this_entry"),
    ("%d cases, %d different nights" % (len(unused), len({r["night_utc"] for r in unused})), "unused_nights.csv"),
    ("%d cases of an object" % len(unused), "unused_nights.csv"),
    ("(%d of the %d cases are such nights)" % (sum(r["helped_to_find"] == "yes" for r in unused), len(unused)), "unused_nights.csv: helped_to_find"),
    ("each object shows there, at %s to %s times the noise" % (half_up("%.6f" % min(sigma.values())), half_up("%.6f" % max(sigma.values()))) if len(sigma) == len(orbits) else "?", "unused_nights.csv"),
    ("All twelve together show %.0f%% of the light that their brightness would give, %s, %s and %s the least: %.0f%%, %.0f%% and %.0f%%" % (100 * sum(sigma[n] * expected[n] for n in sigma) / sum(x * x for x in expected.values()), *dim, *(100 * sigma[n] / expected[n] for n in dim)), "unused_nights.csv"),
    ("On one of these nights, EMv15 should have shown at 3 times the noise or more and stayed below 1 (March 12, 2003)" if [(r["object"], r["night_utc"]) for r in unused if float(r["signal_expected"]) >= 3 and float(r["signal_found"]) < 1] == [("EMv15", "2003-03-12")] else "?", "unused_nights.csv"),
    ("%d good positions of %d asteroids (r = %s," % (len(good_ones), len({r["asteroid"] for r in good_ones}), span([float(r["mag_r"]) for r in good_ones if r["mag_r"]], "%.1f")), "known_objects.csv"),
    ("the %d nights that I measured and did not use" % len(left_out), "nights_left_out.csv"),
]
theirs = lambda n: [r for r in published if r["object"] == n]
columns = [("names", lambda n: None), ("their years", lambda n: None), ("my years", lambda n: "%s to %s (%s)" % tuple(by_name[n][k] for k in ("first_year", "last_year", "nights"))),
           ("theirs", lambda n: " / ".join(r["median_distance_arcsec"] for r in theirs(n)) if len(theirs(n)) > 1 else theirs(n)[0]["median_distance_arcsec"]), ("group", lambda n: own[n]["group"]),
           ("axis", lambda n: own[n]["mean_a_million_km"]), ("inclination", lambda n: own[n]["mean_i_deg"]), ("eccentricity", lambda n: own[n]["mean_e"]), ("rms", lambda n: by_name[n]["rms_arcsec"])]
rows = [line for line in open(PAGE, encoding="utf-8").read().split("\n") if re.match(r"\|EMv\d+", line)]
seen, bad_cells = table_check(rows, columns)
for line in rows:
    cells = [c.strip() for c in line.strip("|").split("|")]
    name = re.match(r"EMv\d+", cells[0])[0]
    seen += 1
    if set(cells[1].split(", ")) != {r["public_name"] for r in theirs(name)}:
        bad_cells.append("%s names: %s on the page" % (name, cells[1]))
    seen += 1
    single = [r["years"].split() for r in theirs(name)]
    long = [y for y in single if len(y) > 1]
    want = "%s to %s" % (long[0][0], long[0][-1]) if long else " and ".join(sorted({y for v in single for y in v} | ({"2010"} if "†" in cells[0] else set())))
    if cells[2] != want:
        bad_cells.append("%s their years: %s on the page, %s in the files" % (name, cells[2], want))
wrong = len(bad_cells)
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
print("""Not in these files: who published what and when, and what the Jovian Moon Hunt fitted (see the links on the page); that the five far-off positions are 11 to 16 arcsec away; the distances of the seven positions of 2020; which images are behind the
published positions; that none of the false orbits matched anything and that other orbits would fit (see README.md); what Horizons answers
for EMv61 (open the link; the distance is counted from the two places on the page).""")
sys.exit(1 if wrong else 0)
