#!/usr/bin/env python3
"""Works out the aim of the 28 radio messages again, from the tables beside this file.

Plain Python 3, no packages, no network.

    python3 recount.py

It reads beams.csv, stars.csv, printed-1999.csv, second-program.csv and earths-motion.csv, works out every angle,
strength and outcome from the star places, and compares them with what the tables say.
"""
import csv
import datetime
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIGHT_YEARS = 3261.56378          # divided by the parallax in milliarcseconds
KPC = 3261.56378                  # light-years in a kiloparsec
problems = []


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(what, ours, table, slack):
    if table in ("", None):
        return
    if isinstance(ours, str):
        good = ours == table
    else:
        good = (ours < 1) if table == "<1" else abs(ours - float(table)) <= slack
    if not good:
        problems.append("%s: worked out %s, table says %s" % (what, ours, table))


def direction(ra, dec):
    a, d = math.radians(ra), math.radians(dec)
    return (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d))


def apart(p, q):
    """angle between two directions, in arcminutes"""
    cross = (p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0])
    return math.degrees(math.atan2(math.hypot(*cross), sum(a * b for a, b in zip(p, q)))) * 60


def place(s, year):
    """where the star is seen in that year, moving straight on"""
    a, d = math.radians(s["ra"]), math.radians(s["dec"])
    k = (year - s["epoch"]) * math.pi / 180 / 3.6e6
    x, y = s["pm_ra"] * k, s["pm_dec"] * k
    v = direction(s["ra"], s["dec"])
    v = (v[0] - x * math.sin(a) - y * math.sin(d) * math.cos(a),
         v[1] + x * math.cos(a) - y * math.sin(d) * math.sin(a),
         v[2] + y * math.cos(d))
    n = math.hypot(*v)
    return tuple(i / n for i in v)


def year_of(utc):
    t = datetime.datetime.strptime(utc, "%Y-%m-%dT%H:%M") - datetime.datetime(2000, 1, 1, 12)
    return 2000 + t.total_seconds() / 86400 / 365.25


def edge(mhz, width):
    """wavelength divided by the width of the dish, in arcminutes"""
    return math.degrees(299.792458 / mhz / width) * 60


def outcome(off, u):
    r = off / u
    return "hits" if r <= 0.4 else "hits, weakened" if r <= 1 else "misses" if r <= 1.6 else "far off"


def strength(off, u):
    """in percent of the middle; only for the main beam"""
    return 100 * 0.5 ** ((2 * off / (1.15 * u)) ** 2) if off / u <= 1.6 else 0.0


def sent_from_earth(p, year):
    """Earth circles the Sun with v = 30 kilometers a second. A star at p is seen shifted by v / speed of light toward
    the way Earth goes. A beam sent exactly there is shifted by as much once more, as seen from the Sun."""
    d = (year - 2000) * 365.25
    g = math.radians(357.529 + 0.98560028 * d)
    sun = 280.459 + 0.98564736 * d + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g) - 1.397 * (year - 2000) / 100
    here = math.radians(sun + 180)       # Earth as seen from the Sun, in the coordinates of 2000
    e, near, tilt = 0.01671, math.radians(102.94), math.radians(23.4393)
    k = math.radians(20.4955 / 3600)     # constant of aberration
    x, y = -k * (math.sin(here) + e * math.sin(near)), k * (math.cos(here) + e * math.cos(near))
    v = (x, y * math.cos(tilt), y * math.sin(tilt))
    q = tuple(a + 2 * b for a, b in zip(p, v))
    n = math.hypot(*q)
    return tuple(i / n for i in q)


def hours(t):
    h, m, s = re.match(r"(\d+)h(\d+)m([\d.]+)s", t).groups()
    return 15 * (int(h) + int(m) / 60 + float(s) / 3600)


def degrees(t):
    g, d, m, s = re.match(r"([+-])(\d+)d(\d+)m([\d.]+)s", t).groups()
    return (-1 if g == "-" else 1) * (int(d) + int(m) / 60 + float(s) / 3600)


def seconds(t):
    return float(t.rstrip("s"))


stars = {}
for r in read("stars.csv"):
    stars.setdefault(r["star"], {})[r["catalog"].split()[0]] = {
        "ra": float(r["ra_deg"]), "dec": float(r["dec_deg"]), "epoch": float(r["epoch"]),
        "parallax": float(r["parallax_mas"] or 0), "pm_ra": float(r["pm_ra_mas_a_year"]),
        "pm_dec": float(r["pm_dec_mas_a_year"]), "ruwe": float(r["ruwe"] or 0)}


def long_motion(c):
    """Gaia's place of 2016 with the motion from Hipparcos's place of 1991.25 to it"""
    h, g = c["Hipparcos"], c["Gaia"]
    t = g["epoch"] - h["epoch"]
    return dict(g, pm_ra=(g["ra"] - h["ra"]) * math.cos(math.radians(g["dec"])) * 3.6e6 / t,
                pm_dec=(g["dec"] - h["dec"]) * 3.6e6 / t)


def star(name):
    c = stars[name]
    if "Gaia" not in c:
        return c["Hipparcos"]
    if "Hipparcos" in c and (name in ("HIP 96895", "HIP 7918") or c["Gaia"]["ruwe"] > 1.4):
        return long_motion(c)      # a partner disturbs Gaia's own motion of these stars
    return c["Gaia"]


beams = read("beams.csv")
printed = {"HIP " + r["hip"]: r for r in read("printed-1999.csv")}

print("The table printed in 1999, worked out again (seconds, as printed)")
worst = 0
for r in printed.values():
    ly = float(r["light_years"])
    a, d = seconds(r["ly_x_pm_ra"]), seconds(r["ly_x_pm_dec"])
    gaps = (ly * float(r["pm_ra"]) - a, ly * float(r["pm_dec"]) - d,
            (hours(r["ra_used"]) - hours(r["ra_2000"])) * 240 - a,
            (degrees(r["dec_used"]) - degrees(r["dec_2000"])) * 3600 - d)
    worst = max(worst, max(abs(g) for g in gaps))
    # added rightly: arcseconds as arcseconds, against today's catalogs one trip of the light later
    dec = degrees(r["dec_2000"])
    right = direction(hours(r["ra_2000"]) + a / 3600 / math.cos(math.radians(dec)), degrees(r["dec_used"]))
    c = stars["HIP " + r["hip"]]
    gap = apart(right, place(c["Gaia"], 2000 + ly)) * 60
    if r["sent"] == "1" and gap > 3:
        problems.append("%s: added rightly %.2f arcseconds off" % (r["name"], gap))
    print("  %-12s light-years x motion = %7.2f arcseconds, added to the right ascension as %7.2f seconds of time;"
          " added rightly it is %.1f arcseconds from today's catalogs%s"
          % (r["name"], ly * float(r["pm_ra"]), (hours(r["ra_used"]) - hours(r["ra_2000"])) * 240, gap,
             "" if r["sent"] == "1" else " (nothing was sent there)"))
print("  largest difference to the printed numbers: %.2f" % worst)
if worst > 0.03:
    problems.append("printed table")

print("\nThe beams, aimed at the star's place of the day of sending")
count, angles, long_gap, long_same, long_n = {}, {}, 0, 0, 0
for r in beams:
    if r["judged"] != "yes":
        continue
    u = edge(float(r["mhz"]), float(r["dish_width_m"]))
    t = year_of(r["sent_utc"])
    if r["n"] == "1":
        m = stars["M 13"]["Vasiliev"]
        print("  M 13: light-years, arcminutes off, beam width at half strength %.2f" % (1.15 * u))
        for kpc in (7.1, 1 / 0.127):
            far = kpc * KPC
            off = apart(place(m, t), place(m, t + 2 * far))
            print("    %6.0f  %.2f  (the message's own trip alone: %.2f)"
                  % (far, off, apart(place(m, t), place(m, t + far))))
            if kpc == 7.1:
                check("M 13 light-years", far, r["light_years"], 0.51)
                check("M 13 off", off, r["off_arcmin"], 0.0051)
                check("M 13 arrives", t + far, r["arrives"], 0.51)
                angles["1", "star's place of that day"] = (off, outcome(off, u))
        print("    the cluster reaches to %.1f arcminutes from its middle" % (0.62 * 10 ** 1.53))
        continue
    s = star(r["star"])
    far = LIGHT_YEARS / s["parallax"]
    end = place(s, t + 2 * far)
    off = apart(place(s, t), end)
    word = outcome(off, u)
    who = r["n"] + " " + r["target"]
    count.setdefault(word, []).append(r["target"])
    angles[r["n"], "star's place of that day"] = (off, word)
    check(who + " beam width", 1.15 * u, r["beam_width_arcmin"], 0.0051)
    check(who + " light-years", far, r["light_years"], 0.0051)
    check(who + " motion", math.hypot(s["pm_ra"], s["pm_dec"]) / 1000, r["motion_arcsec_a_year"], 0.000051)
    check(who + " off", off, r["off_arcmin"], 0.0051)
    check(who + " strength", strength(off, u), r["strength_percent"], 0.051)
    check(who + " outcome", word, r["outcome"], 0)
    check(who + " arrives", t + far, r["arrives"], 0.051)
    more = ""
    if r["mhz_other"]:
        other = outcome(off, edge(float(r["mhz_other"]), float(r["dish_width_m"])))
        check(who + " other frequency", other, r["outcome_at_other_mhz"], 0)
        more += "; at %s MHz: %s" % (r["mhz_other"], other)
    if r["off_as_senders_say_arcmin"]:
        said = apart(place(s, t + 17.6), end) if r["message"] == "Lone Signal" else 0.0
        check(who + " as the senders say", said, r["off_as_senders_say_arcmin"], 0.0051)
        angles[r["n"], "as the senders say"] = (said, outcome(said, u))
        more += "; as the senders say: %.2f, %s" % (said, outcome(said, u))
    if r["off_at_printed_place_arcmin"]:
        q = printed[r["star"]]
        p = apart(direction(hours(q["ra_used"]), degrees(q["dec_used"])), end)
        check(who + " printed", p, r["off_at_printed_place_arcmin"], 0.0051)
        check(who + " printed strength", strength(p, u), r["strength_at_printed_place_percent"], 0.051)
        check(who + " printed outcome", outcome(p, u), r["outcome_at_printed_place"], 0)
        angles[r["n"], "printed place"] = (p, outcome(p, u))
        more += "; AT THE PRINTED PLACE: %.2f, %s" % (p, outcome(p, u))
    c = stars[r["star"]]
    if "Gaia" in c and "Hipparcos" in c:
        l = long_motion(c)
        b = apart(place(l, t), place(l, t + 2 * far))
        long_n += 1
        long_same += outcome(b, u) == word
        long_gap = max(long_gap, abs(b - off))
    print("  %-2s %-24s %-26s %5.2f off, beam %5.2f wide, strength %5.1f, %s%s"
          % (r["n"], r["message"], r["target"], off, 1.15 * u, strength(off, u), word, more))

n = sum(len(v) for v in count.values())
meet = len(count["hits"]) + len(count["hits, weakened"])
print("\nBeams to single stars: %d. Hits %d; hits, weakened %d (%s); misses %d (%s). Meet the star: %d of %d"
      % (n, len(count["hits"]), len(count["hits, weakened"]), ", ".join(count["hits, weakened"]),
         len(count["misses"]), ", ".join(count["misses"]), meet, n))
if (n, meet) != (27, 26):
    problems.append("count")
print("Same outcome with the star's motion over 25 years: %d of %d, largest change %.2f arcminutes"
      % (long_same, long_n, long_gap))
if long_same != long_n:
    problems.append("long motion")

gap, same, rows = 0, 0, read("second-program.csv")
for r in rows:
    off, word = angles[r["n"], r["aimed_at"]]
    gap = max(gap, abs(off - float(r["off_arcmin"])) * 60)
    same += word == r["outcome"]
print("Second program: same outcome in %d of %d, at most %.1f arcseconds apart" % (same, len(rows), gap))
if same != len(rows) or gap > 1:
    problems.append("second program")

print("\nThe same, if the dish followed the star as it is seen from the moving Earth")
rows, words, gap = {r["n"]: r for r in read("earths-motion.csv")}, {}, 0
for r in beams:
    if r["judged"] != "yes":
        continue
    q = rows.pop(r["n"])
    u, t = edge(float(r["mhz"]), float(r["dish_width_m"])), year_of(r["sent_utc"])
    s = stars["M 13"]["Vasiliev"] if r["n"] == "1" else star(r["star"])
    far = 7.1 * KPC if r["n"] == "1" else LIGHT_YEARS / s["parallax"]
    end, now = place(s, t + 2 * far), place(s, t)
    beam = sent_from_earth(now, t)
    off, who = apart(beam, end), r["n"] + " " + r["target"] + ", Earth's motion"
    check(who + ", shift", apart(beam, now), q["shift_arcmin"], 0.0051)
    check(who + ", off", off, q["off_arcmin"], 0.0051)
    gap = max(gap, abs(off - float(q["off_arcmin_second_sum"])))
    if r["n"] != "1":
        check(who + ", strength", strength(off, u), q["strength_percent"], 0.051)
        check(who + ", outcome", outcome(off, u), q["outcome"], 0)
        words.setdefault(outcome(off, u), []).append(r["target"])
    more = ""
    if q["off_at_printed_place_arcmin"]:
        z = printed[r["star"]]
        p = apart(sent_from_earth(direction(hours(z["ra_used"]), degrees(z["dec_used"])), t), end)
        check(who + ", printed", p, q["off_at_printed_place_arcmin"], 0.0051)
        check(who + ", printed outcome", outcome(p, u), q["outcome_at_printed_place"], 0)
        more = "; AT THE PRINTED PLACE: %.2f, %s" % (p, outcome(p, u))
    print("  %-2s %-26s shift %.2f, %5.2f off, strength %5.1f, %s%s"
          % (r["n"], r["target"], apart(beam, now), off, strength(off, u), q["outcome"], more))
print("Hits %d; hits, weakened %d (%s); misses %d (%s). Largest difference to the second sum: %.3f arcminutes"
      % (len(words["hits"]), len(words["hits, weakened"]), ", ".join(words["hits, weakened"]), len(words["misses"]),
         ", ".join(words["misses"]), gap))
if len(words["hits"]) + len(words["hits, weakened"]) != 26 or gap > 0.05 or rows:
    problems.append("Earth's motion")

s, t = star("Gaia 35227046884571776"), year_of("2009-11-08T04:10")
typed = direction(hours("02h53m00.5s"), degrees("+16d52m58s"))
print("\nTeegarden's Star, if its catalog place SO 025300.5+165258 was typed in: %.1f arcminutes off instead of %.1f"
      % (apart(typed, place(s, t + 2 * LIGHT_YEARS / s["parallax"])),
         apart(place(s, t), place(s, t + 2 * LIGHT_YEARS / s["parallax"]))))
m = stars["M 13"]["Vasiliev"]
print("M 13 with 0.007 arcseconds a year for 25,000 years, one trip: %.1f arcminutes; with today's %.4f, one trip: %.1f to %.1f"
      % (0.007 * 25000 / 60, math.hypot(m["pm_ra"], m["pm_dec"]) / 1000,
         *(math.hypot(m["pm_ra"], m["pm_dec"]) / 1000 * k * KPC / 60 for k in (7.1, 1 / 0.127))))

print("\n" + ("Everything fits the tables." if not problems else "DOESN'T FIT:\n" + "\n".join(problems)))
sys.exit(bool(problems))
