"""Counts the numbers of the entry again from the tables beside this file. Plain Python, no packages.

    python3 recount.py
"""
import csv
from pathlib import Path

HERE = Path(__file__).parent
wrong = []


def rows(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def say(what, counted, text):
    ok = str(counted) == str(text)
    if not ok:
        wrong.append(what)
    print("%-6s %s: %s%s" % ("" if ok else "WRONG", what, counted, "" if ok else " (the entry says %s)" % text))


def ly(parsec):
    return parsec * 3.2616


galaxies = rows("galaxies.csv")
planted = {r["galaxy"]: r for r in rows("planted.csv")}
practice = rows("practice.csv")
outside = {g["galaxy"]: int(g["outside_1kpc_of_center"]) for g in galaxies}
total = sum(outside.values())

print("The galaxies")
say("galaxies", len(galaxies), 17)
say("neighborhoods", sum(int(g["neighborhoods_400pc"]) for g in galaxies), 13897)
say("outside the centers", total, 13565)
say("squares with too little starlight around them", sum(int(g["cut_by_floor_of_starlight"]) for g in galaxies), 1365)
say("suns' worth of stars in each, millions", round(1000 * sum(float(g["mass_of_stars_in_billion_suns"]) for g in galaxies) / 13897), 38)
far = [ly(float(g["distance_Mpc"])) for g in galaxies]
say("distance in millions of light-years", "%.0f to %.0f" % (min(far), max(far)), "17 to 64")
say("width of a neighborhood in light-years, to the nearest 50", 50 * round(ly(400) / 50), 1300)
say("in 100 neighborhoods the gas could hide a fifth", round(100 * sum(int(g["hydrogen_light_could_hide_a_fifth"]) for g in galaxies) / total), 27)

print("\nPlanted walls, half of the light caught, 1,300 light-years wide")
columns = {100: "found_in_100_at_100K", 150: "at_150K", 200: "at_200K", 300: "at_300K"}
by_light = {100: "weighted_by_starlight_100K", 150: "150K", 200: "200K", 300: "300K"}
for t, text in ((100, 90), (150, 94), (200, 95), (300, 89)):
    say("the 17 galaxies at %d K" % t, round(sum(n * int(planted[g][columns[t]]) for g, n in outside.items()) / total), text)
at150 = [int(planted[g]["at_150K"]) for g in outside]
say("at 150 K, from the lowest to the highest galaxy", "%d to %d" % (min(at150), max(at150)), "80 to 100")
say("walls planted in each galaxy", 4 * int(planted["NGC 628"]["planted_per_temperature"]), 240)
share = {g: float(planted[g]["share_used_for_the_limit"]) for g in outside}
for g in outside:
    low = min(int(planted[g][c[t]]) for c in (columns, by_light) for t in (100, 150, 200))
    assert abs(low - 100 * share[g]) <= 0.51, g
found = sum(outside[g] * share[g] for g in outside)
say("lowest value of each galaxy, 100 to 200 K, together", round(100 * found / total), 87)
say("the same at 300 K", round(sum(n * min(int(planted[g]["at_300K"]), int(planted[g]["300K"])) for g, n in outside.items()) / total), 86)

print("\nThe limit, 95 percent sure")
say("no find: fewer than 1 in", "%d00" % (found / 3 // 100), 3900)
say("if one of the sixteen were real: 1 in about", 100 * round(found / 4.744 / 100), 2500)
say("stricter rule, 12,177 neighborhoods: 1 in about", 100 * round(12177 * found / total / 3 / 100), 3500)
low, high = 0.0, 1.0
for _ in range(60):                       # share p of galaxies with such a place that would leave 17 without a find in 5 of 100 cases
    p, none = (low + high) / 2, 1.0
    for s in share.values():
        none *= 1 - p * s
    low, high = (p, high) if none > 0.05 else (low, p)
say("counted by galaxy: fewer than 1 in about", round(1 / low), 5)

print("\nPractice galaxies, walls found of 100")


def seen(width, t, percent):
    use = [r for r in practice if (r["width_pc"], r["temperature_K"], r["starlight_caught_percent"]) == (str(width), str(t), str(percent))]
    return 100 * sum(int(r["found"]) for r in use) / sum(int(r["walls_planted"]) for r in use)


for percent, texts in ((30, (10, 89, 90, 18)), (20, (0, 31, 24, 0)), (10, (0, 0, 0, 0))):
    for t, text in zip((100, 150, 200, 300), texts):
        say("%d percent caught at %d K" % (percent, t), int(seen(400, t, percent) + 0.5), text)
half = [int(seen(200, t, 50) + 0.5) for t in (100, 150, 200)]
say("walls half as wide, half of the light caught, 100 to 200 K", "%d to %d" % (min(half), max(half)), "55 to 88")
chart = rows("chart.csv")
for r in chart:
    t = r["wall"].split(" at ")[1].split(" K")[0]
    assert abs(seen(400, t, r["starlight_caught_percent"]) - float(r["found_of_100"])) < 0.051, r
say("points of the chart that fit practice.csv", len(chart), 20)

print("\nPlaces with too much warm light")
places = rows("places.csv")
reasons = ("in_center", "lit_by_young_stars", "starlight_not_missing")
out = [r for r in places if any(r[k] == "1" for k in reasons)]
say("places", len(places), 185)
say("thrown out by the rules", len(out), 169)
left = [r for r in places if r not in out]
sixteen = rows("sixteen.csv")
say("judged by hand", len(left), 16)
same = {(r["galaxy"], r["ra_deg"], r["dec_deg"]) for r in left}
say("of them in sixteen.csv", sum((r["galaxy"], r["ra_deg"], r["dec_deg"]) in same for r in sixteen), 16)
faint = [r for r in sixteen if r["cause"].startswith("faint edge")]
say("faint outskirts", len(faint), 14)
say("of them with starlight at 3.0 micrometers", sum(float(r["starlight_3.0um_MJy_sr"]) > 0 for r in faint), 13)


def beyond(r):                            # warm light beyond soot at 21 micrometers, MJy/sr. 0.1536: what 1 sun of heat at 150 K per square parsec gives, 200 suns for 1 MJy/sr of starlight
    q = float(r["share_beyond_soot"])
    return q / (1 - q) * 0.1536 * 200 * max(float(r["starlight_3.6um_MJy_sr"]) - 0.02, 0.002)


def moved(r):                             # the share if both zeros are off by the errors allowed for: 0.1 at 21, 0.02 at 3.6 micrometers
    e = max(beyond(r) - 0.1, 0)
    return e / (e + 0.1536 * 200 * max(float(r["starlight_3.6um_MJy_sr"]), 0.002))


say("of them mostly soot", sum(beyond(r) < 0.5 * float(r["light_21um_MJy_sr"]) for r in faint), 12)
say("of them below a fifth with both zeros moved", sum(moved(r) < 0.2 for r in faint), 14)
say("the same for the asteroid and the glare", sum(moved(r) < 0.2 for r in sixteen if r not in faint), 0)
say("the other two", ", ".join(r["galaxy"] for r in sixteen if r not in faint), "NGC 4303, NGC 4303")

print("\nIf all warm light came from machines")
near = rows("neighborhoods.csv")
say("neighborhoods in the table", len(near), 13897)
for t, quarter, half_ in ((150, "95", "99.6"), (100, "79", "98")):
    v = [float(r["most_caught_%dK" % t]) for r in near]
    say("at %d K less than a quarter, of 100" % t, "%.0f" % (100 * sum(x < 0.25 for x in v) / len(v)), quarter)
    say("at %d K less than half, of 100" % t, ("%.1f" if "." in half_ else "%.0f") % (100 * sum(x < 0.5 for x in v) / len(v)), half_)

print("\n" + ("DON'T AGREE: " + "; ".join(wrong) if wrong else "All numbers agree."))
