"""Counts the numbers of this entry again from the attached tables. Plain Python, no packages, about five seconds.

    python3 check.py            prints every number and says whether the text has the same
    python3 check.py --chart    also writes chart.csv

It doesn't repeat the fits in the map of 1983 and in the pictures of 1996. Their results stand in nine.csv and exam.csv."""
import csv
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
wrong = []


def table(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def value(text):
    return float(text) if text.strip() else None


def say(what, got, text):
    same = str(got) == str(text)
    print("%s %s: %s%s" % ("  " if same else "!!", what, got, "" if same else "   THE TEXT HAS " + str(text)))
    if not same:
        wrong.append(what)


def at_least_a_fifth(old, today):
    return old is not None and old >= today / 5


listed, others, nine, exam = table("listed-in-1983.csv"), table("other-stars.csv"), table("nine.csv"), table("exam.csv")
ids = {r["akari_id"]: r["star"] for r in nine}

# ---------------------------------------------------------------- 1. the stars, one by one
groups = {}
for r in others:
    nine_um, wise = value(r["akari9"]), value(r["wise12"])
    today = nine_um if nine_um is not None else wise
    part = "with 9" if nine_um is not None else "without 9"
    if r["akari_id"] in ids:
        word = "risen"
    elif at_least_a_fifth(value(r["iras30"]), today):
        word = "IRAS"
    elif at_least_a_fifth(value(r["msx15"]), today):
        word = "MSX"
    elif nine_um is not None and r["asked_2010"] == "1" and r["kept_2010"] == "0":
        word = "faint or missing in 2010"
    elif nine_um is not None and at_least_a_fifth(value(r["iras60"]), today):
        word = "IRAS, 30 to 60 arcseconds away"
    else:
        word = "can't tell"
    groups[part, word] = groups.get((part, word), 0) + 1
n9 = len(listed) + sum(v for (p, _), v in groups.items() if p == "with 9")
n0 = sum(v for (p, _), v in groups.items() if p == "without 9")
say("stars with 9 micrometers, without, together", (n9, n0, n9 + n0), (22613, 1717, 24330))
say("IRAS lists them", (len(listed), groups["without 9", "IRAS"]), (21810, 1615))
say("only MSX lists them", (groups["with 9", "MSX"], groups["without 9", "MSX"]), (707, 90))
say("risen", (groups["with 9", "risen"], groups["without 9", "risen"]), (8, 1))
say("faint or missing in 2010", groups["with 9", "faint or missing in 2010"], 36)
say("IRAS lists something 30 to 60 arcseconds away", groups["with 9", "IRAS, 30 to 60 arcseconds away"], 40)
say("can't tell for other reasons", (groups["with 9", "can't tell"], groups["without 9", "can't tell"]), (12, 11))
old = len(listed) + groups["without 9", "IRAS"] + groups["with 9", "MSX"] + groups["without 9", "MSX"]
say("the old lists show, not told, risen", (old, n9 + n0 - old - 9, 9), (24222, 99, 9))
say("AKARI's bright sources left out", (25269 - n9, round((25269 - n9) / 25269, 3)), (2656, 0.105))

# ---------------------------------------------------------------- 2. how rare is a factor of five, and where can the last step be taken?
pairs = [(value(r["in_1983"]) / value(r["today"]), value(r["latitude"])) for r in listed]
pairs += [(value(r["iras30"]) / value(r["akari9"]), abs(value(r["latitude"]))) for r in others if r["akari9"] and r["iras30"]]
between = [b for q, b in pairs if 0.2 <= q < 1 / 3]
say("stars IRAS measured, risen three to five times, of them more than 10 degrees away", (len(pairs), len(between), sum(b > 10 for b in between)), (21819, 9, 1))
far = [(r["opened"], r["two_beside"]) for r in listed if value(r["latitude"]) > 10] + [(r["opened"], r["two_beside"]) for r in others if r["akari9"] and abs(value(r["latitude"])) > 10]
closed = [t for o, t in far if o == "1"]
lack = closed.count("0") / len(closed)
say("beyond 10 degrees, opened sky: places, share without two comparison stars", (len(closed), round(lack, 2)), (5896, 0.34))
share = {r["test"]: int(r["result"]) / int(r["out_of"]) for r in exam}
say("so the whole way lets through at most", round(share["made-up rises more than 10 degrees from the middle line"] * (1 - lack), 2), 0.63)
alone = {r["test"]: r["map_of_1983_alone"] for r in exam}
say("made-up rises within 5 degrees that the map of 1983 alone brings back, of 1,000", int(alone["made-up rises 2 to 5 degrees"]) + int(alone["made-up rises within 2 degrees"]), 312)
say("the whole way, last step included, beyond 10 degrees and at 5 to 10", [round(int(r["whole_way_with_last_step"]) / int(r["out_of"]), 2) for r in exam if r["whole_way_with_last_step"]], [0.54, 0.85])
say("stars within 5 degrees", sum(value(r["latitude"]) < 5 for r in listed) + sum(abs(value(r["latitude"])) < 5 for r in others), 12568)
say("tests that met their mark", "%d of %d" % (sum(int(r["result"]) >= int(r["mark"]) for r in exam), len(exam)), "9 of 9")
known = [r for r in table("known-rises.csv") if r["counts"] == "yes"]
say("known rises that count, passed, named in the plan", (len(known), sum(r["passed"] == "yes" for r in known), sum(r["note"] == "named in our plan" for r in known)), (6, 5, 3))

# ---------------------------------------------------------------- 3. the nine
def before(r):
    """brightness of 1983 and whether it is only an upper limit"""
    if r["iras_list_1983"]:
        return float(r["iras_list_1983"]), False
    if r["iras_limit_1983"]:
        return float(r["iras_limit_1983"]), True
    return max(float(r["map_1983"]), 0) + 3 * float(r["map_error"]), True


TEXT = {"V1280 Scorpii": "below 1.1", "V838 Monocerotis": "below 0.25", "V445 Puppis": "below 0.6", "FG Sagittae": "below 0.44", "Sakurai's star": "below 1.3", "V2494 Cygni": "0.34",
        "WISE J180956.27-330500.2": "below 0.78", "V583 Cassiopeiae": "0.95", "DZ Crucis": "below 2.2"}
for r in nine:
    v, limit = before(r)
    say(r["star"] + " in 1983", ("below " if limit else "") + "%.2g" % v, TEXT[r["star"]])
    today = value(r["akari9"]) or value(r["wise12"])
    assert r["star"] == "DZ Crucis" or v < today / 5, r["star"]
    assert value(r["wise12"]) >= today / 3
star = {r["star"]: r for r in nine}
say("largest 1996 limit of the four stars that MSX's pictures don't show", "%.2f" % max(float(r["msx_picture_1996"]) + 3 * float(r["picture_error"]) for r in nine if r["msx_picture_1996"] and not r["msx_list_1996"]), "0.11")
c = star["V583 Cassiopeiae"]
say("V583 Cassiopeiae: 9 against 12 micrometers, 12 against 12", "%.1f, %.1f" % (float(c["akari9"]) / float(c["iras_list_1983"]), float(c["wise12"]) / float(c["iras_list_1983"])), "5.2, 4.3")
say("DZ Crucis: left in 2010", "%.0f%%" % (100 * float(star["DZ Crucis"]["wise12"]) / float(star["DZ Crucis"]["akari9"])), "38%")

# ---------------------------------------------------------------- 4. how often
near_plane, beyond = 0.97 * n9 / 25269 * 0.98, 0.85 * n9 / 25269 * 0.98          # shares that come back, see the README
count = {k: sum(r["counted_in_rate"] == k for r in nine) for k in ("1996", "1983")}


def rate(a, b):
    return a / near_plane / 10 + b / beyond / 23.5


random.seed(1983)
tries = sorted(random.gammavariate(count["1996"] + 0.5, 1) / near_plane / 10 + random.gammavariate(count["1983"] + 0.5, 1) / beyond / 23.5 for _ in range(400000))
say("shares that come back", "%.2f, %.2f" % (near_plane, beyond), "0.85, 0.75")
say("counted with 1996, with 1983", (count["1996"], count["1983"]), (3, 3))
say("a year, 95 in 100 between", "%.2f, %.2f to %.1f" % (rate(3, 3), tries[10000], tries[390000]), "0.52, 0.24 to 1.2")
say("without DZ Crucis", "%.2f" % rate(2, 3), "0.41")
say("with V445 Puppis", "%.2f" % rate(4, 3), "0.64")
gaps = 1 / near_plane / 10 * (2 + 1 / (1 - 0.28)) + 1 / beyond / 23.5 * (1 + 2 / (1 - 0.34))      # Sakurai's star; V1280 Scorpii and WISE J1810-3305
say("with AKARI's gaps toward the center", "%.2f" % gaps, "0.63")
scorpii = 1 / (share["made-up rises more than 10 degrees from the middle line"] * n9 / 25269 * 0.98) / 23.5
say("with Delta Scorpii", "%.2f" % (rate(3, 3) + scorpii), "0.57")
say("with all three losses", "%.2f" % (gaps + 1 / near_plane / 10 + scorpii), "0.80")
say("near the middle line, a year, and in the 13 years from 1983 to 1996", "%.2f, %.1f" % (3 / near_plane / 10, 13 * 3 / near_plane / 10), "0.35, 4.6")

# ---------------------------------------------------------------- 5. how far does 3 janskys reach?
suns = []
for kelvin in (400, 1200):
    x = 6.62607e-34 * 2.99792e8 / 9e-6 / 1.380649e-23 / kelvin
    part = 15 / math.pi ** 4 * x ** 4 / (math.exp(x) - 1)
    suns.append(round(4 * math.pi * (8 * 3.0857e19) ** 2 * 3e-26 * 2.99792e8 / 9e-6 / part / 3.828e26, -2))
say("suns at the distance of the galaxy's center, 400 and 1,200 kelvin", "%d, %d" % tuple(suns), "2700, 11500")

if "--chart" in sys.argv:
    with open(HERE / "chart.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["in_1983", "in_2006", "what", "star"])
        w.writerows([r["in_1983"], r["today"], "Also there in 1983 (1 star in 30 shown)", ""] for r in listed[::30] if 0.1 < float(r["in_1983"]) < 300)
        for limit, name in ((False, "The nine: seen in 1983, but weaker"), (True, "The nine: at most this bright in 1983")):
            w.writerows(["%.3g" % before(r)[0], r["akari9"] or r["wise12"], name, r["star"]] for r in nine if before(r)[1] == limit)
        w.writerow([3.4, 17.17, "Delta Scorpii, not counted", "Delta Scorpii"])
        w.writerows([x, 5 * x, "Five times brighter than in 1983", ""] for x in (0.2, 60))
print("\nAll numbers agree." if not wrong else "\nDIFFERENT: " + "; ".join(wrong))
sys.exit(bool(wrong))
