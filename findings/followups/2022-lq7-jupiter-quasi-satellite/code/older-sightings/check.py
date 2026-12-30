"""Counts the numbers of this follow-up again from the tables beside it. Plain Python, no network, a second or two.

python3 check.py   compares every number with the text; ends with an error if one differs
"""
import csv, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
wrong = 0


def say(what, value, text):
    """text: the number as the page or the README gives it, as a string; compared with as many digits as it has"""
    global wrong
    digits = len(text.split(".")[1]) if "." in text else 0
    got = f"{value:.{digits}f}"
    good = float(got) == float(text)
    wrong += not good
    print(f"  {what}: {got}", "as in the text" if good else f"TEXT SAYS {text}")


def yes(what, good):
    global wrong
    wrong += not good
    print(f"  {what}:", "yes, as in the text" if good else "NO, BUT THE TEXT SAYS SO")


def words(name):
    with open(os.path.join(HERE, name)) as f:
        return f.read()


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def julian(text):
    """Julian day of a UTC date like 2011-10-24T14:06:58"""
    y, m, d, h, n, s = map(int, re.split("[-T:]", text))
    a = (14 - m) // 12; y1 = y + 4800 - a; m1 = m + 12 * a - 3
    return d + (153 * m1 + 2) // 5 + 365 * y1 + y1 // 4 - y1 // 100 + y1 // 400 - 32045 - .5 + (h + n / 60 + s / 3600) / 24


def cross(a, b): return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
def dot(a, b): return sum(x * y for x, y in zip(a, b))


def elements(state, sun):
    """mean distance, stretch, tilt, node and perihelion (degrees) from place and speed"""
    t = math.radians(84381.448 / 3600); k2 = .01720209895 ** 2
    d = [p - q for p, q in zip(state, sun)]
    turn = lambda v: [v[0], math.cos(t) * v[1] + math.sin(t) * v[2], -math.sin(t) * v[1] + math.cos(t) * v[2]]
    r, v = turn(d[:3]), turn(d[3:]); R = math.sqrt(dot(r, r)); h = cross(r, v); H = math.sqrt(dot(h, h))
    e = [p / k2 - q / R for p, q in zip(cross(v, h), r)]; E = math.sqrt(dot(e, e)); node = math.atan2(h[0], -h[1]); n = [math.cos(node), math.sin(node), 0]
    return 1 / (2 / R - dot(v, v) / k2), E, math.degrees(math.acos(h[2] / H)), math.degrees(node) % 360, math.degrees(math.atan2(dot(cross(n, e), h) / H, dot(n, e))) % 360


print("The two older places")
a, b = table("sightings.csv")
for q, start, length in ((a, "2011-10-24T14:05:43", 150.146), (b, "2021-05-02T04:09:51", 256.)):
    say("middle of the exposure minus its start plus half its length, seconds", abs(float(q["julian_day_utc"]) - julian(start) - length / 2 / 86400) * 86400, "0" if q is a else "0")
    yes("time and Julian day agree within a second", abs(float(q["julian_day_utc"]) - julian(q["utc_middle_of_exposure"])) * 86400 < 1.1)
places = [l for l in words("places-2022.txt").splitlines() if len(l) >= 80]
day = lambda l: julian("%s-%s-%sT00:00:00" % (l[15:19], l[20:22], l[23:25])) + float("0" + l[25:32])
say("places of 2022", len(places), "52")
say("days between the first and the last of them", max(map(day, places)) - min(map(day, places)), "147")
say("years from October 2011 to the last", (max(map(day, places)) - float(a["julian_day_utc"])) / 365.25, "11")

print("The light of 2011")
text = words("cfht.txt"); fits = {m[0].strip(): (int(m[1]), float(m[2]), float(m[3])) for m in re.findall(r"^(.+?)\s+chi-square (\d+) for \d+ pixels, light ([\d.]+) times its error, magnitude r ([\d.]+)", text, re.M)}
say("light in units of its error, foretold motion", fits["the foretold motion"][1], "11"); say("the same as a point", fits["a point"][1], "10"); say("magnitude", fits["the foretold motion"][2], "22.9")
for n, t in (("the foretold motion", "150"), ("a point", "163"), ("the same length across it", "171")): say("chi-square, " + n, fits[n][0], t)
r = [q for q in table("panstarrs.csv") if q["covers_the_place"] == "yes"]; last = "light_0.2_east_0.5_north_in_errors"
say("Pan-STARRS pictures that cover the place", len(r), "14"); say("nights", len({int(float(q["mjd_middle"])) for q in r}), "4")
first = [q for q in r if q["mjd_middle"].startswith("55853")]; say("19 October, first picture", float(first[0][last]), "5.0"); say("second picture", float(first[1][last]), "4.3")
yes("55853 is 19 October 2011", julian("2011-10-19T00:00:00") == 2455853.5)
w = [q for q in table("paths.csv") if q["mjd_middle"].startswith("55853")]; f = lambda k: float(w[1][k]) - float(w[0][k])
say("minutes between them", f("mjd_middle") * 1440, "19"); say("arcseconds of motion between them", 3600 * math.hypot(f("ra_deg") * math.cos(math.radians(float(w[0]["dec_deg"]))), f("dec_deg")), "7")
text = words("panstarrs.txt"); m = {q[0].strip(): q[1:] for q in re.findall(r"^(all|19 October|the others)\s+pictures\s+(\d+) \| at the foretold place ([\d.]+), 0.2 east and 0.5 north of it ([\d.]+), best ([\d.]+) at ([\d.-]+) east ([\d.-]+) north \| (\d+) random places without a star: scatter ([\d.]+), highest ([\d.]+)", text, re.M)}
say("all 14 added, times the noise", float(m["all"][3]), "7"); say("distance from the foretold place", math.hypot(float(m["all"][4]), float(m["all"][5])), "0.5"); say("at the foretold place itself", float(m["all"][1]), "3.5"); say("random places", int(m["all"][6]), "6504"); say("highest of them", float(m["all"][8]), "3.6")
say("the other twelve alone", float(m["the others"][2]), "3.6"); say("highest random place in those", float(m["the others"][8]), "4.8")

print("The light of 2021")
text = words("decam.txt"); along = [float(q) for q in re.findall(r"along: fits better by \d+ than no light, ([\d.]+) errors", text)] + [float(re.search(r"filter, a point:\s+([\d.]+)", text)[1])]
say("lowest value in units of the error", min(along), "5"); say("highest", max(along), "7"); say("chance within 3 arcseconds, in 1,000", 1000 * float(re.search(r"one expects ([\d.]+)", text)[1]), "2")

text = words("march.txt"); m = {q[0]: [float(x) for x in q[1:]] for q in re.findall(r"place foretold (.+?): .*\nlight exactly there: ([\d.-]+) times the noise; strongest in the search area: ([\d.]+), ([\d.-]+) east ([\d.-]+) north of the place, i ([\d.]+)\nrandom places without a star: (\d+); as strong exactly there: (\d+); as strong in the same search area: (\d+)", text)}; p, q = m["with the light of 2 May"], m["without it"]
say("27 March 2021: strongest near the first place, times the noise", p[1], "4.7"); say("exactly there", p[0], "4.5"); yes("about 0.2 arcseconds off", .15 < math.hypot(p[2], p[3]) < .26); say("magnitude", p[4], "23.0"); yes("nothing at the second place", q[0] < 1); yes("30,000 random places", 30000 <= p[5] < 31000); say("as strong, in 1,000", 1000 * p[7] / p[5], "3")

print("Forecasts")
text = words("forecast.txt"); parts = {p[0]: p[1:] for p in re.split(r"\nweighting ", "\n" + text) if p.strip()}
first = {k: [float(x) for x in re.search(r"24 October 2011: found minus foretold ([\d.-]+) along the line on which it is expected \(error ([\d.]+)\), ([\d.-]+) across that line \(([\d.]+)\)", p).groups()] for k, p in parts.items()}
say("2011 from 2022 alone, expected error along the path, smallest", first["C"][1], "41"); say("second", first["A"][1], "61"); say("equal weights", first["B"][1], "191")
yes("across the line 0.1 to 0.2 (two weightings)", all(.095 < first[k][3] < .2 for k in "AC")); yes("the light lies 0.3 beside it and 3 to 6 along (two weightings)", all(abs(abs(first[k][2]) - .3) < .05 and 2.5 < abs(first[k][0]) < 6.5 for k in "AC"))
second = {k: [tuple(map(float, q)) for q in re.findall(r"2 May 2021.*\n\s+the same along the motion ([\d.-]+) \(([\d.]+)\), across it ([\d.-]+)", p)] for k, p in parts.items()}
o = [abs(x) for k in "AC" for x, e, c in second[k]]; yes("2021 lies 2 to 3 arcseconds from the forecast", 1.9 < min(o) and max(o) < 3)
for k, t in (("A", "81.5"), ("C", "121"), ("B", "19")): say(f"chi-square of all places, weighting {k}", float(re.search(r"with both.*chi-square ([\d.]+)", parts[k])[1]), t)
q = [abs(x) / e for k in "AC" for x, e, c in second[k]]; yes("that is 2 to 5 times the expected error along the motion", 2 < min(q) and max(q) < 5)

print("The orbit")
both, less = json.loads(words("orbit.json")), json.loads(words("orbit-without-2021.json"))
def size(z): f = lambda y: elements(y, z["sun_state_au_au_per_day"])[0]; y = z["state_au_au_per_day"]; return f(y), math.sqrt(sum((f([p + q for p, q in zip(y, s)]) - f(y)) ** 2 for s in z["error_steps"]))
say("mean distance with both", size(both)[0], "5.2049905"); say("without 2021", size(less)[0], "5.2049873"); say("its error with both, in millionths", size(both)[1] * 1e6, "0.8"); say("without 2021", size(less)[1] * 1e6, "2")
for n, v, t in zip(("mean distance", "stretch", "tilt", "node", "perihelion"), elements(both["state_au_au_per_day"], both["sun_state_au_au_per_day"]), ("5.20499", "0.57958", "19.436", "333.451", "345.792")): say(n, v, t)

print("Since when, and what came before")
for name, t in (("copies.csv", "57 61 82 3910 101 86 14"), ("copies-without-2021.csv", "119 40 41 3688 156 148 7")):
    r = table(name); y = [int(q["years"]) for q in r]; t = t.split(); n = [[int(x) for x in q["next_turns_degrees_from_jupiter"].split()] for q in r]; end = [v > 9500 and not q for v, q in zip(y, n)]; n = [q for q in n if len(q) >= 4]; print(" ", name); say("copies", len(y), "200"); yes("every copy is in the state now", min(y) > 0)
    counts = sum(3650 < v < 5000 for v in y), sum(v >= 5000 and not e for v, e in zip(y, end)), sum(end), min(y), len(n), sum(all(-179 < x < 0 for x in q) for q in n), sum(all(0 < x < 179 for x in q) for q in n)
    for what, v, s in zip(("began 3,650 to 5,000 years ago", "earlier", "already in the state 10,000 years ago", "shortest", "copies that show what came before", "always behind Jupiter", "always ahead"), counts, t): say(what, v, s)
    b = [x for q in n if all(-179 < x < 0 for x in q) for x in q]; yes("of the points behind Jupiter 98 in 100 or more lie 50 to 100 degrees away", sum(-100 <= x <= -50 for x in b) / len(b) > .98)
    say("middle value of all copies", (sorted(y)[99] + sorted(y)[100]) / 2, "8345" if t[0] == "57" else "4200")
for name, t in (("second.csv", "3748 41"), ("second-without-2021.csv", "3744 24")):
    y = [int(q["years"]) for q in table(name)]; print(" ", name); t = t.split(); say("copies", len(y), "100"); say("shortest", min(y), t[0]); say("more than 9,500 years", sum(v == 10000 for v in y), t[1])
yes("ahead: all 40 copies of each orbit stay to the end", len(re.findall(r"copies 40 \| .*least 99\d\d", words("swing-ahead.txt"))) == 2)

print("The slip")
text = words("slip.txt"); m = re.search(r"difference (-[\d.]+), error of a ([\d.]+), speed too high by ([\d.]+)", text); say("speed too high, millionths", float(m[3]), "3"); say("shift of the mean distance", -float(m[1]), "0.00012"); say("error of the orbit of 2022", float(m[2]), "0.00012")
back = {q[0].strip(): q[2].split() for q in re.findall(r"^(.+?)\s*\| copies \d+, quasi-satellites now (\d+) \| years back [^:]+: ([\d ]+?) \|", text, re.M)}
for name, t in (("orbit of 2022, as on the page", "4055 5478 10000"), ("orbit of 2022, one mass", "4252 5469 10000"), ("new orbit, as on the page", "5476 5477 5478"), ("new orbit, one mass", "4261 4261 4261")): yes(f"{name}: {t}", back[name][1:4] == t.split())
yes("inner planets as own bodies: 3,911 to 10,000", (back["new orbit, inner planets as own bodies"][0], back["new orbit, inner planets as own bodies"][4]) == ("3911", "10000")); yes("all 200 copies are quasi-satellites now", re.findall(r"copies 200, quasi-satellites now (\d+)", text) == ["200"] * 4)

print("\nEverything agrees with the text." if not wrong else f"\n{wrong} numbers differ from the text.")
sys.exit(bool(wrong))
